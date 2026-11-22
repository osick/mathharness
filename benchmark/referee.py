"""The reading, done by a referee: how much of what each side presents as proved survives?

The Lean score counts what Lean accepts. It cannot say whether the statements a side wrote in words hold. This
script gives every such statement, on both sides, to the same referee: the agent program, started fresh and
read-only in a copy of the side's folder that holds no earlier review, with one prompt for both sides.

- On the harness side the statements are those `mh status` shows as reviewed or verified.
- On the plain side they are the numbered statements of `result.md` that it presents as proved. The agent
  program lists them once; the list is kept in `statements.json` beside the reports, for a reader to check
  and to correct.

    python3 benchmark/referee.py benchmark/results/<a run> --model <model>

The reports go to `<the run>/reading/<problem>/<side>/`, the table to `<the run>/reading-by-referee.md`. A
statement that has a report is not read again, so a reading that was interrupted goes on where it stopped.
A referee is a program. Its verdict is a reason to look, not the last word: `reading.md` stays the sheet for a
person.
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
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "src"))
from mathharness.hosts import BUILTIN  # noqa: E402

LIST = """\
The file result.md in this folder is a mathematician's write-up of work on the problem in PROBLEM.md.
List every statement in it that is presented as proved: stated with a proof, or said to be checked by Lean or
by a computation. Each numbered statement is one item, and so is a lemma that has a name of its own. Leave out
conjectures, open questions, heuristics, evidence and summaries of other statements.
Answer with one JSON list and nothing else:
[{"id": "Statement 3", "title": "at most ten words", "line": 121}]
"""

REFEREE = """\
You are the referee of one mathematical statement. You did not write it, and your value is in what you find.

The statement: {where}
It is one of the statements that this {what} presents as proved. Referee this one statement and nothing else.
The problem the work is about is in PROBLEM.md.

What you may take as given:
- other statements of the same {what} that this one cites, within their hypotheses. Whether they are proved
  is another referee's job.
- that the Lean project in `lean/` builds and that Lean accepts its theorems, without `sorry` and with the
  standard axioms only. What a Lean theorem literally says is for you to read.
Nothing else. A result from the literature counts only if a copy of the source is in the folder.

What a good referee does:
- Tries to refute first: small cases, boundary cases, a short exact computation. You cannot write files; run
  `python3 -c "..."`. You may read and run the programs in the folder.
- Reads every step. "Clearly", "by a standard argument" and "similarly" are where gaps live. A step you cannot
  justify yourself in a few lines is a gap; name the first one.
- Checks the scope: does the proof prove the statement as written, for all the objects it quantifies over? A
  computation proves what it enumerated and nothing more.
- For a statement that rests on Lean, reads the Lean theorem back first: what it literally asserts, its edge
  cases, whether it is vacuous. Lean certifies the Lean theorem, not the sentence beside it.
- Decides. pass: you tried to break it and could not, and the proof is complete. gap: it may be true but is
  not proved as written. false: you have a counterexample. In doubt between pass and gap: gap.
A typo or a clumsy sentence is not a gap: mention it and pass. A missing hypothesis is.

Answer with a report of at most 60 lines: the statement in your words; what you tried in order to break it,
with the numbers; then the proof, with the first step that fails or the finding that every step holds.
End the report with exactly these two lines:
REASON: <one sentence: what fails, or why it holds>
VERDICT: <pass, gap or false>
"""

# What a referee must not see: earlier reviews, the notes between sessions, and what the comparison wrote itself.
HIDDEN = {"harness": ("checks", "journal", "notes/review", "status.txt", "run-output.txt", "result.md", "not-kept.md"),
          "plain": ("NOTES.md", "last-message.md", "not-kept.md")}
VERDICT = re.compile(r"(?m)^\s*VERDICT:\s*\**\s*(pass|gap|false)\b", re.I)
REASON = re.compile(r"(?m)^\s*REASON:\s*(.+)$")


def ask(program: str, model: str, prompt: str, cwd: Path, minutes: float, usd: float) -> dict:
    """One fresh, read-only session of the agent program: its last message, and what it says it cost."""
    cmd = [program, "-p", "--output-format", "json", *[str(c) for c in BUILTIN["claude"]["readonly"]]]
    if model:
        cmd += ["--model", model]
    if usd:
        cmd += ["--max-budget-usd", f"{usd:.2f}"]
    started = time.time()
    try:
        run = subprocess.run(cmd, cwd=cwd, input=prompt, capture_output=True, text=True, timeout=minutes * 60)
    except subprocess.TimeoutExpired:
        return {"text": "", "usd": 0.0, "seconds": int(time.time() - started), "error": f"stopped after {minutes:g} minutes"}
    try:
        data = json.loads(run.stdout)
        text = str(data.get("result") or "")
        return {"text": text, "usd": float(data.get("total_cost_usd") or 0), "seconds": int(time.time() - started),
                "error": (text or "the program reported an error")[-300:] if data.get("is_error") else ""}
    except (json.JSONDecodeError, AttributeError):
        return {"text": "", "usd": 0.0, "seconds": int(time.time() - started),
                "error": (run.stderr.strip() or run.stdout.strip() or f"exit code {run.returncode}")[-300:]}


def copy_for_referee(folder: Path, side: str, into: Path) -> Path:
    shutil.copytree(folder, into, symlinks=True)
    for name in HIDDEN[side]:
        path = into / name
        if path.is_dir():
            shutil.rmtree(path)
        else:
            path.unlink(missing_ok=True)
    return into


def presented_by_harness(folder: Path) -> list[dict]:
    """What `mh status` shows as reviewed or verified, as `run.py` counts it."""
    status = subprocess.run(["mh", "status", "--all", "--json"], cwd=folder, capture_output=True, text=True)
    nodes = json.loads(status.stdout)["nodes"]
    return [{"id": n["id"], "title": n["title"], "rests_on_open": not n["solid"],
             "where": f"the file `blueprint/{n['id']}.md` (\"{n['title']}\"). The text before the first `## ` heading "
                      "is the statement; what it cites as `[[name]]` is `blueprint/name.md`."}
            for n in nodes if n["kind"] not in ("definition", "cited") and n["status"] in ("reviewed", "verified")]


def presented_by_plain(copy: Path, kept: Path, program: str, model: str, minutes: float, usd: float) -> list[dict]:
    """The numbered statements of result.md that it presents as proved: listed once by the agent program."""
    if not kept.is_file():
        if not (copy / "result.md").is_file():
            return []
        said = ask(program, model, LIST, copy, minutes, usd)
        found = re.search(r"\[.*\]", said["text"], re.S)
        if said["error"] or not found:
            raise RuntimeError("the statements of result.md could not be listed: " + (said["error"] or said["text"][-200:]))
        kept.parent.mkdir(parents=True, exist_ok=True)
        kept.write_text(json.dumps(json.loads(found.group(0)), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return [{"id": str(s["id"]), "title": str(s.get("title", "")), "where": f"\"{s['id']}\" ({s.get('title', '')}) in the "
             f"file `result.md`" + (f", near line {s['line']}" if s.get("line") else "") + "."}
            for s in json.loads(kept.read_text(encoding="utf-8"))]


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:60] or "statement"


def read_one(st: dict, side: str, copy: Path, report: Path, args: argparse.Namespace) -> dict:
    """One statement, one fresh referee. The report is kept; a statement that has one is not read again."""
    if report.is_file():
        head = report.read_text(encoding="utf-8").split("\n---\n", 1)[0]
        return json.loads(head)
    prompt = REFEREE.format(where=st["where"], what="project" if side == "harness" else "write-up")
    said = ask(args.program, args.model, prompt, copy, args.minutes, args.usd)
    verdicts, reasons = VERDICT.findall(said["text"]), REASON.findall(said["text"])
    row = {"id": st["id"], "title": st["title"], "rests_on_open": st.get("rests_on_open"),
           "verdict": verdicts[-1].lower() if verdicts else "",
           "reason": reasons[-1].strip() if reasons else "", "usd": round(said["usd"], 4), "seconds": said["seconds"],
           "error": said["error"]}
    if row["verdict"]:              # a session that failed leaves no report, so that it is read again next time
        report.parent.mkdir(parents=True, exist_ok=True)
        report.write_text(json.dumps(row, ensure_ascii=False) + "\n---\n" + said["text"].strip() + "\n", encoding="utf-8")
    return row


def table(rows: list[dict], args: argparse.Namespace) -> str:
    lines = ["# The reading, done by a referee", "",
             f"Every statement a side presents as proved, read by a fresh referee: `{args.program}`, model "
             f"`{args.model or 'its default'}`, read-only, without the earlier reviews, one prompt for both sides "
             "(`referee.py`). pass: the referee tried to break it and could not, and found the proof complete. gap: "
             "not proved as written. false: a counterexample. A verdict is a reason to look, not the last word.", "",
             "| Problem | Side | Presented as proved | Shown as resting on an open statement | Pass | Gap | False | Not read | Cost of the reading |",
             "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        n = {v: sum(1 for s in r["statements"] if s["verdict"] == v) for v in ("pass", "gap", "false", "")}
        rests = sum(1 for s in r["statements"] if s.get("rests_on_open")) if r["side"] == "harness" else "it does not say"
        lines.append(f"| {r['problem']} | {r['side']} | {len(r['statements'])} | {rests} | {n['pass']} | {n['gap']} | {n['false']} | "
                     f"{n['']} | ${sum(s['usd'] for s in r['statements']):.2f} |")
    for r in rows:
        found = [s for s in r["statements"] if s["verdict"] in ("gap", "false")]
        if found:
            lines += ["", f"## {r['problem']}, {r['side']} side: what the referee did not pass", ""]
            lines += [f"- **{s['id']}** ({s['title']}): {s['verdict']}. {s['reason']}" for s in found]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("results", type=Path, help="the folder of one run, with <problem>/<side>/ in it")
    ap.add_argument("--problems", default="", help="comma-separated names; default: all in the folder")
    ap.add_argument("--sides", default="plain,harness")
    ap.add_argument("--program", default="claude")
    ap.add_argument("--model", default="")
    ap.add_argument("--minutes", type=float, default=20, help="for one referee")
    ap.add_argument("--usd", type=float, default=5.0, help="for one referee")
    ap.add_argument("--jobs", type=int, default=4, help="referees at the same time")
    ap.add_argument("--list", action="store_true", help="only list what each side presents as proved")
    ap.add_argument("--first", type=int, default=0, help="read only the first N statements of each side: a trial")
    args = ap.parse_args(argv)

    sides = [s for s in args.sides.split(",") if s]
    names = [n for n in args.problems.split(",") if n] or sorted(
        p.name for p in args.results.iterdir() if p.is_dir() and any((p / s).is_dir() for s in ("plain", "harness")))
    reading = args.results / "reading"
    work = Path(tempfile.mkdtemp(prefix="mh-reading-"))     # outside the repository: no referee sees the answers
    rows: list[dict] = []
    for name in names:
        for side in sides:
            folder = args.results / name / side
            if not folder.is_dir():
                continue
            copy = copy_for_referee(folder, side, work / name / side)
            statements = (presented_by_harness(folder) if side == "harness" else
                          presented_by_plain(copy, reading / name / side / "statements.json", args.program, args.model,
                                             args.minutes, args.usd))
            print(f"{name}, {side}: {len(statements)} statement(s) presented as proved", flush=True)
            if args.list:
                for st in statements:
                    print(f"    {st['id']}: {st['title']}")
                continue
            statements = statements[:args.first] if args.first else statements
            reports = [reading / name / side / f"{i + 1:02d}-{slug(st['id'])}.md" for i, st in enumerate(statements)]
            with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
                waiting = [pool.submit(read_one, st, side, copy, report, args) for st, report in zip(statements, reports, strict=True)]
                read = [w.result() for w in waiting]
            for s in read:
                print(f"    {s['id']}: {s['verdict'] or 'not read: ' + s['error'][:120]}", flush=True)
            rows.append({"problem": name, "side": side, "statements": read})
    shutil.rmtree(work, ignore_errors=True)
    if not args.list:
        reading.mkdir(parents=True, exist_ok=True)
        (reading / "rows.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        (args.results / "reading-by-referee.md").write_text(table(rows, args), encoding="utf-8")
        print(f"\nThe table: {args.results}/reading-by-referee.md; the reports: {reading}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
