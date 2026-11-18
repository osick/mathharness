"""`mh paper`: the blueprint as LaTeX.

`paper/statements.tex` is generated from the blueprint every time: each statement in the order of the argument,
as a theorem environment with its proof and a line saying how far it is checked. `paper/main.tex` is the frame -
title, introduction, discussion - written once and then the author's.
"""

from __future__ import annotations

import re
from pathlib import Path

from .project import Project
from .status import Ledger

ENV = {
    "definition": "definition", "lemma": "lemma", "proposition": "proposition", "theorem": "theorem",
    "corollary": "corollary", "conjecture": "conjecture", "computation": "computation", "cited": "theorem",
}
NAME = {
    "definition": "Definition", "lemma": "Lemma", "proposition": "Proposition", "theorem": "Theorem",
    "corollary": "Corollary", "conjecture": "Conjecture", "computation": "Computation", "cited": "Theorem",
}
_MATH = re.compile(r"(\$\$.*?\$\$|\\\[.*?\\\]|\\\(.*?\\\)|(?<![\\$])\$(?!\$)(?:\\.|[^$\\])+?\$)", re.S)
_LINK = re.compile(r"\[\[([a-z0-9][a-z0-9-]*)(?:\|([^\]]*))?\]\]")

MAIN = r"""\documentclass[11pt]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage[margin=1.2in]{geometry}
\usepackage[colorlinks,allcolors=blue!50!black]{hyperref}

\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}
\newtheorem{conjecture}[theorem]{Conjecture}
\theoremstyle{definition}
\newtheorem{definition}[theorem]{Definition}
\newtheorem{computation}[theorem]{Computation}
% How far a statement is checked, as mathharness computed it when this file was exported.
\newcommand{\mhstatus}[1]{\par\smallskip\noindent{\footnotesize\textit{Checked: #1.}}\par\medskip}

\title{TITLE}
\author{}
\date{\today}

\begin{document}
\maketitle

\begin{abstract}
% What is asked, what is shown, how far it is checked.
\end{abstract}

\section{Introduction}
% The question, why it matters, what is known (with citations), what is new here.
% The overview of the argument: which statement is the heart, how the pieces fit.

\section{Results}
% Generated from the blueprint by `mh paper`; do not edit statements.tex, it is rewritten.
\input{statements}

\section{Discussion}
% What stays open. What was tried and failed, and why.

\section*{Use of AI}
% Which agents did what, and what checked their work (independent review, Lean, re-run computations).

\end{document}
"""


def _escape(text: str) -> str:
    return re.sub(r"(?<!\\)([&%#_])", r"\\\1", text)


def _inline(text: str, ledger: Ledger, prefix: str = "s:") -> str:
    def link(m: re.Match[str]) -> str:
        node_id, label = m.group(1), m.group(2)
        if node_id not in ledger.bp:
            return _escape(label or node_id)
        if ledger.bp[node_id].kind == "definition":  # a defined term, used as a word: "every [[solvable]] n"
            return f"\\hyperref[{prefix}{node_id}]{{{_escape(label or node_id.replace('-', ' '))}}}"
        name = NAME.get(ledger.bp[node_id].kind, "Statement")
        ref = f"{name}~\\ref{{{prefix}{node_id}}}"
        return f"{_escape(label)} ({ref})" if label else ref

    keep: list[str] = []

    def stash(piece: str) -> str:
        keep.append(piece)
        return f"\x00{len(keep) - 1}\x00"

    def math(m: re.Match[str]) -> str:  # mathematics: as it is
        part = m.group(0)
        return stash("\\[" + part[2:-2] + "\\]" if part.startswith("$$") else part)

    text = _MATH.sub(math, text)
    text = _LINK.sub(lambda m: stash(link(m)), text)
    text = re.sub(r"`([^`]+)`", lambda m: stash("\\texttt{" + _escape(m.group(1)) + "}"), text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
                  lambda m: stash("\\href{" + m.group(2) + "}{" + _escape(m.group(1)) + "}"), text)
    text = _escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", text, flags=re.S)
    text = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"\\emph{\1}", text, flags=re.S)
    for _ in range(3):  # stashed pieces can sit inside one another
        text = re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m.group(1))], text)
    return text


def to_latex(text: str, ledger: Ledger, prefix: str = "s:") -> str:
    """Markdown as the blueprint uses it, to LaTeX. Mathematics passes through untouched. A link to a statement
    becomes a reference to the label `prefix` + its id."""
    out: list[str] = []
    stack: list[str] = []  # open list environments
    para: list[str] = []
    lines = text.replace("\r\n", "\n").split("\n")
    i = 0

    def flush() -> None:
        if para:
            out.append(_inline("\n".join(para), ledger, prefix))
            para.clear()

    def close_lists() -> None:
        while stack:
            out.append(f"\\end{{{stack.pop()}}}")

    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith("```"):
            flush()
            close_lists()
            block: list[str] = []
            i += 1
            while i < len(lines) and not lines[i].lstrip().startswith("```"):
                block.append(lines[i])
                i += 1
            out.append("\\begin{verbatim}\n" + "\n".join(block) + "\n\\end{verbatim}")
        elif line.strip().startswith("$$") and not line.strip().endswith("$$", 2) or line.strip() == "$$":
            # a display formula spanning lines: keep it together
            block = [line]
            i += 1
            while i < len(lines) and "$$" not in lines[i]:
                block.append(lines[i])
                i += 1
            if i < len(lines):
                block.append(lines[i])
            para.append("\n".join(block))
        elif re.match(r"^\s*([-*]|\d+[.)])\s+", line):
            flush()
            env = "itemize" if re.match(r"^\s*[-*]\s", line) else "enumerate"
            if not stack:
                stack.append(env)
                out.append(f"\\begin{{{env}}}")
            item = re.sub(r"^\s*([-*]|\d+[.)])\s+", "", line)
            while i + 1 < len(lines) and lines[i + 1].startswith("  ") and not re.match(r"^\s*([-*]|\d+[.)])\s+", lines[i + 1]):
                i += 1
                item += "\n" + lines[i].strip()
            out.append("\\item " + _inline(item, ledger, prefix))
        elif not line.strip():
            flush()
            close_lists()
            out.append("")
        elif re.match(r"^#{1,6}\s+", line):
            flush()
            close_lists()
            out.append("\\paragraph{" + _inline(re.sub(r"^#{1,6}\s+", "", line).strip(), ledger, prefix) + "}")
        elif line.startswith(">"):
            para.append(line.lstrip("> "))
        else:
            if stack and not line.startswith(" "):
                close_lists()
            para.append(line)
        i += 1
    flush()
    close_lists()
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def order(ledger: Ledger) -> list[str]:
    """The statements in the order of the argument: what the goal rests on first, each after what it uses."""
    route = set(ledger.route())
    return [n for n in ledger.bp.order() if n in route] + [n for n in ledger.bp.order() if n not in route]


def statements_tex(project: Project, ledger: Ledger, solid_only: bool = False) -> str:
    bp = ledger.bp
    route = set(ledger.route())
    out = ["% Generated by `mh paper` from blueprint/. Do not edit: it is rewritten on every export.", ""]
    off_started = False
    for node_id in order(ledger):
        node, st = bp[node_id], ledger.states[node_id]
        if node.kind not in ENV or node.error:
            continue
        if solid_only and not st.solid:
            continue
        if node_id not in route and not off_started and route:
            off_started = True
            out += ["\\subsection*{Further results}", ""]
        env = ENV[node.kind]
        title = _inline(node.title, ledger)
        if node.kind == "cited":
            title += "; " + _inline(node.source, ledger)
        out.append(f"\\begin{{{env}}}[{title}]\\label{{s:{node_id}}}")
        out.append(to_latex(node.statement, ledger))
        out.append(f"\\end{{{env}}}")
        if node.kind in ("lemma", "proposition", "theorem", "corollary") and node.proof.strip():
            out += ["\\begin{proof}", to_latex(node.proof, ledger), "\\end{proof}"]
        if node.kind == "computation":
            out.append("\\noindent\\textit{Computation.} " + _inline(f"`{node.check}`. Bounds: {node.bounds}", ledger))
        word = _status_line(ledger, node_id)
        if word:
            out.append(f"\\mhstatus{{{word}}}")
        out.append("")
    return "\n".join(out)


def _status_line(ledger: Ledger, node_id: str) -> str:
    st, node = ledger.states[node_id], ledger.bp[node_id]
    if st.status in ("definition", "cited"):
        return ""
    words = {
        "open": "open; no proof" if node.kind != "conjecture" else "",
        "claimed": "not yet; the proof has not been reviewed independently",
        "gap": "a review found a gap in this proof",
        "reviewed": "reviewed independently" + (f" by {_who(st)}" if st.review else ""),
        "verified": ("verified in Lean, and its Lean statement compared with the text" if st.how == "Lean"
                     else "the computation re-runs, and was reviewed independently"),
        "refuted": "refuted",
    }
    word = words.get(st.status, st.status)
    if word and st.status in ("reviewed", "verified") and st.weak:
        names = ", ".join(f"{NAME.get(ledger.bp[d].kind, 'Statement')}~\\ref{{s:{d}}}" for d in st.weak)
        word += f"; rests on {names}, which {'is' if len(st.weak) == 1 else 'are'} not yet checked"
    return word


def _who(st) -> str:
    by = st.review.by if st.review else ""
    return _escape(by.replace("human:", "")) if by else "a referee"


def build(project: Project, out: Path | None = None, solid_only: bool = False) -> Path:
    ledger = Ledger(project)
    main = out or (project.root / "paper" / "main.tex")
    main.parent.mkdir(parents=True, exist_ok=True)
    (main.parent / "statements.tex").write_text(statements_tex(project, ledger, solid_only) + "\n", encoding="utf-8")
    if not main.exists():
        title = _inline(project.problem_title(), ledger)
        main.write_text(MAIN.replace("TITLE", title), encoding="utf-8")
    return main
