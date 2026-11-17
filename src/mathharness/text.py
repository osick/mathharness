"""What `mh status`, `mh brief`, `mh next` and `mh show` print: the whole picture, in the terminal."""

from __future__ import annotations

import json
import os
import sys

from . import journal
from .project import Project
from .status import GLYPH, Ledger

COLORS = {"open": "90", "claimed": "33", "gap": "31", "reviewed": "32", "verified": "1;32", "refuted": "1;31",
          "cited": "36", "definition": "36"}
ACTION_HELP = {
    "plan": "split the goal into statements that can be proved",
    "prove": "write its proof",
    "fix": "repair the proof, or change the statement",
    "review": "have it checked by someone who did not write it",
    "verify": "mh verify {id}",
    "reroute": "find another way: it is false",
}


# The mark of mathharness, a Hilbert curve: one line that visits every cell, from the question to the answer.
MARK = (
    "┌─┐ ┌─┐ ┌─┐ ┌─┐",
    "│ └─┘ │ │ └─┘ │",
    "└─┐ ┌─┘ └─┐ ┌─┘",
    "┌─┘ └─────┘ └─┐",
    "│ ┌───┐ ┌───┐ │",
    "└─┘ ┌─┘ └─┐ └─┘",
    "┌─┐ └─┐ ┌─┘ ┌─┐",
    "● └───┘ └───┘ ■",
)
TAGLINE = "agents prove · referees check · you decide"


def render_banner(project: Project | None = None, ledger: Ledger | None = None) -> str:
    """What a person sees when a session opens: the mark, and in a project where the research stands."""
    from . import __version__

    side = [f"mathharness {__version__}", TAGLINE, ""]
    if project is None or ledger is None:
        side += ["A research blueprint: every statement is checked", "before it counts.", "", "Start with: mh init <folder>"]
    elif not project.problem_frozen():
        side += [clip(project.problem_title(), 60), "The problem is not set up yet.", "", 'Say: "set up the problem with me"']
    else:
        done, total = ledger.progress()
        waiting = sum(1 for e in journal.load(project) if e.open)
        side += [clip(project.problem_title(), 60)]
        side += ["The goal is solid." if ledger.goal_reached() else f"{done} of {total} statements on the route to the goal are solid"]
        side += [f"{waiting} question{'s' if waiting != 1 else ''} wait{'' if waiting != 1 else 's'} for you" if waiting else ""]
        side += ['Say: "where are we?" or "go on"']
    width = max(len(row) for row in MARK)
    rows = [f"{MARK[i]:<{width}}   {side[i] if i < len(side) else ''}".rstrip() for i in range(len(MARK))]
    return "\n".join(rows)


def color_on() -> bool:
    return sys.stdout.isatty() and not os.environ.get("NO_COLOR")


def paint(text: str, code: str) -> str:
    return f"\033[{code}m{text}\033[0m" if color_on() else text


def clip(text: str, width: int) -> str:
    text = " ".join(text.split())
    return text if len(text) <= width else text[: max(1, width - 1)].rstrip() + "…"


def status_word(ledger: Ledger, node_id: str) -> str:
    st = ledger.states[node_id]
    word = st.status + (f" ({st.how})" if st.how else "")
    if st.status == "cited" and st.review is None:
        word += ", source not compared"
    elif st.status in ("reviewed", "verified", "cited") and not st.solid:
        word += ", rests on unchecked"
    if st.signed is not None and st.signed.verdict == "pass":
        word += ", signed"
    return word


def node_line(ledger: Ledger, node_id: str, width: int = 46) -> str:
    st, node = ledger.states[node_id], ledger.bp[node_id]
    glyph = paint(GLYPH.get(st.status, "?"), COLORS.get(st.status, "0"))
    return f"  {glyph} {node_id:<24.24} {clip(node.title, width):<{width}} {paint(status_word(ledger, node_id), COLORS.get(st.status, '0'))}"


def spent(project: Project) -> tuple[float, int, float]:
    """Money, runs and hours of the unattended runs, from their own reports."""
    usd, n, secs = 0.0, 0, 0.0
    f = project.journal_dir / "runs.jsonl"
    if f.is_file():
        for line in f.read_text(encoding="utf-8").splitlines():
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            usd += float(row.get("usd") or 0)
            secs += float(row.get("seconds") or 0)
            n += 1
    return usd, n, secs / 3600


def bar(done: int, total: int, width: int = 24) -> str:
    if total == 0:
        return "░" * width
    k = round(width * done / total)
    return "█" * k + "░" * (width - k)


def render_status(project: Project, ledger: Ledger, show_all: bool = False, brief: bool = False) -> str:
    out: list[str] = []
    bp = ledger.bp
    out.append(paint(project.problem_title(), "1"))
    goals = [g for g in project.goals if g in bp]
    for g in goals:
        out.append(f"goal   {clip(bp[g].title, 70)} [{g}]  {paint(status_word(ledger, g), COLORS.get(ledger.states[g].status, '0'))}")
    if not goals:
        out.append("goal   (not stated yet: blueprint/" + (project.goals[0] if project.goals else "main") + ".md)")
    done, total = ledger.progress()
    usd, runs, hours = spent(project)
    line = f"route  {done} of {total} statements solid  {bar(done, total)}"
    if runs:
        line += f"   unattended runs: {runs}, ${usd:.2f}, {hours:.1f} h"
    out.append(line)
    if ledger.goal_reached():
        out.append(paint("       The goal is solid: it and everything it rests on is checked.", "1;32"))

    entries = journal.load(project)
    questions = [e for e in entries if e.open]
    if questions:
        out += ["", paint(f"needs you ({len(questions)})", "1")]
        for i, q in enumerate(questions, start=1):
            out.append(f"  {i}. {clip(q.title, 200)}" + ("  (an unattended run waits for this)" if q.meta.get("blocking") else ""))
        out.append('     answer with: mh answer <number> "..."')

    steps = ledger.next_steps()
    if steps:
        out += ["", paint("next", "1")]
        for action, node_id, why in steps[: 12 if not show_all else None]:
            if node_id:
                out.append(f"  {action:<8}{node_id:<24.24} {clip(bp[node_id].title, 34):<34} {clip(why, 70)}")
            else:
                out.append(f"  {action:<8}{why}")
        if len(steps) > 12 and not show_all:
            out.append(f"  … and {len(steps) - 12} more (mh next)")

    route = ledger.route()
    if route:
        out += ["", paint("the route to the goal", "1")]
        shown = route if (show_all or brief or len(route) <= 40) else [n for n in route if not ledger.states[n].solid][:40]
        for n in shown:
            out.append(node_line(ledger, n))
        if len(shown) < len(route):
            out.append(f"  … {len(route) - len(shown)} solid statements not shown (mh status --all)")
    off = ledger.off_route()
    if off:
        out.append("")
        if show_all:
            out.append(paint("not on the route to the goal", "1"))
            out += [node_line(ledger, n) for n in off]
        else:
            out.append(f"{len(off)} statement(s) are not on the route to the goal (mh status --all)")
    dead = [e for e in entries if e.kind == "dead-end"]
    if dead and not brief:
        out.append(f"{len(dead)} dead end(s) on record (mh log)")
    return "\n".join(out)


RULES = """\
how this works (the short version; the full one is the mh-work skill)
  - The blueprint is the research: one Markdown file per statement in blueprint/, linked by `uses` and [[links]].
  - Work on the route to the goal. `mh next` says what is worth doing; `mh show <id>` shows one statement.
  - Refute before you prove: try small cases and a quick computation first. Explore freely in notes/ and code/.
  - A status is never written down. Write the proof; `mh check`; then have it reviewed by a fresh reviewer
    (`mh packet <id>` is what they read; they record with `mh review`). Fix what they find, and review again.
  - Something that failed is worth as much as something that worked: `mh log --dead-end "what" --why "why"`.
  - PROBLEM.md is the mathematician's. Never edit it, never edit anything under checks/.
  - Only the mathematician can settle it? `mh ask "..."`, then go on with something else."""


def render_brief(project: Project, ledger: Ledger) -> str:
    out = [render_status(project, ledger, brief=True)]
    entries = journal.load(project)
    dead = [e for e in entries if e.kind == "dead-end"]
    if dead:
        out += ["", "dead ends (do not try these again unless what killed them has changed)"]
        for e in dead[-25:]:
            why = str(e.meta.get("why") or "")
            reopen = str(e.meta.get("reopen_if") or "")
            out.append(f"  ✗ {clip(e.title, 80)}" + (f" — {clip(why, 110)}" if why else "") + (f" (reopen if: {clip(reopen, 60)})" if reopen else ""))
    answered = [e for e in entries if e.kind == "question" and not e.open][-5:]
    decisions = [e for e in entries if e.kind == "decision"][-5:]
    if answered or decisions:
        out += ["", "what the mathematician said (taken as given)"]
        for e in answered:
            ans = e.body.split("## Answer", 1)[-1].strip() if "## Answer" in e.body else ""
            out.append(f"  ! {clip(e.title, 60)} → {clip(ans, 110)}")
        for e in decisions:
            out.append(f"  ! {clip(e.title, 60)}" + (f": {clip(e.body, 110)}" if e.body.strip() else ""))
    notes = [e for e in entries if e.kind == "note"][-5:]
    if notes:
        out += ["", "latest notes"]
        out += [f"  · {e.at[:10]} {clip(e.title, 100)}" for e in notes]
    out += ["", RULES]
    return "\n".join(out)


def render_show(project: Project, ledger: Ledger, node_id: str) -> str:
    bp = ledger.bp
    node, st = bp[node_id], ledger.states[node_id]
    out = [paint(f"{node.title}", "1") + f"  [{node_id}]  {node.kind}",
           f"status  {paint(status_word(ledger, node_id), COLORS.get(st.status, '0'))}"]
    for note in st.notes:
        out.append(f"        - {note}")
    if st.weak:
        out.append("        - rests on: " + ", ".join(f"{d} ({ledger.states[d].status})" for d in st.weak))
    out.append(f"file    {project.rel(node.path)}")
    if node.source:
        out.append(f"source  {node.source}")
    if node.lean:
        out.append("lean    " + ", ".join(node.lean))
    if node.check:
        out.append(f"check   {node.check}")
        out.append(f"bounds  {node.bounds}")
    out += ["", node.statement.strip() or "(no statement)"]
    if node.proof.strip():
        out += ["", "Proof.", node.proof.strip()]
    if node.uses:
        out += ["", "uses"]
        for d in node.uses:
            out.append(node_line(ledger, d) if d in bp else f"  ! {d} (not in the blueprint)")
    users = bp.used_by(node_id)
    if users:
        out += ["", "used by"] + [node_line(ledger, u) for u in users]
    recs = ledger.records.get(node_id, [])
    if recs:
        out += ["", "checks"]
        for r in recs:
            current = "" if r.seal == st.seal else "  (of an older text)"
            out.append(f"  {r.at[:16].replace('T', ' ')}  {r.kind:<6} {r.verdict:<5} {r.by}{current}  {project.rel(r.path)}")
    return "\n".join(out)
