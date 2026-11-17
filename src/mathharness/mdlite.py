"""A small, safe Markdown to HTML converter for the page (`mh view`).

What it knows: paragraphs, `#` headings, *emphasis* and **strong**, `inline code`, fenced code blocks, ordered and
unordered (nested) lists, block quotes, [links](url), simple pipe tables, horizontal rules, and the blueprint's
own `[[id]]` / `[[id|text]]` links.

Mathematics passes through untouched for KaTeX: `$...$`, `$$...$$`, `\\(...\\)` and `\\[...\\]` are taken out
before any Markdown is read, HTML-escaped, and put back inside `<span class="math">` (or `<div class="math
display">` for a formula that is a paragraph of its own), delimiters included. A `$` inside code is not math.
Everything else is HTML-escaped: raw HTML in the source is shown as text, never executed.
"""

from __future__ import annotations

import html
import re
from collections.abc import Mapping

__all__ = ["to_html", "inline", "tex_to_text"]

_PH_OPEN, _PH_CLOSE = "\ue000", "\ue001"
_PH = re.compile(_PH_OPEN + r"(\d+)" + _PH_CLOSE)
_ID = r"[a-z0-9][a-z0-9-]*"
_WIKI = re.compile(r"\[\[(" + _ID + r")(?:\|([^\]\n]*))?\]\]")
_SAFE_URL = re.compile(r"^(?:https?:|mailto:|#|/|\./|\.\./|[A-Za-z0-9_.~%-][^:]*$)")


def _esc(text: str) -> str:
    return html.escape(text, quote=True)


class _Store:
    """Placeholders: fragments of finished HTML that the Markdown pass must not touch."""

    def __init__(self) -> None:
        self.items: list[str] = []

    def put(self, finished_html: str) -> str:
        self.items.append(finished_html)
        return f"{_PH_OPEN}{len(self.items) - 1}{_PH_CLOSE}"

    def restore(self, text: str) -> str:
        for _ in range(4):  # placeholders may nest (a link's text holding math)
            if _PH_OPEN not in text:
                break
            text = _PH.sub(lambda m: self.items[int(m.group(1))], text)
        return text


# --- protecting code and mathematics -------------------------------------------------------------------
_FENCE = re.compile(r"^( {0,3})(`{3,}|~{3,})[ \t]*([^\n`]*)$")
_CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)", re.S)
_MATH = re.compile(
    r"(?<!\\)\$\$(?P<dd>.+?)(?<!\\)\$\$"            # $$ ... $$
    r"|\\\[(?P<db>.+?)\\\]"                          # \[ ... \]
    r"|\\\((?P<ip>.+?)\\\)"                          # \( ... \)
    r"|(?<![\\$\w])\$(?P<id>[^\s$](?:[^$\n]|\n(?![ \t]*\n))*?(?<![\s\\]))\$(?![\d$])"  # $ ... $
    r"|(?<![\\$\w])\$(?P<i1>[^\s$])\$(?![\d$])",     # $x$
    re.S,
)


def _math_html(src: str, display: bool) -> str:
    cls = "math display" if display else "math"
    return f'<span class="{cls}">{_esc(src)}</span>'


def _protect_inline(text: str, store: _Store) -> str:
    """Code spans first (so a `$` in code is not math), then the four kinds of mathematics."""
    def code(m: re.Match[str]) -> str:
        body = m.group(2)
        if body.startswith(" ") and body.endswith(" ") and body.strip():
            body = body[1:-1]
        return store.put("<code>" + _esc(body) + "</code>")

    text = _CODE_SPAN.sub(code, text)

    def math(m: re.Match[str]) -> str:
        display = m.group("dd") is not None or m.group("db") is not None
        return store.put(_math_html(m.group(0), display))

    return _MATH.sub(math, text)


# --- inline Markdown ---------------------------------------------------------------------------------
_LINK = re.compile(r"\[([^\]\n]+)\]\(\s*((?:[^()\s]|\([^()\s]*\))+)(?:\s+&quot;([^\n]*?)&quot;)?\s*\)")
_STRONG = re.compile(r"(\*\*|__)(?=\S)(.+?)(?<=\S)\1", re.S)
_EM_STAR = re.compile(r"(?<![*\w])\*(?=[^\s*])(.+?)(?<=[^\s*])\*(?![*\w])", re.S)
_EM_UND = re.compile(r"(?<![_\w])_(?=[^\s_])(.+?)(?<=[^\s_])_(?![_\w])", re.S)
_BACKSLASH = re.compile(r"\\([\\`*_{}\[\]()#+\-.!|>~$])")


def _ref_html(node_id: str, text: str | None, links: Mapping[str, Mapping[str, str]] | None, store: _Store) -> str:
    """`[[id]]`: the statement's title, or for a definition its defined word; `[[id|text]]`: the text."""
    attrs = f'href="#s-{node_id}" data-ref="{node_id}"'
    info = links.get(node_id) if links is not None else None
    cls = ["ref"]
    if text is not None:
        inner = _inline_text(text, links, store)
    elif links is None:
        inner = _esc(node_id)
        attrs += ' data-bare="1"'
    elif info is None:
        inner = _esc(node_id)
    elif info.get("kind") == "definition":
        inner = _esc(node_id.replace("-", " "))
        cls.append("term")
    else:
        inner = _inline_text(str(info.get("title") or node_id), None, store)
    if links is not None and info is None:
        cls.append("missing")
        attrs += ' title="not in the blueprint"'
    elif info is not None and info.get("tip"):
        attrs += f' title="{_esc(str(info["tip"]))}"'
    return store.put(f'<a class="{" ".join(cls)}" {attrs}>{inner}</a>')


def _inline_text(text: str, links: Mapping[str, Mapping[str, str]] | None, store: _Store) -> str:
    """Inline Markdown of text whose code and mathematics are already protected; returns HTML with placeholders."""
    text = _BACKSLASH.sub(lambda m: store.put(_esc(m.group(1))), text)
    text = _WIKI.sub(lambda m: _ref_html(m.group(1), m.group(2), links, store), text)
    text = _esc(text)

    def link(m: re.Match[str]) -> str:
        label, url, title = m.group(1), html.unescape(m.group(2)), m.group(3)
        inner = _inline_text(html.unescape(label), links, store)
        if not _SAFE_URL.match(url):
            return store.put(inner)
        t = f' title="{title}"' if title else ""
        ext = ' rel="noopener noreferrer"' if url.startswith(("http:", "https:")) else ""
        return store.put(f'<a href="{_esc(url)}"{t}{ext}>{inner}</a>')

    text = _LINK.sub(link, text)
    text = _STRONG.sub(lambda m: "<strong>" + m.group(2) + "</strong>", text)
    text = _EM_STAR.sub(lambda m: "<em>" + m.group(1) + "</em>", text)
    text = _EM_UND.sub(lambda m: "<em>" + m.group(1) + "</em>", text)
    return text


# --- blocks ------------------------------------------------------------------------------------------
_HR = re.compile(r"^ {0,3}([-*_])(?:[ \t]*\1){2,}[ \t]*$")
_HEADING = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.*?)[ \t]*#*[ \t]*$")
_ITEM = re.compile(r"^( *)([-*+]|\d{1,9}[.)])[ \t]+(.*)$")
_ITEM_EMPTY = re.compile(r"^( *)([-*+]|\d{1,9}[.)])[ \t]*$")
_QUOTE = re.compile(r"^ {0,3}> ?(.*)$")
_TABLE_SEP = re.compile(r"^ *\|? *:?-{2,}:? *(\| *:?-{2,}:? *)*\|? *$")


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def _item_match(line: str) -> re.Match[str] | None:
    return _ITEM.match(line) or _ITEM_EMPTY.match(line)


def _starts_block(line: str) -> bool:
    return bool(_HEADING.match(line) or _HR.match(line) or _QUOTE.match(line) or _item_match(line)
                or _PH_FENCE.match(line))


_PH_FENCE = re.compile(r"^ *" + _PH_OPEN + r"\d+" + _PH_CLOSE + r"\u0001 *$")  # a protected code block


def _split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


class _Blocks:
    def __init__(self, links: Mapping[str, Mapping[str, str]] | None, store: _Store, shift: int):
        self.links, self.store, self.shift = links, store, shift

    def inline(self, text: str) -> str:
        return _inline_text(text, self.links, self.store)

    def render(self, lines: list[str]) -> list[str]:
        out: list[str] = []
        i, n = 0, len(lines)
        while i < n:
            line = lines[i]
            if not line.strip():
                i += 1
                continue
            if _PH_FENCE.match(line):
                out.append(line.strip().rstrip("\u0001"))
                i += 1
                continue
            m = _HEADING.match(line)
            if m:
                level = min(6, len(m.group(1)) + self.shift)
                out.append(f"<h{level}>{self.inline(m.group(2))}</h{level}>")
                i += 1
                continue
            if _HR.match(line):
                out.append("<hr>")
                i += 1
                continue
            if _QUOTE.match(line):
                body: list[str] = []
                while i < n and lines[i].strip():
                    q = _QUOTE.match(lines[i])
                    body.append(q.group(1) if q else lines[i])
                    i += 1
                out.append("<blockquote>" + "".join(self.render(body)) + "</blockquote>")
                continue
            if _item_match(line):
                i = self.list_block(lines, i, out)
                continue
            if "|" in line and i + 1 < n and _TABLE_SEP.match(lines[i + 1]) and "-" in lines[i + 1]:
                i = self.table(lines, i, out)
                continue
            para: list[str] = []
            while i < n and lines[i].strip() and not (para and _starts_block(lines[i])):
                para.append(lines[i].strip())
                i += 1
            out.append(self.paragraph("\n".join(para)))
        return out

    def paragraph(self, text: str) -> str:
        m = _PH.fullmatch(text.strip())
        if m and self.store.items[int(m.group(1))].startswith('<span class="math display">'):
            frag = self.store.items[int(m.group(1))]
            return '<div class="math display">' + frag[len('<span class="math display">'):-len("</span>")] + "</div>"
        return "<p>" + self.inline(text) + "</p>"

    def table(self, lines: list[str], i: int, out: list[str]) -> int:
        head = _split_row(lines[i])
        aligns = []
        for c in _split_row(lines[i + 1]):
            left, right = c.startswith(":"), c.endswith(":")
            aligns.append("center" if left and right else "right" if right else "left" if left else "")
        rows: list[list[str]] = []
        i += 2
        while i < len(lines) and lines[i].strip() and "|" in lines[i]:
            rows.append(_split_row(lines[i]))
            i += 1

        def cell(tag: str, k: int, text: str) -> str:
            a = aligns[k] if k < len(aligns) else ""
            style = f' style="text-align:{a}"' if a else ""
            return f"<{tag}{style}>{self.inline(text)}</{tag}>"

        parts = ['<div class="table"><table><thead><tr>']
        parts += [cell("th", k, c) for k, c in enumerate(head)]
        parts.append("</tr></thead><tbody>")
        for r in rows:
            r = (r + [""] * len(head))[: max(len(head), 1)]
            parts.append("<tr>" + "".join(cell("td", k, c) for k, c in enumerate(r)) + "</tr>")
        parts.append("</tbody></table></div>")
        out.append("".join(parts))
        return i

    def list_block(self, lines: list[str], i: int, out: list[str]) -> int:
        first = _item_match(lines[i])
        assert first is not None
        base = len(first.group(1))
        ordered = first.group(2)[0].isdigit()
        items: list[list[str]] = []
        loose = False
        n = len(lines)
        while i < n:
            m = _item_match(lines[i])
            if not m or len(m.group(1)) != base or m.group(2)[0].isdigit() != ordered:
                break
            marker_end = len(m.group(1)) + len(m.group(2))
            text = m.group(3) if m.re is _ITEM else ""
            after = lines[i][marker_end:]
            spaces = len(after) - len(after.lstrip(" ")) if text else 1
            content_indent = marker_end + (spaces if 1 <= spaces <= 4 else 1)
            body = [text]
            i += 1
            while i < n:
                ln = lines[i]
                if not ln.strip():
                    # a blank line: the item goes on only if the next non-blank line is indented under it
                    j = i
                    while j < n and not lines[j].strip():
                        j += 1
                    if j < n and _indent(lines[j]) > base and not (_item_match(lines[j]) and _indent(lines[j]) == base):
                        body += [""] * (j - i)
                        i = j
                        loose = loose or not _item_match(lines[j])
                        continue
                    if j < n and (mm := _item_match(lines[j])) and len(mm.group(1)) == base:
                        loose = True
                    break
                im = _item_match(ln)
                if im and _indent(ln) <= base:
                    break
                if _indent(ln) <= base and (_HEADING.match(ln) or _HR.match(ln) or _QUOTE.match(ln)):
                    break
                body.append(ln[content_indent:] if _indent(ln) >= content_indent else ln.lstrip(" "))
                i += 1
            items.append(body)
        tag = "ol" if ordered else "ul"
        start = ""
        if ordered:
            num = int(re.match(r"\d+", first.group(2)).group(0))  # type: ignore[union-attr]
            if num != 1:
                start = f' start="{num}"'
        parts = [f"<{tag}{start}>"]
        for body in items:
            blocks = self.render(body)
            if not loose and blocks and blocks[0].startswith("<p>"):
                blocks[0] = blocks[0][3:-4]
            parts.append("<li>" + "".join(blocks) + "</li>")
        parts.append(f"</{tag}>")
        out.append("".join(parts))
        return i


def _protect_fences(text: str, store: _Store) -> str:
    out: list[str] = []
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        m = _FENCE.match(lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        fence, lang = m.group(2), m.group(3).strip().split(" ")[0]
        indent = len(m.group(1))
        body: list[str] = []
        i += 1
        while i < len(lines) and not re.match(r"^ {0,3}" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}\s*$",
                                              lines[i]):
            ln = lines[i]
            body.append(ln[indent:] if ln[:indent].strip() == "" else ln)
            i += 1
        i += 1  # the closing fence (or the end)
        cls = f' class="language-{_esc(lang)}"' if lang else ""
        out.append(store.put(f"<pre><code{cls}>{_esc(chr(10).join(body))}</code></pre>") + "\u0001")
    return "\n".join(out)


def to_html(text: str, *, links: Mapping[str, Mapping[str, str]] | None = None, level_shift: int = 0) -> str:
    """Markdown with mathematics to safe HTML.

    `links` maps a statement id to {"kind", "title", "tip"}: a bare `[[id]]` then shows the statement's title, or,
    for a definition, its id as a word ("[[even-number]]" reads "even number"). Without `links`, a bare `[[id]]`
    shows the id and carries `data-bare="1"` for the page's script. `level_shift` demotes `#` headings."""
    if not text:
        return ""
    store = _Store()
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace(_PH_OPEN, "").replace(_PH_CLOSE, "")
    text = text.replace("\u0001", "").replace("\t", "    ")
    text = _protect_fences(text, store)
    text = _protect_inline(text, store)
    blocks = _Blocks(links, store, level_shift).render(text.split("\n"))
    return store.restore("\n".join(blocks))


def inline(text: str, *, links: Mapping[str, Mapping[str, str]] | None = None) -> str:
    """One line of Markdown (a title) to HTML, without a surrounding paragraph."""
    if not text:
        return ""
    store = _Store()
    text = " ".join(text.replace(_PH_OPEN, "").replace(_PH_CLOSE, "").split())
    return store.restore(_inline_text(_protect_inline(text, store), links, store))


# --- mathematics as plain text (for places KaTeX does not reach: SVG labels, tooltips) ---------------------
_TEX_SYMBOLS = {
    "le": "≤", "leq": "≤", "ge": "≥", "geq": "≥", "ne": "≠", "neq": "≠", "equiv": "≡", "not\\equiv": "≢",
    "cdot": "·", "times": "×", "cdots": "⋯", "ldots": "…", "dots": "…", "infty": "∞", "to": "→",
    "rightarrow": "→", "mapsto": "↦", "in": "∈", "notin": "∉", "subset": "⊂", "subseteq": "⊆", "cup": "∪",
    "cap": "∩", "setminus": "∖", "emptyset": "∅", "forall": "∀", "exists": "∃", "neg": "¬", "land": "∧",
    "lor": "∨", "pm": "±", "mp": "∓", "approx": "≈", "sim": "∼", "simeq": "≃", "cong": "≅", "mid": "∣",
    "nmid": "∤", "sum": "∑", "prod": "∏", "int": "∫", "partial": "∂", "nabla": "∇", "sqrt": "√",
    "alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "epsilon": "ε", "varepsilon": "ε", "zeta": "ζ",
    "eta": "η", "theta": "θ", "vartheta": "ϑ", "iota": "ι", "kappa": "κ", "lambda": "λ", "mu": "μ", "nu": "ν",
    "xi": "ξ", "pi": "π", "rho": "ρ", "sigma": "σ", "tau": "τ", "upsilon": "υ", "phi": "φ", "varphi": "φ",
    "chi": "χ", "psi": "ψ", "omega": "ω", "Gamma": "Γ", "Delta": "Δ", "Theta": "Θ", "Lambda": "Λ", "Xi": "Ξ",
    "Pi": "Π", "Sigma": "Σ", "Phi": "Φ", "Psi": "Ψ", "Omega": "Ω", "ell": "ℓ", "langle": "⟨", "rangle": "⟩",
    "lfloor": "⌊", "rfloor": "⌋", "lceil": "⌈", "rceil": "⌉", "circ": "∘", "oplus": "⊕", "otimes": "⊗",
    "mathbb{N}": "ℕ", "mathbb{Z}": "ℤ", "mathbb{Q}": "ℚ", "mathbb{R}": "ℝ", "mathbb{C}": "ℂ", "mathbb{F}": "𝔽",
    "N": "ℕ", "Z": "ℤ", "Q": "ℚ", "R": "ℝ", "C": "ℂ", "bmod": "mod", "mod": "mod", "gcd": "gcd", "log": "log",
    "ln": "ln", "exp": "exp", "sin": "sin", "cos": "cos", "tan": "tan", "deg": "deg", "det": "det",
    "max": "max", "min": "min", "lim": "lim", "dim": "dim", "ker": "ker", "quad": " ", "qquad": "  ",
}
_SUP = str.maketrans("0123456789+-=()ni", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱ")
_SUB = str.maketrans("0123456789+-=()", "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎")


def _tex_math(src: str) -> str:
    s = src
    s = re.sub(r"\\not\s*\\equiv", "≢", s)
    s = re.sub(r"\\[dt]?frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r"\1/\2", s)
    s = re.sub(r"\\pmod\s*\{([^{}]*)\}", r"(mod \1)", s)
    s = re.sub(r"\\pmod\s*(\w+)", r"(mod \1)", s)
    s = re.sub(r"\\mathbb\s*\{?([NZQRCF])\}?", lambda m: _TEX_SYMBOLS["mathbb{" + m.group(1) + "}"], s)
    s = re.sub(r"\\(?:mathrm|mathbf|mathit|mathsf|mathcal|operatorname|text|textbf|textit|emph)\s*\{([^{}]*)\}",
               r"\1", s)
    s = re.sub(r"\\([A-Za-z]+)", lambda m: _TEX_SYMBOLS.get(m.group(1), m.group(1)), s)
    s = re.sub(r"\^\{([0-9+\-=()ni]+)\}|\^([0-9+\-=()ni])", lambda m: (m.group(1) or m.group(2)).translate(_SUP), s)
    s = re.sub(r"_\{([0-9+\-=()]+)\}|_([0-9])", lambda m: (m.group(1) or m.group(2)).translate(_SUB), s)
    s = s.replace("\\,", " ").replace("\\;", " ").replace("\\!", "").replace("\\{", "{").replace("\\}", "}")
    s = s.replace("{", "").replace("}", "").replace("\\", "")
    return " ".join(s.split())


def tex_to_text(text: str) -> str:
    """A title or a statement with its mathematics turned into plain Unicode, as well as it goes ($P_n$ -> P_n)."""
    def repl(m: re.Match[str]) -> str:
        body = next(g for g in (m.group("dd"), m.group("db"), m.group("ip"), m.group("id"), m.group("i1"))
                    if g is not None)
        return _tex_math(body)

    out = _MATH.sub(repl, text or "")
    out = _WIKI.sub(lambda m: m.group(2) or m.group(1).replace("-", " "), out)
    out = re.sub(r"\*\*|__|`", "", out)
    return " ".join(out.split())
