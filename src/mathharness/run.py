"""`mh run`: the research goes on while you are away, inside a budget.

One loop, no scheduler: start the agent program headless on the next piece of work, wait, book what it cost,
check the record, repeat. It stops when the goal is solid, the budget is spent, a question blocks it, nothing
moves any more, or you tell it to (Ctrl-C, or `mh run --stop` from another terminal).

One start of the program is a cycle. The agent is told when its cycle is stopped and goes on to a further piece
of work while it expects to finish it in time. A cycle that is cut off is booked with what was committed in it.
"""

from __future__ import annotations

import json
import time
from importlib import resources

from . import frontmatter, journal
from .blueprint import Blueprint
from .check import check
from .hosts import available, book, booked, headless, spec
from .project import Project
from .status import Ledger
from .text import render_brief

HEADER = """\
You are working on a mathematical research project, unattended: nobody is at the keyboard and nobody will
answer a question in this session. This is cycle {cycle} of a run with {left} left.
This cycle is stopped at {ends}, {minutes} minutes from now. What is not in the files and committed by then is lost.

Do a piece of work on the route to the goal, properly:
  - orient with the brief below (it is `mh brief`); take the first item under "next" that you can move;
  - work as the method below says, including the independent review of what you write;
  - leave the record consistent (`mh check` passes) and commit your work with git.
Then take the next piece, but only if you expect to finish it, reviewed and committed, before the cycle is
stopped: `mh next` says what is next and how long the cycle still has. Otherwise stop.
End with three lines for the mathematician: what you did, what it changed, what should come next.

Your shell commands are checked against a short list (`mh`, `python3`, `lake`, local `git`, `ls`, `cat`,
`mkdir`), and a refused command is lost work. So: one command per call, started from the project folder - no
`cd ... &&`, no `;`, no pipe; write and change files with your file tools, never with `cat >`, a here-document
or `sed -i`; put a longer computation in a file under `code/` or `notes/` and run it with `python3 <file>`.
A referee you start as a subagent is under the same list.

Where you would ask and the work can go on either way, do not wait for an answer and do not work around the
question: assume the answer you think most likely and act on it fully. Record the question with
`mh ask "..." --context "..."` and say there what you assumed and why, so that the mathematician can overturn
it. This holds for choices that can be undone. What only the mathematician may decide - the problem, the goal,
giving up the route - stays a question: record it and work on something else.
A cycle that only asks a question or writes a note has done no work. If what is next is hard, that is the job:
narrow it, split it, attack a special case, and leave either a new checked statement or a dead end with its reason.
{trouble}
---- the method ----

{method}

---- where things stand (mh brief) ----

{brief}
"""


def method_text() -> str:
    text = resources.files("mathharness.data").joinpath("skills/mh-work/SKILL.md").read_text(encoding="utf-8")
    return frontmatter.parse(text)[1]


def _snapshot(project: Project) -> tuple[str, str]:
    ledger = Ledger(project)
    sig = json.dumps(sorted((n, s.status, s.seal) for n, s in ledger.states.items()))
    head = project.git("rev-parse", "HEAD").stdout.strip() if project.is_git() else ""
    return sig, head


def _fmt(seconds: float) -> str:
    m = int(seconds // 60)
    return f"{m // 60} h {m % 60:02d} min" if m >= 60 else f"{m} min"


def run(project: Project, hours: float, usd: float, cycles: int, host: str, model: str, unattended: bool,
        say=print) -> int:
    if not available(project, host):
        say(f"`{host}` is not installed or not on the PATH. Install it, or choose another with --host.")
        return 2
    if spec(project, host).get("remote"):
        say(f"`{host}` runs on another machine and sees no file of this project, so it cannot work on it. It can "
            f"referee a statement: mh review <id> --via {host}. For a run, choose another program with --host.")
        return 2
    if project.is_git() and project.git("var", "GIT_COMMITTER_IDENT").returncode != 0:
        say("git does not know your name on this machine, so no work could be committed. Tell it once, then start again:\n"
            '  git config --global user.name "Your Name"\n  git config --global user.email you@example.org')
        return 2
    stop_file = project.state_dir / "STOP"
    stop_file.unlink(missing_ok=True)
    cfg = project.config["run"]
    cycle_seconds = int(float(cfg.get("cycle_minutes") or 45) * 60)
    deadline = time.time() + hours * 3600
    spent_usd, n, idle = 0.0, 0, 0
    ledger_file = project.journal_dir / "runs.jsonl"
    project.journal_dir.mkdir(exist_ok=True)
    say(f"Running on {host}" + (f" ({model})" if model else "") + f": at most {hours:g} h and ${usd:g}"
        + (f", {cycles} cycle(s)" if cycles else "") + ". Ctrl-C stops after the current cycle's work is saved.")
    reason = ""
    try:
        while True:
            ledger = Ledger(project)
            if ledger.goal_reached():
                g = next(g for g in project.goals if g in ledger.bp and ledger.states[g].solid)
                reason = f"the goal is solid ({ledger.bp[g].title} [{g}]); whether this statement answers your question is yours to say"
                break
            left_s, left_usd = deadline - time.time(), usd - spent_usd
            if left_s < 120:
                reason = "the time is spent"
                break
            if usd and left_usd < 0.25:
                reason = "the money is spent"
                break
            if cycles and n >= cycles:
                reason = f"{cycles} cycle(s) done"
                break
            if stop_file.exists():
                stop_file.unlink(missing_ok=True)
                reason = "you stopped it"
                break
            blocking = [e for e in journal.load(project) if e.open and e.meta.get("blocking")]
            if blocking:
                reason = "a question waits for you: " + blocking[0].title
                break
            if idle >= 2:
                reason = "two cycles in a row changed nothing"
                break
            n += 1
            errors = [f for f in check(project, Blueprint(project)) if f.level == "error"]
            trouble = ""
            if errors:
                trouble = "\nFIRST repair what `mh check` reports:\n" + "\n".join(f"  - {f.where}: {f.text}" for f in errors[:10]) + "\n"
            limit = int(min(cycle_seconds, left_s))
            ends = time.time() + limit
            prompt = HEADER.format(cycle=n, left=f"{_fmt(left_s)}" + (f" and ${left_usd:.2f}" if usd else ""),
                                   ends=time.strftime("%H:%M", time.localtime(ends)), minutes=limit // 60,
                                   trouble=trouble, method=method_text(), brief=render_brief(project, ledger))
            before, head_before = _snapshot(project)
            done_before, total_before = ledger.progress()
            say(f"\ncycle {n}: started {time.strftime('%H:%M')}; next: " +
                (", ".join(f"{a} {i}" for a, i, _ in ledger.next_steps()[:3]) or "plan"))
            _, lines_before = booked(project)
            res = headless(project, host, prompt, model=model, usd=max(0.0, left_usd) if usd else 0.0,
                           timeout=limit, unattended=unattended, tell={"MH_CYCLE_ENDS": str(int(ends))})
            nested, _ = booked(project, skip=lines_before)  # reviews the agent started through `mh review --via`
            spent_usd += res.usd + nested
            saved = _save_leftovers(project, n)
            after, head_after = _snapshot(project)
            done_after, total_after = Ledger(project).progress()
            changed = after != before or head_after != head_before or saved
            idle = 0 if changed else idle + 1
            report = res.text.strip()[-1200:] or _seen(project, head_before)
            book(project, res, what=f"cycle {n}", host=host, solid=[done_before, done_after],
                 route=[total_before, total_after], summary=report)
            if project.is_git():
                project.git("add", project.rel(ledger_file))
                project.git("commit", "-q", "--no-verify", "-m", f"mh run: cycle {n} booked (${res.usd + nested:.2f}, {_fmt(res.seconds)})")
            say(f"cycle {n}: {_fmt(res.seconds)}, ${res.usd + nested:.2f}; solid {done_before}/{total_before} → {done_after}/{total_after}"
                + (f"; {res.error}" if res.error else ""))
            if res.denied:
                say(f"    {len(res.denied)} tool call(s) were refused for lack of permission, e.g. {res.denied[0]}"
                    "\n    (allow them in the agent program's settings, or run inside a sandbox with --unattended)")
            tail = [ln for ln in report.split("\n") if ln.strip()][-3 if res.text.strip() else -8:]
            for ln in tail:
                say("    " + ln[:200])
            if res.error and not changed and "not installed" in res.error:
                reason = res.error
                break
    except KeyboardInterrupt:
        reason = "you stopped it"
        _save_leftovers(project, n)
    done, total = Ledger(project).progress()
    say(f"\nStopped: {reason}. {n} cycle(s), ${spent_usd:.2f}. {done} of {total} statements on the route are solid."
        "\nSee where things stand with `mh status`, or read it as a page with `mh view`.")
    return 0


def _seen(project: Project, head_before: str) -> str:
    """What the harness can say itself about a cycle whose agent gave no report (it was cut off, or it failed):
    the work that was committed in it."""
    done = project.git("log", "--reverse", "--format=%s", f"{head_before}..HEAD").stdout.splitlines() if head_before else []
    if not done:
        return "The agent gave no report, and nothing was committed in this cycle."
    return "The agent gave no report. Committed in this cycle:\n" + "\n".join(f"- {line}" for line in done)


def _save_leftovers(project: Project, cycle: int) -> bool:
    """Work an agent left uncommitted is kept, not lost."""
    if not project.is_git():
        return False
    if not project.git("status", "--porcelain").stdout.strip():
        return False
    project.git("add", "-A")
    done = project.git("commit", "-q", "--no-verify", "-m", f"mh run: cycle {cycle}, work the agent left uncommitted")
    return done.returncode == 0
