"""Lean blueprints, both ways.

The Lean community keeps the graph of a formalisation in LaTeX (https://github.com/PatrickMassot/leanblueprint):
theorem environments with `\\label`, `\\lean{...}`, `\\uses{...}` and `\\leanok`. `mh import-blueprint` reads such
a file into statement files; `mh paper --leanblueprint` writes the project's blueprint in that form.

What such a file calls formalised (`\\leanok`) is never taken over as a status: here a status is computed, from
the checks made here. The export writes `\\leanok` where that computed status says Lean passed, and nowhere else.
"""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from . import frontmatter, paper
from .blueprint import PROVABLE, Blueprint, links
from .project import Project
from .status import Ledger

STATEMENTS = ("definition", "lemma", "proposition", "theorem", "corollary", "conjecture")
# What a Lean blueprint has no environment for is written as what it is there: a result still to be formalised.
ENV = {**{kind: kind for kind in STATEMENTS}, "computation": "lemma", "cited": "theorem"}
CONTENT = "Give the content file of the Lean blueprint, usually blueprint/src/content.tex in its project."
_ENV = re.compile(r"\\begin\{(" + "|".join(STATEMENTS) + r"|proof)\}(.*?)\\end\{\1\}", re.S)
_MATH = re.compile(
    r"\$\$.*?\$\$|\\\[.*?\\\]|\\\(.*?\\\)|(?<![\\$])\$(?:\\.|[^$\\])+?\$|"
    r"\\begin\{((?:equation|align|alignat|flalign|gather|multline|eqnarray|displaymath|math)\*?)\}.*?\\end\{\1\}", re.S)
_LIST = re.compile(r"\\begin\{(itemize|enumerate)\}(?:\[[^\]]*\])?((?:(?!\\begin\{(?:itemize|enumerate)\}).)*?)\\end\{\1\}", re.S)
_MARK = {"emph": "*", "textit": "*", "textbf": "**"}
_STASHED = re.compile(r"\x00(\d+)\x00")
# "Lemma~\ref{a}" is written `[[a]]` here: a link shows the statement's title, and the paper adds the word again
_REF = re.compile(r"((?i:definition|lemma|proposition|theorem|corollary|conjecture)s?[~ ]|~)?\\(?:[cC]|auto)?ref\s*\{([^}]*)\}")
_USES = re.compile(r"\n*^Uses: (?:\[\[[a-z0-9-]+\]\](?:, )?)+\.\s*\Z", re.M)  # the line the import writes for \uses


@dataclass
class _Item:
    """One labelled environment, its text still LaTeX with the mathematics put aside."""

    label: str
    kind: str
    title: str
    text: str
    lean: list[str]
    uses: list[str]
    mathlib: bool
    proofs: list[str] = field(default_factory=list)


def _n(count: int, word: str) -> str:
    return f"{count} {word}" + ("" if count == 1 else "s")


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def ids_for(labels: list[str]) -> dict[str, str]:
    """A statement id for every label: the label without its prefix (`thm:main` gives `main`), in lower-case
    letters, digits and hyphens. Labels that would share an id keep their prefix; a number settles what is left,
    and a label that is an id already keeps it."""
    short = {lab: _slug(lab.split(":", 1)[-1]) or _slug(lab) or "statement" for lab in labels}
    often = Counter(short.values())
    out: dict[str, str] = {}
    for lab in sorted(labels, key=lambda lab: short[lab] != lab):
        base = short[lab] if often[short[lab]] == 1 else (_slug(lab) or "statement")
        node_id, n = base, 2
        while node_id in out.values():
            node_id, n = f"{base}-{n}", n + 1
        out[lab] = node_id
    return out


# --- reading a content file ---------------------------------------------------------------------------------------
def _read(path: Path, base: Path, files: list[Path], missing: list[str]) -> str:
    """A LaTeX file without its comments, every `\\input` replaced by the file it names."""
    files.append(path)
    text = re.sub(r"(?m)^[ \t]*%.*\n|(?<!\\)%.*", "", path.read_text(encoding="utf-8"))

    def include(m: re.Match[str]) -> str:
        name = m.group(1).strip()
        # LaTeX looks from where it is run: the folder of the content file, or one above it
        found = [f for d in (base, *list(base.parents)[:2]) for f in (d / name, d / (name + ".tex")) if f.is_file()]
        if not found:
            missing.append(m.group(0))
        return _read(found[0], base, files, missing) if found and found[0] not in files else ""

    return re.sub(r"\\(?:input|include)\s*\{([^}]*)\}", include, text)


def _close(text: str, i: int) -> int:
    """Where the `{` or `[` at `i` closes, or -1. Braces nest; a `]` inside braces does not close a `[`."""
    close, depth = ("}" if text[i] == "{" else "]"), 0
    for j in range(i, len(text)):
        if text[j - 1 : j] == "\\":
            continue
        depth += (text[j] == "{") - (text[j] == "}")
        if j > i and depth == 0 and text[j] == close:
            return j
    return -1


def _restore(text: str, keep: list[str]) -> str:
    return _STASHED.sub(lambda m: keep[int(m.group(1))], text)


def _take(text: str, macro: str) -> tuple[list[str], str]:
    """The comma-separated arguments of every `\\macro{...}` in a text, and the text without them."""
    pattern = r"\\" + macro + r"\s*\{([^}]*)\}"
    found = [a.strip() for m in re.finditer(pattern, text) for a in m.group(1).split(",") if a.strip()]
    return found, re.sub(pattern, "", text)


def _parse(text: str, keep: list[str]) -> tuple[dict[str, _Item], list[str]]:
    """The labelled statements of a content file, by label, and what could not be read."""
    items: dict[str, _Item] = {}
    notes: list[str] = []
    named: list[tuple[str, str, list[str]]] = []  # proofs that say which statement they prove
    last: _Item | None = None

    def stash(m: re.Match[str]) -> str:  # mathematics is put aside and comes back as it was
        keep.append("\n".join(ln.strip() for ln in m.group(0).split("\n")))
        return f"\x00{len(keep) - 1}\x00"

    for m in _ENV.finditer(text):
        env, body, title = m.group(1), _MATH.sub(stash, m.group(2)), ""
        if body.lstrip(" \t").startswith("[") and (end := _close(body, body.index("["))) > 0:
            title, body = body[body.index("[") + 1 : end].strip(), body[end + 1 :]
        labels, body = _take(body, "label")
        lean, body = _take(body, "lean")
        uses, body = _take(body, "uses")
        proves, body = _take(body, "proves")
        mathlib = "\\mathlibok" in body
        body = re.sub(r"\\discussion\s*\{[^}]*\}|\\(?:leanok|notready|mathlibok)\b", "", body)
        if env == "proof" and proves:
            named.append((proves[0], body, uses))
        elif env == "proof":
            if last is not None:
                last.proofs.append(body)
                last.uses += uses
        elif not labels or labels[0] in items:
            why = "without a \\label" if not labels else f"with the label {labels[0]}, which an earlier statement has"
            start = " ".join(_restore(body, keep).split())
            notes.append(f"a {env} {why} (\"{start[:60]}{'…' if len(start) > 60 else ''}\")")
            last = None
        else:
            if title.startswith("{") and _close(title, 0) == len(title) - 1:
                title = title[1:-1]
            last = items[labels[0]] = _Item(labels[0], env, title, body, lean, uses, mathlib)
    for label, body, uses in named:
        if label in items:
            items[label].proofs.append(body)
            items[label].uses += uses
        else:
            notes.append(f"a proof of {label} (\\proves), a label no statement has")
    return items, notes


def _list(m: re.Match[str]) -> str:
    out: list[str] = []
    for n, item in enumerate(re.split(r"\\item\b", m.group(2))[1:], start=1):
        own = re.match(r"\s*\[([^\]]*)\]", item)  # \item[(i)]: the author's own mark
        if own:
            item = own.group(1) + " " + item[own.end():].lstrip()
        mark = "-" if own or m.group(1) == "itemize" else f"{n}."
        out.append(mark + " " + "\n  ".join(ln for ln in item.strip().split("\n") if ln.strip()))
    return "\n\n" + "\n".join(out) + "\n\n"


def _markdown(text: str, ids: dict[str, str]) -> str:
    """The commonest text markup as Markdown. Everything else stays LaTeX; the mathematics was put aside before."""
    while m := re.search(r"\\(emph|textit|textbf)\s*\{", text):
        end = _close(text, m.end() - 1)
        if end < 0:
            break
        mark = _MARK[m.group(1)]
        text = text[: m.start()] + mark + text[m.end() : end].strip() + mark + text[end + 1 :]

    def ref(m: re.Match[str]) -> str:
        names = [ids.get(a.strip()) for a in m.group(2).split(",")]
        return (" " if m.group(1) == "~" else "") + ", ".join(f"[[{n}]]" for n in names) if all(names) else m.group(0)

    text = _REF.sub(ref, text)
    text = re.sub(r"\\hyperref\[([^\]]*)\]\{([^{}|\]]*)\}",
                  lambda m: f"[[{ids[m.group(1)]}|{m.group(2)}]]" if m.group(1) in ids else m.group(0), text)
    text = "\n".join(ln.strip() for ln in text.split("\n"))
    while _LIST.search(text):
        text = _LIST.sub(_list, text)
    text = re.sub(r"\\([&%#_])", r"\1", text).replace("``", '"').replace("''", '"')
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def import_tex(project: Project, path: Path, dry_run: bool = False) -> str:
    """Write one statement file per labelled environment of a Lean blueprint's content file. Returns what to say."""
    if not path.is_file():
        raise ValueError(f"{path}: no such file. {CONTENT}")
    files: list[Path] = []
    missing: list[str] = []
    try:
        text = _read(path, path.parent, files, missing)
    except UnicodeDecodeError as e:
        raise ValueError(f"{files[-1]} is not text in UTF-8. Save it as UTF-8 and import again.") from e
    keep: list[str] = []
    items, notes = _parse(text, keep)
    if not items:
        raise ValueError(f"{path} has no definition, lemma, proposition, theorem or corollary with a \\label. {CONTENT}")
    ids = ids_for(list(items))
    present = Blueprint(project).nodes
    width = max(len(label) for label in items)
    out = [f"{path.name}: {_n(len(items), 'statement')} with a \\label, read from {_n(len(files), 'file')}."]
    written: list[str] = []
    skipped: list[str] = []
    lean: list[str] = []
    mathlib: list[str] = []
    unknown: list[str] = []
    macros: Counter[str] = Counter()
    beyond = 0  # links from a \ref to a statement that no \uses lists
    for it in items.values():
        node_id, kind = ids[it.label], "cited" if it.mathlib else it.kind
        short = re.sub(r"[\W_]+", " ", it.label.split(":", 1)[-1]).strip()
        title = _markdown(it.title, ids) or short[:1].upper() + short[1:] or node_id
        statement, proof = _markdown(it.text, ids), "\n\n".join(_markdown(p, ids) for p in it.proofs)
        has_proof = bool(proof) and kind not in ("definition", "cited")  # those two have no proof to check
        linked = links(statement + "\n" + proof if has_proof else statement)
        extra: list[str] = []
        for label in it.uses:
            if label not in ids:
                unknown += [label] if label not in unknown else []
            elif ids[label] != node_id and ids[label] not in [*linked, *extra]:
                extra.append(ids[label])
        uses = "Uses: " + ", ".join(f"[[{u}]]" for u in extra) + "." if extra else ""
        parts = [statement]
        if has_proof:
            parts.append("## Proof\n" + proof + ("\n\n" + uses if uses else ""))
        elif uses:
            parts.append("## Plan\n" + uses)
        if proof and not has_proof:
            parts.append("## Notes\n" + proof)
        body = "\n\n".join(parts)
        target = project.blueprint_dir / f"{node_id}.md"
        exists = node_id in present or target.exists()
        out.append(f"  {it.label:<{width}}  →  {node_id}  ({kind})" + ("   skipped: the file exists" if exists else ""))
        if exists:
            skipped.append(node_id)
            continue
        written.append(node_id)
        lean += [node_id] if it.lean and not it.mathlib else []
        mathlib += [node_id] if it.mathlib else []
        beyond += len(set(linked) - {node_id} - {ids[label] for label in it.uses if label in ids})
        macros.update(m for m in re.findall(r"\\(?:begin\{[^}]*\}|[A-Za-z]+)", title + "\n" + body) if m != "\\end")
        if not dry_run:
            meta: dict[str, object] = {"kind": kind, "title": _restore(title, keep), "source": "Mathlib" if it.mathlib else None,
                                       "lean": (it.lean[0] if len(it.lean) == 1 else it.lean) or None}
            project.blueprint_dir.mkdir(exist_ok=True)
            target.write_text(frontmatter.dump(meta) + "\n" + _restore(body, keep) + "\n", encoding="utf-8")

    out += [f"Not read: {note}." for note in notes]
    out += [f"Not found, and so not read: {name}." for name in missing]
    if dry_run:
        out.append(f"Nothing was written (--dry-run): {_n(len(written), 'statement file')} would be written to blueprint/.")
    else:
        out.append(f"Written: {_n(len(written), 'statement file')} in blueprint/.")
    if skipped:
        out.append("Skipped, because the file exists already and is never overwritten: " + ", ".join(skipped) + ".")
    if unknown:
        out.append("Left out: \\uses of a label that no statement in the file has: " + ", ".join(unknown) + ".")
    if beyond:
        out.append(f"{_n(beyond, 'reference')} in the text (\\ref) to a statement that \\uses does not list: here a statement "
                   "uses what its text refers to, so these are links too. `mh check` says so if that makes an argument circular.")
    if lean:
        one = len(lean) == 1
        out.append(f"{_n(len(lean), 'statement')} name{'s' if one else ''} a Lean declaration; run `mh verify` to have "
                   f"{'it' if one else 'them'} checked here. What the file calls formalised (\\leanok) is not taken over: "
                   "a status comes only from checks made here.")
    if mathlib:
        one = len(mathlib) == 1
        out.append(f"{_n(len(mathlib), 'statement')} {'is' if one else 'are'} marked as being in Mathlib (\\mathlibok) and "
                   f"{'is now a cited statement' if one else 'are now cited statements'} with the source Mathlib: "
                   + ", ".join(mathlib) + ".")
    if macros:
        total, most = sum(macros.values()), macros.most_common(8)
        out.append(f"{_n(total, 'LaTeX macro')} outside formulas {'was left as it is' if total == 1 else 'were left as they are'}: "
                   + ", ".join(f"{name} ({count})" for name, count in most) + (", …" if len(macros) > len(most) else "") + ".")
    if written and not dry_run:
        out.append("Next: name the goal in mh.toml (the statement all of this is for), then `mh check` and `mh status`.")
    return "\n".join(out)


# --- writing one ------------------------------------------------------------------------------------------------------
def content_tex(ledger: Ledger, solid_only: bool = False) -> tuple[str, int, int]:
    """The blueprint as the content file of a Lean blueprint; how many statements it has, and how many of them
    carry `\\leanok`: those whose computed status says that Lean passed for the text as it is now."""
    bp = ledger.bp
    ids = [n for n in paper.order(ledger)
           if bp[n].kind in ENV and not bp[n].error and (ledger.states[n].solid or not solid_only)]
    out = [
        f"% Generated by `mh paper --leanblueprint` from blueprint/ of the mathharness project {ledger.project.name}. "
        "Do not edit: it is rewritten on every export.",
        "% It is the content file of a Lean blueprint (https://github.com/PatrickMassot/leanblueprint): blueprint/src/content.tex there.",
        "% \\leanok stands where `mh verify` checked the Lean declaration for the text as it is now, and nowhere else.",
    ]
    if any(bp[n].kind == "conjecture" for n in ids):
        out.append("% leanblueprint's template has no conjecture environment: add \\newtheorem{conjecture}[theorem]{Conjecture} "
                   "to macros/common.tex.")
    out.append("")
    checked = 0
    for n in ids:
        node, machine = bp[n], ledger.states[n].machine
        leanok = machine is not None and machine.kind == "lean" and machine.verdict == "pass"
        mathlib = node.kind == "cited" and node.source.strip().lower() == "mathlib"
        proof = _USES.sub("", node.proof).strip() if node.kind in PROVABLE else ""  # \uses says it
        deps = [d for d in bp.deps(n) if d in ids]
        first = [*frontmatter.as_list(node.meta.get("uses")), *links(node.statement)]
        late = [d for d in deps if d not in first] if proof else []  # used only in the proof
        early = [d for d in deps if d not in late]
        title = paper._inline(node.title, ledger, "")
        if node.kind == "cited" and not mathlib:
            title += "; " + paper._inline(node.source, ledger, "")
        out += [f"\\begin{{{ENV[node.kind]}}}[{'{' + title + '}' if ']' in title else title}]", f"\\label{{{n}}}"]
        out += ["\\lean{" + ", ".join(node.lean) + "}"] if node.lean else []
        out += ["\\mathlibok"] if mathlib else []
        out += ["\\leanok"] if leanok else []
        out += ["\\uses{" + ", ".join(early) + "}"] if early else []
        out.append(paper.to_latex(node.statement, ledger, ""))
        if node.kind == "computation":
            out += ["", paper.to_latex(f"Computation: `{node.check}`. Bounds: {node.bounds}", ledger, "")]
        out.append(f"\\end{{{ENV[node.kind]}}}")
        if proof:
            out.append("\\begin{proof}")
            out += ["\\leanok"] if leanok else []
            out += ["\\uses{" + ", ".join(late) + "}"] if late else []
            out += [paper.to_latex(proof, ledger, ""), "\\end{proof}"]
        out.append("")
        checked += leanok
    return "\n".join(out), len(ids), checked


def export(project: Project, out: Path | None = None, solid_only: bool = False) -> tuple[Path, str]:
    """Write the content file (default paper/blueprint/content.tex). Returns its path and one line about it."""
    text, n, checked = content_tex(Ledger(project), solid_only)
    out = out or project.root / "paper" / "blueprint" / "content.tex"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return out, f"{_n(n, 'statement')}, {checked} of them checked in Lean here and marked \\leanok."
