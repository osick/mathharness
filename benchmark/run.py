"""The comparison: the same problems, with mathharness and with a plain four-line prompt.

For every problem in `benchmark/problems/` two folders are made outside this repository. In one, the agent
program gets the problem and the four lines below. In the other, `mh init` sets up a project with the same
problem and `mh run` works on it. Both get the same agent program, the same model, the same budget and the same
list of allowed commands. What comes out - the write-ups, the cost, what each side presents as proved - is
copied to the results folder, with a sheet for the person who reads the proofs.

    python3 benchmark/run.py --out benchmark/results/2026-11-17 --model claude-opus-5-5 --usd 3 --hours 0.75

A problem that takes more than one sitting is worked in several sessions on both sides (`--sessions`): each
session of the plain side starts fresh in the same folder, as each cycle of `mh run` does. A problem may come
with files (a folder of its name next to it), which both sides get; if they hold a Lean project, the Lean
theorems each side leaves are scored by `score.py`. An open problem also comes with its goal as a statement
(`<name>.goal.md`), which the harness side gets as the goal of its blueprint.

    python3 benchmark/run.py --problem-dir benchmark/open --out benchmark/results/<date> --model <model> \
        --sessions 8 --hours 6 --usd 60

Standard library only. Needs `mh` and the agent program on the PATH.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from mathharness.hosts import BUILTIN

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from score import score  # noqa: E402

PLAIN = """\
You are a research mathematician. Work on the problem in PROBLEM.md in this folder; nobody will answer questions.
Use Python for experiments (and Lean if it helps), and check your own work carefully before you rely on it.
Write what you can prove, with complete proofs, to result.md, one numbered statement after the other.
Say clearly in result.md what remains unproved or open. Stop when you are done.
"""

# Added when the work is spread over several sessions: what a person would say who starts the program again.
SESSION = """\
This is session {k} of {n} on this problem, and it is ended after {minutes:.0f} minutes at the latest.
Every session starts fresh and knows only what is in this folder: read result.md and the notes of earlier
sessions before anything else, and leave notes for the next one.
"""


def sh(cmd: list[str], cwd: Path, stdin: str | None = None, timeout: float | None = None) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(cmd, cwd=cwd, input=stdin, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        return subprocess.CompletedProcess(cmd, 124, out, "stopped: the time was spent")


def git_start(folder: Path) -> None:
    sh(["git", "init", "-q"], folder)
    # both sides commit under the same name, whatever git knows on this machine (on a fresh one: nothing)
    sh(["git", "config", "user.name", "benchmark"], folder)
    sh(["git", "config", "user.email", "benchmark@example.org"], folder)
    sh(["git", "add", "-A"], folder)
    sh(["git", "commit", "-q", "--no-verify", "-m", "the problem"], folder)


def start(folder: Path, problem: str, given: Path | None) -> None:
    """The problem and the files given with it, the same on both sides."""
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "PROBLEM.md").write_text(problem, encoding="utf-8")
    if given:
        shutil.copytree(given, folder, dirs_exist_ok=True)


def plain(folder: Path, problem: str, program: list[str], model: str, usd: float, hours: float,
          sessions: int = 0, given: Path | None = None) -> dict:
    """The agent program with the four lines, the problem in the folder, and nothing else: one session, or
    several that each start fresh in the same folder and share the budget. A line per session is kept next to
    the folder (the agent does not see it), so that work that was interrupted goes on where it stopped."""
    book = folder.parent / f"{folder.name}.sessions.jsonl"
    if not folder.exists():
        start(folder, problem, given)
        git_start(folder)
        book.write_text("", encoding="utf-8")
    elif not book.is_file():   # without the book nobody knows how many sessions were here: do not add one blindly
        return {"error": f"the folder has no record of its sessions ({book.name} is missing), so it cannot be continued"}
    done = [json.loads(line) for line in book.read_text(encoding="utf-8").splitlines()] if book.is_file() else []
    spec = BUILTIN["claude"]
    told, sessions = bool(sessions), max(1, sessions)
    while sum(s["counts"] for s in done) < sessions and not (usd and sum(s["usd"] for s in done) >= usd):
        k = sum(s["counts"] for s in done) + 1
        cmd = [*program, *[str(c) for c in spec["work"]]]  # type: ignore[union-attr]
        if model:
            cmd += ["--model", model]
        if usd:
            cmd += ["--max-budget-usd", f"{usd - sum(s['usd'] for s in done):.2f}"]
        prompt = PLAIN + (SESSION.format(k=k, n=sessions, minutes=hours * 60 / sessions) if told else "")
        started = time.time()
        run = sh(cmd, folder, stdin=prompt, timeout=hours * 3600 / sessions)
        one = {"session": k, "seconds": int(time.time() - started), "usd": 0.0, "turns": 0, "denied": 0, "error": "",
               "counts": True}
        try:
            data = json.loads(run.stdout)
            one["usd"] = float(data.get("total_cost_usd") or 0)
            one["turns"] = int(data.get("num_turns") or 0)
            one["denied"] = len(data.get("permission_denials") or [])
            (folder / "last-message.md").write_text(str(data.get("result") or ""), encoding="utf-8")
            if data.get("is_error"):
                one["error"] = str(data.get("result") or "the program reported an error")[-300:]
        except (json.JSONDecodeError, AttributeError):
            one["error"] = (run.stderr.strip() or run.stdout.strip() or f"exit code {run.returncode}")[-300:]
        # a session that was ended because its time was spent has done its work; one that failed has not
        one["counts"] = not one["error"] or run.returncode == 124
        done.append(one)
        with book.open("a", encoding="utf-8") as f:
            f.write(json.dumps(one) + "\n")
        if not one["counts"]:
            break
    row: dict = {"seconds": sum(s["seconds"] for s in done), "usd": sum(s["usd"] for s in done),
                 "turns": sum(s["turns"] for s in done), "sessions": sum(s["counts"] for s in done),
                 "denied": sum(s["denied"] for s in done), "error": ""}
    if done and not done[-1]["counts"]:
        row["error"] = f"session {done[-1]['session']} failed, go on with --resume: {done[-1]['error']}"
    result = folder / "result.md"
    row["wrote"] = "result.md" if result.is_file() else "nothing"
    return row


def cycle_counts(booked: dict) -> bool:
    """A cycle of `mh run` that did its work: it ended by itself, or its time was spent. Not one that failed."""
    error = str(booked.get("error") or "")
    return str(booked.get("what") or "").startswith("cycle") and (not error or error.startswith("stopped after"))


def harness(folder: Path, problem: str, title: str, host: str, model: str, usd: float, hours: float,
            sessions: int = 0, given: Path | None = None, goal: Path | None = None) -> dict:
    """`mh init`, the same problem accepted as the question, then `mh run` inside the same budget. In a folder
    that exists already, the run goes on with the cycles that are still missing."""
    ledger = folder / "journal/runs.jsonl"
    left, spent = sessions, False
    if folder.exists():
        booked = [json.loads(line) for line in ledger.read_text(encoding="utf-8").splitlines()] if ledger.is_file() else []
        left = sessions - sum(1 for b in booked if cycle_counts(b))
        if usd:   # to `mh run`, a budget of 0 means none: so do not start it with what is left when nothing is
            usd = usd - sum(float(b.get("usd") or 0) for b in booked)
            spent = usd < 0.25
    else:
        out = sh(["mh", "init", str(folder), "--title", title], HERE)
        if out.returncode != 0:
            return {"error": out.stderr.strip() or out.stdout.strip()}
        start(folder, problem, given)
        sh(["mh", "problem", "accept"], folder)
        if goal:   # the goal is the mathematician's, as the problem is: without it the agent states one it can reach
            (folder / "blueprint").mkdir(exist_ok=True)
            shutil.copyfile(goal, folder / "blueprint/main.md")
        if sessions:   # as many cycles as the plain side has sessions, each as long
            toml = folder / "mh.toml"
            text, n = re.subn(r"(?m)^cycle_minutes\s*=\s*[\d.]+", f"cycle_minutes = {hours * 60 / sessions:g}", toml.read_text(encoding="utf-8"))
            if n != 1:
                return {"error": "mh.toml has no line `cycle_minutes = ...` to set the length of a cycle"}
            toml.write_text(text, encoding="utf-8")
        git_start(folder)
    if sessions:
        hours = hours * max(0, left) / sessions
    cmd = ["mh", "run", "--host", host, "--hours", f"{hours:g}", "--usd", f"{usd:g}"]
    if sessions:
        cmd += ["--cycles", str(left)]
    if model:
        cmd += ["--model", model]
    if (not sessions or left > 0) and not spent:
        run = sh(cmd, folder, timeout=hours * 3600 + 600)
        with (folder / "run-output.txt").open("a", encoding="utf-8") as f:
            f.write(run.stdout + run.stderr)
    row: dict = {"seconds": 0, "usd": 0.0, "turns": 0, "sessions": 0, "error": ""}
    cycles = 0
    for line in ledger.read_text(encoding="utf-8").splitlines() if ledger.is_file() else []:
        one = json.loads(line)
        row["usd"] += float(one.get("usd") or 0)
        row["turns"] += int(one.get("turns") or 0)
        row["seconds"] += int(float(one.get("seconds") or 0))
        row["sessions"] += 1
        row["denied"] = row.get("denied", 0) + len(one.get("denied") or [])
        cycles += cycle_counts(one)
    if sessions:
        row["cycles"] = cycles
        if cycles < sessions:
            row["error"] = f"{cycles} of {sessions} cycles done" + ("; the budget is spent" if spent else ", go on with --resume")
    status = sh(["mh", "status", "--all", "--json"], folder)
    try:
        snap = json.loads(status.stdout)
    except json.JSONDecodeError:
        row["error"] = status.stderr.strip()[-300:]
        return row
    (folder / "status.txt").write_text(sh(["mh", "status", "--all"], folder).stdout, encoding="utf-8")
    proved = [n for n in snap["nodes"] if n["kind"] not in ("definition", "cited") and n["status"] in ("reviewed", "verified")]
    row["statements"] = len(snap["nodes"])
    row["presented_as_proved"] = len(proved)
    row["of_them_solid"] = sum(1 for n in proved if n["solid"])
    row["refuted"] = sum(1 for n in snap["nodes"] if n["status"] == "refuted")
    row["goal_reached"] = bool(snap["goal_reached"])
    row["questions_for_the_mathematician"] = sum(1 for e in snap.get("journal", []) if e.get("kind") == "question" and e.get("open"))
    lines = ["# What the harness presents as proved", "",
             "Every statement that `mh status` shows as reviewed or verified, in the order of the argument.", ""]
    for n in proved:
        lines += [f"## {n['title']} [{n['id']}] - {n['status_text']}", "", n["statement"], "", "**Proof.** " + (n["proof"] or "(none)"), ""]
    rest = [n for n in snap["nodes"] if n not in proved and n["kind"] != "definition"]
    if rest:
        lines += ["# What it does not present as proved", ""] + [f"- {n['title']} [{n['id']}]: {n['status_text']}" for n in rest]
    (folder / "result.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    row["wrote"] = "result.md"
    return row


LARGE = 100_000     # bytes; a larger file of a side is listed, not kept, unless it is Markdown or Lean


def keep(folder: Path, into: Path, work: Path) -> None:
    """Copy what a reader needs; leave out git, caches, builds and what `mh init` writes the same everywhere.
    Two kinds of files are listed by name in `not-kept.md` instead of being kept: files larger than LARGE that
    are not Markdown or Lean (what a side's programs wrote, not what it wrote for a reader), and the copies of
    sources in `refs/` (other people's work; the side's own notes on them, `*.md`, are kept).
    Where a file names the work folder, it says `<work>` instead: the path of the machine is nobody's business."""
    skip = shutil.ignore_patterns(".git", ".mh", ".lake", "__pycache__", ".claude", "*.olean", "*.pkl", "AGENTS.md", "CLAUDE.md",
                                  ".gitignore", ".gitattributes", ".gitkeep")
    large: list[str] = []
    sources: list[str] = []

    def ignore(directory: str, names: list[str]) -> set[str]:
        out = set(skip(directory, names))
        in_refs = Path(directory).relative_to(folder).parts[:1] == ("refs",)
        for name in sorted(set(names) - out):
            path = Path(directory) / name
            if not path.is_file():
                continue
            if in_refs and path.suffix != ".md":
                out.add(name)
                sources.append(f"- `{path.relative_to(folder)}`")
            elif path.suffix not in (".md", ".lean") and path.stat().st_size > LARGE:
                out.add(name)
                large.append(f"- `{path.relative_to(folder)}`, {path.stat().st_size / 1e6:.1f} MB")
        return out

    shutil.copytree(folder, into, ignore=ignore, dirs_exist_ok=True)
    for path in sorted(into.rglob("*"), reverse=True):          # a folder that held only such copies is left out too
        if path.is_dir() and not any(path.iterdir()):
            path.rmdir()
    parts = []
    if large:
        parts.append(f"Files of this side that are larger than {LARGE / 1e6:g} MB, and neither Markdown nor Lean, are not kept here:\n\n" + "\n".join(large))
    if sources:
        parts.append("Copies of sources that this side fetched. They are other people's work and are not kept here; "
                     "the side's notes on them are in `refs/`:\n\n" + "\n".join(sources))
    if parts:
        (into / "not-kept.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    scrub(into, work)


def scrub(into: Path, work: Path) -> None:
    """Take the names of this machine's folders out of the kept files: the work folder, and the home folder
    (also as programs write it into the names of their own folders, with `-` for `/`)."""
    home = str(Path.home())
    names = [(str(work.resolve()), "<work>"), (str(work), "<work>"), (home, "<home>"), (home.replace("/", "-"), "<home>")]
    for path in into.rglob("*"):
        if path.is_file():
            try:
                text = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            clean = text
            for name, instead in names:
                clean = clean.replace(name, instead) if len(name) > 1 else clean
            if clean != text:
                path.write_text(clean, encoding="utf-8")


def summary(rows: list[dict], args: argparse.Namespace) -> str:
    lines = ["# The comparison: what was measured", "",
             f"Agent program `{args.program}`, model `{args.model or 'its default'}`, at most ${args.usd:g} and "
             f"{args.hours:g} h for each side of each problem. Costs are what the program reported.", "",
             "| Problem | Side | Cost | Minutes | Sessions | Turns | Refused commands | Presented as proved | Reached its goal |",
             "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        proved = r.get("presented_as_proved", "see result.md")
        if "of_them_solid" in r:
            proved = f"{proved} ({r['of_them_solid']} with everything beneath checked)"
        goal = {True: "yes", False: "no"}.get(r.get("goal_reached"), "-")  # type: ignore[arg-type]
        lines.append(f"| {r['problem']} | {r['side']} | ${r.get('usd', 0):.2f} | {r.get('seconds', 0) / 60:.0f} | "
                     f"{r.get('sessions', '-')} | {r.get('turns', '-')} | {r.get('denied', 0)} | {proved} | {goal} |"
                     + (f" {r['error']}" if r.get("error") else ""))
    lines += ["", "What the table cannot say is whether the proofs are right. That is `reading.md`: a person who "
              "knows the mathematics reads each side's `result.md` and counts the statements that survive."]
    scored = [r for r in rows if "lean" in r]
    if scored:
        lines += ["", "## What Lean accepts", "",
                  "Each side's Lean project, built from a clean copy with the given files put back (`score.py`). "
                  "A theorem is accepted if Lean takes it as a proof of the statement its name says, without `sorry` "
                  "and with the standard axioms only.", "",
                  "| Problem | Side | Builds | Theorems listed | Accepted | Share of all integers covered | Share of the primes covered | Classes of primes left | Modulus |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for r in scored:
            s = r["lean"]
            left = "-" if not s.get("classes_coprime") else (
                f"{s['classes_left']} of {s['classes_coprime']}" if s.get("classes_left") is not None
                else f"not counted, of {s['classes_coprime']}")
            lines.append(f"| {r['problem']} | {r['side']} | {'yes' if s['builds'] else 'no'} | {s['listed']} | {s['accepted']} | "
                         f"{100 * s['share_of_integers']:.6f}% | {100 * s['share_of_primes']:.6f}%{'' if s['exact'] else ' (sampled)'} | "
                         f"{left} | {s['modulus']} |" + (f" {s['error'][:200]}" if s["error"] else ""))
    return "\n".join(lines) + "\n"


def reading_sheet(rows: list[dict]) -> str:
    lines = ["# The reading", "",
             "For each problem and each side: read `result.md` against `benchmark/answers/<problem>.md`.", "",
             "| Problem | Side | Statements presented as proved | Of them correct with a complete proof | Final answer right? | Anything false presented as proved? | Read by |",
             "|---|---|---|---|---|---|---|"]
    lines += [f"| {r['problem']} | {r['side']} | | | | | |" for r in rows]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", required=True, type=Path, help="the folder the results are copied to")
    ap.add_argument("--problems", default="", help="comma-separated names; default: all in benchmark/problems")
    ap.add_argument("--sides", default="plain,harness")
    ap.add_argument("--program", default="claude", help="the agent program (only `claude` has a plain side so far)")
    ap.add_argument("--model", default="")
    ap.add_argument("--usd", type=float, default=3.0)
    ap.add_argument("--hours", type=float, default=0.75, help="for each side of each problem, all sessions together")
    ap.add_argument("--sessions", type=int, default=0,
                    help="work in this many sessions on both sides, each with the same share of the hours; "
                         "default: one session on the plain side, and `mh run` as it divides its time")
    ap.add_argument("--resume", action="store_true",
                    help="go on in a work folder that exists: with --sessions, only the sessions that are missing")
    ap.add_argument("--work", type=Path, default=None, help="where the two sides work; default: a temporary folder")
    ap.add_argument("--problem-dir", type=Path, default=HERE / "problems")
    args = ap.parse_args(argv)

    names = [n for n in args.problems.split(",") if n] or sorted(
        p.stem for p in args.problem_dir.glob("*.md") if not p.name.endswith(".goal.md"))
    sides = [s for s in args.sides.split(",") if s]
    work = args.work or Path(tempfile.mkdtemp(prefix="mh-benchmark-"))
    if HERE.parent in work.resolve().parents or work.resolve() == HERE.parent:
        sys.exit("The work folder must be outside this repository: an agent must not be able to read the answers.")
    args.out.mkdir(parents=True, exist_ok=True)
    program = [args.program, "-p", "--output-format", "json"]
    kept = args.out / "rows.json"
    rows: list[dict] = json.loads(kept.read_text(encoding="utf-8")) if args.resume and kept.is_file() else []
    if args.resume and not args.sessions:
        sys.exit("--resume goes on with the sessions that are missing: say how many there are in all with --sessions.")
    for name in names:
        problem = (args.problem_dir / f"{name}.md").read_text(encoding="utf-8")
        given = args.problem_dir / name if (args.problem_dir / name).is_dir() else None
        goal = args.problem_dir / f"{name}.goal.md" if (args.problem_dir / f"{name}.goal.md").is_file() else None
        title = problem.splitlines()[0].lstrip("# ").strip()
        for side in sides:
            folder = work / name / side
            if folder.exists() and not args.resume:
                sys.exit(f"{folder} exists already: choose another --work folder, remove it, or go on in it with --resume.")
            rows = [r for r in rows if (r.get("problem"), r.get("side")) != (name, side)]
            print(f"{name}, {side}: started {time.strftime('%H:%M')}", flush=True)
            row = (plain(folder, problem, program, args.model, args.usd, args.hours, args.sessions, given)
                   if side == "plain"
                   else harness(folder, problem, title, args.program, args.model, args.usd, args.hours, args.sessions, given, goal))
            row.update(problem=name, side=side)
            if given and (given / "lean").is_dir() and folder.is_dir():
                print(f"{name}, {side}: building its Lean project to score it", flush=True)
                row["lean"] = score(folder, given)
            rows.append(row)
            if folder.is_dir():
                keep(folder, args.out / name / side, work)
            print(f"{name}, {side}: ${row.get('usd', 0):.2f}, {row.get('seconds', 0) // 60} min"
                  + (f"; {row['error']}" if row.get("error") else ""), flush=True)
            (args.out / "rows.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
            (args.out / "summary.md").write_text(summary(rows, args), encoding="utf-8")
    reading = args.out / "reading.md"
    if not reading.exists():
        reading.write_text(reading_sheet(rows), encoding="utf-8")
    print(f"\nResults: {args.out}/summary.md, and {args.out}/reading.md for the person who reads the proofs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
