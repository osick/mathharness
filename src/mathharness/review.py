"""Reviews: the packet a reviewer reads, and the record of its verdict.

A review is blind by construction: the reviewer is given the packet - the problem, the statement, its proof,
and the *statements* of what it uses - and nothing of how the author got there. Its report must show the work
(the attempts to break the proof), and it is bound to the exact text it read.
"""

from __future__ import annotations

import html
import re
import shutil
import subprocess
import unicodedata
from pathlib import Path

from . import evidence
from .blueprint import Node
from .evidence import REVIEW_VERDICTS
from .project import Project, stamp
from .status import Ledger
from .text import clip

CHECKLIST = """\
You are the referee of this one statement. Your job is to break it, not to like it. You did not write it, and
you do not need to know who did or how.

Do this, in this order, and write each step down as you go:

1. Say back what is claimed, in your own words, with every quantifier and hypothesis. If you cannot, that is
   a gap in the statement itself.
2. Try to refute it before you read the proof closely: the smallest cases, the degenerate cases (empty, zero,
   one, equality in an inequality), a quick computation. A counterexample ends the review: verdict `false`.
3. Read the proof line by line. For every step ask "why?", and check that it uses only the hypotheses, earlier
   steps, and the statements listed under "What it may use" - exactly as those are stated, within their
   hypotheses and bounds. A step you cannot justify in a few lines is a gap. Name the first one precisely.
4. Check the scope: does the proof prove the statement as written, or only a special case? A bounded search or
   an enumeration proves only what it enumerated - never a statement about all n.
{extra}
Verdicts:
  pass   you tried to break it and could not; every step is justified.
  gap    the statement may be true, but the proof does not prove it as written. Say exactly where.
  false  the statement is false. Give the counterexample.

When in doubt between pass and gap, it is a gap. A reviewer who never finds a gap is not reviewing.

Write your report as Markdown with these sections:

    ## Statement in my words
    ## Attempts to break it        (a list; at least {min_attempts} genuinely different attempts, each with its outcome)
    ## The proof, step by step
    ## Verdict                     (one line: pass, gap or false; then, for a gap, the exact step and what is missing)

{record}"""

RECORD = """\
Then record it (this is the only thing you write; never edit the statement itself). Write the report with your
file tool - not with `cat >` or a here-document - to a new file, `{report}`; a report that is in the project
already is not yours. Then run this one command by itself, from the project folder:

    mh review {id} --verdict <pass|gap|false> --by <your name or role> --report {report} --read {seal}

`--read {seal}` names the text of this packet. If the statement, its proof or what it uses has changed when you
record, the review is not taken: you would be approving a text you have not read.
"""

PRINT = """\
Do not edit any file. Print your report as your final answer, and end it with one line of exactly this form:

    VERDICT: pass   (or gap, or false)
"""

LEAN_EXTRA = """\
5. This statement is proved in Lean. Before anything else, read ONLY the Lean statement under "What Lean
   checked" and write down in plain words what it asserts: its quantifiers, its types and their edge cases
   (subtraction on the naturals truncates, x / 0 = 0, an empty type), and whether it could hold vacuously. Read
   the definitions listed below it the same way: the statement says no more than they do, and a Lean name
   that is used but whose definition is not shown is a gap. Only then compare with the statement in words and
   with the definitions in words under "What it may use". A difference you cannot explain is a gap: the proof
   proves something else. Add a section `## Lean statement, read back` to your report.
"""

RUN_EXTRA = """\
5. This statement rests on a computation. Read the script: does it compute what the statement says, over
   exactly the stated bounds? Is the arithmetic exact where it has to be? Re-run it yourself if it is cheap
   (`{check}`), or run an independent cross-check on a smaller range.
"""

CITED_EXTRA = """\
This statement is cited from the literature. Your review is a comparison, not a proof check: open the source
itself - the copy named under "Its source" if there is one, otherwise find it - go to the place cited, and
check that it says this: the same objects, the same hypotheses, the same conclusion, nothing strengthened and
no hypothesis dropped. Quote the passage you compared, with its theorem number or page, in a section
`## The source says`: word for word, each passage as one block quote (lines starting with `>`), prose rather
than formulas where you can. `mh` looks the quoted passages up in the project's copy and takes no `pass` when
none of them is there. Reading an abstract, a review or another paper's citation of it is not reading it.

  pass   the source says this, where cited.
  gap    it says something else or less (say what), or you could not read the source (name what you would need).
  false  the statement as written here is false, whatever the source says.

The list under "Attempts to break it" is here the ways the citation could be wrong that you checked: a missing
hypothesis, a different definition, a wrong place, a later erratum.
"""


def _section(title: str, text: str) -> str:
    return f"## {title}\n\n{text.strip() or '(empty)'}\n"


def latest_signature(ledger: Ledger, node_id: str) -> tuple[str, str]:
    """The hash and the text of the Lean statement last checked for the present text."""
    st = ledger.states[node_id]
    if st.machine is not None and st.machine.kind == "lean":
        m = re.search(r"## What Lean checked\n+```lean\n(.*?)\n```", st.machine.body, re.S)
        return st.machine.get("signature"), (m.group(1) if m else "")
    return "", ""


def packet(project: Project, ledger: Ledger, node: Node, printed: bool = False) -> str:
    """What a referee reads. `printed`: the referee is another program that prints its report instead of filing it."""
    bp = ledger.bp
    how = PRINT if printed else RECORD.format(id=node.id, report=f"notes/review/{node.id}-{stamp()}.md", seal=bp.seal(node.id))
    extra = ""
    sig_hash, sig_text = latest_signature(ledger, node.id)
    if node.kind == "cited":
        extra = CITED_EXTRA
    elif node.lean:
        extra = LEAN_EXTRA
    elif node.check:
        extra = RUN_EXTRA.format(check=node.check)
    parts = [
        f"# Review packet: {node.title}  (`{node.id}`, {node.kind})",
        "",
        CHECKLIST.format(extra=extra, record=how, min_attempts=project.config["review"]["min_attempts"]),
        "---",
        "",
        _section("The problem this belongs to", _problem_brief(project)),
        _section(f"The statement under review ({node.kind})", node.statement),
    ]
    if node.kind == "cited":
        copy = f"\n\nA copy is in the project: `{node.ref}`. Compare with that file." if node.ref else \
            "\n\nNo copy is in the project. Look in `refs/`, then for the source itself."
        parts.append(_section("Its source", node.source + copy))
    if node.proof.strip():
        parts.append(_section("Its proof", node.proof))
    elif node.kind != "cited":
        parts.append(_section("Its proof", "(no proof in words; the proof is the Lean proof or the computation below)"))
    if node.lean:
        where = ", ".join(f"`{d}`" for d in node.lean)
        text = f"Declarations: {where} in `{project.rel(project.lean_dir)}/`.\n\n"
        text += f"```lean\n{sig_text}\n```" if sig_text else "No Lean check of the present text is recorded yet. Run `mh verify " + node.id + "` first, then ask for the packet again."
        parts.append(_section("What Lean checked", text))
    if node.check:
        parts.append(_section("Its computation", f"Command: `{node.check}`\n\nBounds: {node.bounds or '(none stated)'}"))
    uses = []
    for d in node.uses:
        if d not in bp:
            uses.append(f"### `{d}`\n\n(not in the blueprint)")
            continue
        dn, ds = bp[d], ledger.states[d]
        how = dn.kind if dn.kind in ("definition", "cited") else f"{dn.kind}, {ds.status}{'' if ds.solid else ', not solid yet'}"
        head = f"### {dn.title}  (`{d}`, {how})"
        tail = f"\n\nSource: {dn.source}" if dn.kind == "cited" else ""
        tail += f"\n\nBounds: {dn.bounds}" if dn.bounds else ""
        uses.append(f"{head}\n\n{dn.statement}{tail}")
    parts.append(_section("What it may use (statements only)", "\n\n".join(uses) if uses else "Nothing: it stands on its own."))
    return "\n".join(parts)


def _problem_brief(project: Project) -> str:
    text = project.problem_text().strip()
    return text if len(text) <= 2500 else text[:2500].rsplit("\n", 1)[0] + "\n\n(… the rest is in PROBLEM.md)"


def lint_report(project: Project, verdict: str, report: str) -> list[str]:
    """What a report must show before it is taken: the work, not just the verdict."""
    problems: list[str] = []
    need = int(project.config["review"]["min_attempts"])
    m = re.search(r"(?im)^##\s+attempts to break it\s*$", report)
    if not m:
        problems.append("the report has no section `## Attempts to break it`")
    else:
        rest = report[m.end():]
        nxt = re.search(r"(?m)^##\s+", rest)
        block = rest[: nxt.start()] if nxt else rest
        found = re.findall(r"(?m)^([ \t]*)(?:[-*]|\d+[.)])\s+\S", block)
        top = min((len(i.expandtabs(4)) for i in found), default=0)
        items = [i for i in found if len(i.expandtabs(4)) == top]  # sub-points of an attempt are not attempts
        if len(items) < need:
            problems.append(f"`## Attempts to break it` lists {len(items)} attempt(s); at least {need} are needed, each with its outcome")
    if len(report.strip()) < 400:
        problems.append("the report is too short to show any work")
    if verdict in ("gap", "false") and not re.search(r"(?im)^##\s+verdict", report):
        problems.append("a `gap` or `false` verdict needs a `## Verdict` section that says exactly where and why")
    return problems


# --- the quotes from a source, looked up in the copy of it ---------------------------------------------------
QUOTE_WORDS = 8  # a quoted passage is found when this many consecutive words of it stand in the copy
SHORTEST_QUOTE = 3  # a passage of fewer words than QUOTE_WORDS is found as a whole; below this it says nothing
TEXT_COPIES = (".txt", ".text", ".md", ".markdown", ".tex", ".rst", ".html", ".htm")


def _words(text: str, joined: bool) -> str:
    """Only the words: lower case, letters and digits, without accents, ligatures or LaTeX commands.
    `joined` reads a hyphen at the end of a line as the hyphenation of one word."""
    if joined:
        text = re.sub(r"(?<=\w)-[ \t]*\n\s*(?=\w)", "", text)
    text = unicodedata.normalize("NFKD", re.sub(r"\\[A-Za-z]+", " ", text))
    return " ".join(re.findall(r"[^\W_]+", "".join(c for c in text if not unicodedata.combining(c)).casefold()))


def _copy_text(path: Path) -> tuple[str, str]:
    """The text of a copy of a source, or why it cannot be read here."""
    kind = path.suffix.lower()
    if not path.is_file():
        return "", "the file is not in the project"
    try:
        if kind == ".pdf":
            if not shutil.which("pdftotext"):
                return "", "the program `pdftotext` is not installed here"
            proc = subprocess.run(["pdftotext", "-q", str(path), "-"], capture_output=True, timeout=300)
            if proc.returncode != 0:
                return "", "`pdftotext` could not read it"
            text = proc.stdout.decode("utf-8", errors="replace")
        elif kind in TEXT_COPIES:
            text = path.read_text(encoding="utf-8", errors="replace")
        else:
            return "", "it is neither a text file (.txt, .md, .tex, .html) nor a PDF"
    except (OSError, subprocess.SubprocessError) as e:
        return "", f"it could not be read ({e})"
    if kind in (".html", ".htm"):
        text = html.unescape(re.sub(r"(?s)<[^>]*>", " ", text))
    return (text, "") if len(_words(text, True).split()) >= QUOTE_WORDS else ("", "there is no text in it")


def quotes(project: Project, node: Node, verdict: str, report: str) -> tuple[str, str]:
    """Look the passages quoted under `## The source says` up in the copy of the source that the project holds.
    Returns a line for the record and, when none of them is there, the reason not to take the `pass`."""
    if not (verdict == "pass" and node.kind == "cited" and node.ref):
        return "", ""
    text, why = _copy_text(project.root / node.ref)
    if why:
        return f"the quoted passages were not looked up in `{node.ref}`: {why}.", ""
    copy = [f" {_words(text, joined)} " for joined in (True, False)]  # a hyphen at a line end can be either
    m = re.search(r"(?im)^##\s+the source says\b.*$", report)
    section = re.split(r"(?m)^##\s+", report[m.end():])[0] if m else ""
    passages = [re.sub(r"(?m)^[ \t]*>+[ \t]?", "", q) for q in re.findall(r"(?m)(?:^[ \t]*>.*\n?)+", section)]

    def found(passage: str) -> bool:
        for joined in (True, False):
            w = _words(passage, joined).split()
            n = min(len(w), QUOTE_WORDS)
            runs = [f" {' '.join(w[i:i + n])} " for i in range(len(w) - n + 1)] if n >= SHORTEST_QUOTE else []
            if any(run in c for run in runs for c in copy):
                return True
        return False

    hits = sum(found(q) for q in passages)
    line = f"quoted passages found in `{node.ref}`: {hits} of {len(passages)}."
    if hits:
        return line, ""
    how = " (as `pdftotext` prints it)" if node.ref.lower().endswith(".pdf") else ""
    do = f"Quote the passage word for word from `{node.ref}`{how}, or give the verdict `gap` if the source does not say it."
    if not passages:
        return line, f"the report quotes no passage under `## The source says` (a block quote: lines starting with `>`). {do}"
    others = f", nor is any other of the {len(passages)} quoted" if len(passages) > 1 else ""
    return line, f"the quoted passage \"{clip(passages[0], 160)}\" is not in `{node.ref}`{others}. {do}"


def on_record(project: Project, node_id: str, report: str) -> Path | None:
    """The check record that already holds this very report, if there is one. A review is a new reading: the
    same text filed twice is an old file picked up, not a second referee."""
    def words(text: str) -> str:
        return " ".join(ln.strip() for ln in text.splitlines() if ln.strip() and not ln.startswith("> mathharness:"))

    mine = words(report)
    for rec in evidence.load(project).get(node_id, []):
        if rec.kind == "review" and mine and words(rec.body) == mine:
            return rec.path
    return None


def record(project: Project, ledger: Ledger, node: Node, verdict: str, by: str, report: str, model: str = "",
           kind: str = "review") -> Path:
    if verdict not in REVIEW_VERDICTS:
        raise ValueError(f"the verdict is one of {', '.join(REVIEW_VERDICTS)}")
    sig_hash, _ = latest_signature(ledger, node.id)
    return evidence.write(project, node.id, kind, verdict, ledger.bp.seal(node.id), by, report, model=model,
                          statement=node.statement_hash, signature=sig_hash)


# --- a reviewer of another program -----------------------------------------------------------------------
def external(project: Project, ledger: Ledger, node: Node, host: str, model: str = "", timeout: int = 1800) -> tuple[str, str, str]:
    """Hand the packet to another agent program, headless, and read its report and verdict from what it prints.
    Returns (verdict, report, model). The harness writes the record; the reviewer writes nothing."""
    from .hosts import book, headless

    prompt = packet(project, ledger, node, printed=True)
    result = headless(project, host, prompt, model=model, timeout=timeout, readonly=True,
                      usd=float(project.config["review"].get("usd") or 0))
    book(project, result, what=f"review {node.id}", host=host)
    text = result.text
    m = re.findall(r"(?im)^\s*\**VERDICT:?\**\s*:?\s*\**\s*(pass|gap|false)\b", text)
    if not m:
        raise RuntimeError(f"the {host} reviewer gave no `VERDICT:` line" + (f" ({result.error})" if result.error else "") +
                           (":\n" + text[-600:] if text else ""))
    return m[-1].lower(), text.strip(), result.model or model
