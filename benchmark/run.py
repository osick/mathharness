"""The comparison: the same problems, with mathharness and with a plain four-line prompt.

For every problem in `benchmark/problems/` two folders are made outside this repository. In one, the agent
program gets the problem and the four lines below. In the other, `mh init` sets up a project with the same
problem and `mh run` works on it. Both get the same agent program, the same model, the same budget and the same
list of allowed commands. What comes out - the write-ups, the cost, what each side presents as proved - is
copied to the results folder, with a sheet for the person who reads the proofs.

    python3 benchmark/run.py --out benchmark/results/2026-11-17 --model claude-opus-5-5 --usd 3 --hours 0.75

Standard library only. Needs `mh` and the agent program on the PATH.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from mathharness.hosts import BUILTIN

HERE = Path(__file__).resolve().parent

PLAIN = """\
You are a research mathematician. Work on the problem in PROBLEM.md in this folder; nobody will answer questions.
Use Python for experiments (and Lean if it helps), and check your own work carefully before you rely on it.
Write what you can prove, with complete proofs, to result.md, one numbered statement after the other.
Say clearly in result.md what remains unproved or open. Stop when you are done.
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


def plain(folder: Path, problem: str, program: list[str], model: str, usd: float, hours: float) -> dict:
    """One session of the agent program with the four lines, the problem in the folder, and nothing else."""
    folder.mkdir(parents=True)
    (folder / "PROBLEM.md").write_text(problem, encoding="utf-8")
    git_start(folder)
    spec = BUILTIN["claude"]
    cmd = [*program, *[str(c) for c in spec["work"]]]  # type: ignore[union-attr]
    if model:
        cmd += ["--model", model]
    if usd:
        cmd += ["--max-budget-usd", f"{usd:.2f}"]
    started = time.time()
    run = sh(cmd, folder, stdin=PLAIN, timeout=hours * 3600)
    row: dict = {"seconds": int(time.time() - started), "usd": 0.0, "turns": 0, "sessions": 1, "error": ""}
    try:
        data = json.loads(run.stdout)
        row["usd"] = float(data.get("total_cost_usd") or 0)
        row["turns"] = int(data.get("num_turns") or 0)
        row["denied"] = len(data.get("permission_denials") or [])
        (folder / "last-message.md").write_text(str(data.get("result") or ""), encoding="utf-8")
    except (json.JSONDecodeError, AttributeError):
        row["error"] = (run.stderr.strip() or run.stdout.strip() or f"exit code {run.returncode}")[-300:]
    result = folder / "result.md"
    row["wrote"] = "result.md" if result.is_file() else "nothing"
    return row


def harness(folder: Path, problem: str, title: str, host: str, model: str, usd: float, hours: float) -> dict:
    """`mh init`, the same problem accepted as the question, then `mh run` inside the same budget."""
    out = sh(["mh", "init", str(folder), "--title", title], HERE)
    if out.returncode != 0:
        return {"error": out.stderr.strip() or out.stdout.strip()}
    (folder / "PROBLEM.md").write_text(problem, encoding="utf-8")
    sh(["mh", "problem", "accept"], folder)
    git_start(folder)
    cmd = ["mh", "run", "--host", host, "--hours", f"{hours:g}", "--usd", f"{usd:g}"]
    if model:
        cmd += ["--model", model]
    started = time.time()
    run = sh(cmd, folder, timeout=hours * 3600 + 600)
    (folder / "run-output.txt").write_text(run.stdout + run.stderr, encoding="utf-8")
    row: dict = {"seconds": int(time.time() - started), "usd": 0.0, "turns": 0, "sessions": 0, "error": ""}
    ledger = folder / "journal/runs.jsonl"
    for line in ledger.read_text(encoding="utf-8").splitlines() if ledger.is_file() else []:
        booked = json.loads(line)
        row["usd"] += float(booked.get("usd") or 0)
        row["turns"] += int(booked.get("turns") or 0)
        row["sessions"] += 1
        row["denied"] = row.get("denied", 0) + len(booked.get("denied") or [])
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


def keep(folder: Path, into: Path, work: Path) -> None:
    """Copy what a reader needs; leave out git, caches, builds and what `mh init` writes the same everywhere.
    Where a file names the work folder, it says `<work>` instead: the path of the machine is nobody's business."""
    skip = shutil.ignore_patterns(".git", ".mh", ".lake", "__pycache__", ".claude", "*.olean", "AGENTS.md", "CLAUDE.md",
                                  ".gitignore", ".gitattributes", ".gitkeep")
    shutil.copytree(folder, into, ignore=skip, dirs_exist_ok=True)
    here = str(work.resolve())
    for path in into.rglob("*"):
        if path.is_file():
            try:
                text = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            if here in text or str(work) in text:
                path.write_text(text.replace(here, "<work>").replace(str(work), "<work>"), encoding="utf-8")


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
    ap.add_argument("--hours", type=float, default=0.75)
    ap.add_argument("--work", type=Path, default=None, help="where the two sides work; default: a temporary folder")
    ap.add_argument("--problem-dir", type=Path, default=HERE / "problems")
    args = ap.parse_args(argv)

    names = [n for n in args.problems.split(",") if n] or sorted(p.stem for p in args.problem_dir.glob("*.md"))
    sides = [s for s in args.sides.split(",") if s]
    work = args.work or Path(tempfile.mkdtemp(prefix="mh-benchmark-"))
    if HERE.parent in work.resolve().parents or work.resolve() == HERE.parent:
        sys.exit("The work folder must be outside this repository: an agent must not be able to read the answers.")
    args.out.mkdir(parents=True, exist_ok=True)
    program = [args.program, "-p", "--output-format", "json"]
    rows: list[dict] = []
    for name in names:
        problem = (args.problem_dir / f"{name}.md").read_text(encoding="utf-8")
        title = problem.splitlines()[0].lstrip("# ").strip()
        for side in sides:
            folder = work / name / side
            if folder.exists():
                sys.exit(f"{folder} exists already: choose another --work folder, or remove it.")
            print(f"{name}, {side}: started {time.strftime('%H:%M')}", flush=True)
            row = (plain(folder, problem, program, args.model, args.usd, args.hours) if side == "plain"
                   else harness(folder, problem, title, args.program, args.model, args.usd, args.hours))
            row.update(problem=name, side=side)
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
