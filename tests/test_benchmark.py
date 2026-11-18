"""The comparison script, run end to end with a stand-in for the agent program."""

import json
import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def run_benchmark(tmp_path, fake_agent, mode, *extra):
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    claude = bindir / "claude"
    claude.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{fake_agent}" "$@"\n')
    claude.chmod(0o755)
    problems = tmp_path / "problems"
    problems.mkdir(exist_ok=True)
    (problems / "tiny.md").write_text("# A tiny problem\n\n## The question\n\nIs 1 + 1 = 2?\n")
    env = dict(os.environ, PATH=f"{bindir}{os.pathsep}{Path(sys.executable).parent}{os.pathsep}{os.environ['PATH']}",
               FAKE_STDIN="1", FAKE_MODE=mode, FAKE_COST="0.25", FAKE_LOG=str(tmp_path / "calls.jsonl"),
               PYTHONPATH=str(REPO / "src"))
    return subprocess.run([sys.executable, str(REPO / "benchmark/run.py"), "--out", str(tmp_path / "out"),
                           "--problem-dir", str(problems), "--usd", "1", "--hours", "0.1", *extra],
                          capture_output=True, text=True, env=env, cwd=tmp_path)


def test_both_sides_get_the_same_problem_and_the_results_are_kept(tmp_path, fake_agent):
    r = run_benchmark(tmp_path, fake_agent, "nothing", "--work", str(tmp_path / "work"), "--model", "some-model")
    assert r.returncode == 0, r.stdout + r.stderr
    out = tmp_path / "out"
    rows = {row["side"]: row for row in json.loads((out / "rows.json").read_text())}
    assert rows["plain"]["usd"] == 0.25 and rows["plain"]["sessions"] == 1
    assert rows["harness"]["goal_reached"] is False and rows["harness"]["usd"] == 0.5  # two idle cycles, then it stops
    for side in ("plain", "harness"):
        assert "Is 1 + 1 = 2?" in (out / "tiny" / side / "PROBLEM.md").read_text()
    assert "What the harness presents as proved" in (out / "tiny/harness/result.md").read_text()
    summary = (out / "summary.md").read_text()
    assert "| tiny | plain | $0.25 |" in summary and "| tiny | harness | $0.50 |" in summary and "some-model" in summary
    assert "| tiny | plain | | | | | |" in (out / "reading.md").read_text()
    assert not (out / "tiny/harness/AGENTS.md").exists() and (out / "tiny/harness/mh.toml").exists()


def test_the_results_do_not_name_the_folder_the_work_was_done_in(tmp_path, fake_agent, monkeypatch):
    work = tmp_path / "work"
    monkeypatch.setenv("FAKE_RESULT", f"I wrote {work}/tiny/plain/result.md")
    r = run_benchmark(tmp_path, fake_agent, "nothing", "--work", str(work), "--sides", "plain")
    assert r.returncode == 0, r.stdout + r.stderr
    kept = (tmp_path / "out/tiny/plain/last-message.md").read_text()
    assert kept == "I wrote <work>/tiny/plain/result.md"


def test_the_harness_side_reports_a_goal_that_was_reached(tmp_path, fake_agent):
    r = run_benchmark(tmp_path, fake_agent, "solve", "--work", str(tmp_path / "work"), "--sides", "harness")
    assert r.returncode == 0, r.stdout + r.stderr
    row = json.loads((tmp_path / "out/rows.json").read_text())[0]
    assert row["goal_reached"] is True and row["sessions"] == 1 and row["usd"] == 0.25
    assert "| tiny | harness | $0.25 |" in (tmp_path / "out/summary.md").read_text()


def test_the_plain_side_has_the_four_lines_and_the_same_allowed_commands_as_a_run(tmp_path, fake_agent):
    run_benchmark(tmp_path, fake_agent, "nothing", "--work", str(tmp_path / "work"), "--sides", "plain")
    call = json.loads((tmp_path / "calls.jsonl").read_text().splitlines()[0])
    assert "Write what you can prove, with complete proofs, to result.md" in call["prompt"]
    assert len(call["prompt"].strip().splitlines()) == 4
    from mathharness.hosts import BUILTIN

    assert all(flag in call["argv"] for flag in BUILTIN["claude"]["work"])
    assert call["cwd"].endswith("work/tiny/plain")


def test_a_work_folder_inside_the_repository_is_refused(tmp_path, fake_agent):
    r = run_benchmark(tmp_path, fake_agent, "nothing", "--work", str(REPO / "benchmark" / "work"))
    assert r.returncode != 0 and "outside this repository" in r.stderr
    assert not (REPO / "benchmark" / "work").exists()
