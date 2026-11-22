"""The reading by a referee, run end to end with a stand-in for the agent program."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "benchmark"))
import referee as reading  # noqa: E402

PASS = "The statement in my words ...\nREASON: every step holds\nVERDICT: pass"


def results(tmp_path) -> Path:
    """A run with one problem: the small example as the harness side, a write-up of two statements as the plain side."""
    run = tmp_path / "results"
    shutil.copytree(REPO / "examples/erdos-straus", run / "tiny/harness", symlinks=True,
                    ignore=shutil.ignore_patterns(".claude", ".lake", "AGENTS.md", "CLAUDE.md"))
    plain = run / "tiny/plain"
    plain.mkdir(parents=True)
    (plain / "PROBLEM.md").write_text("# A tiny problem\n")
    (plain / "result.md").write_text("## Statement 1\n1 + 1 = 2.\n\n## Statement 2\nEvery number is even.\n")
    (plain / "NOTES.md").write_text("notes between the sessions\n")
    return run


def read(tmp_path, fake_agent, run, *extra, said=PASS):
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    claude = bindir / "claude"
    claude.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{fake_agent}" "$@"\n')
    claude.chmod(0o755)
    env = dict(os.environ, PATH=f"{bindir}{os.pathsep}{Path(sys.executable).parent}{os.pathsep}{os.environ['PATH']}",
               FAKE_STDIN="1", FAKE_RESULT=said, FAKE_COST="0.5", FAKE_LOG=str(tmp_path / "calls.jsonl"),
               PYTHONPATH=str(REPO / "src"))
    return subprocess.run([sys.executable, str(REPO / "benchmark/referee.py"), str(run), *extra],
                          capture_output=True, text=True, env=env, cwd=tmp_path)


def calls(tmp_path) -> list[dict]:
    log = tmp_path / "calls.jsonl"
    return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []


def two_statements(run: Path) -> None:
    kept = run / "reading/tiny/plain/statements.json"
    kept.parent.mkdir(parents=True)
    kept.write_text(json.dumps([{"id": "Statement 1", "title": "one and one", "line": 1},
                                {"id": "Statement 2", "title": "all even", "line": 4}]))


def test_every_statement_the_harness_side_shows_as_checked_gets_a_referee(tmp_path, fake_agent):
    run = results(tmp_path)
    r = read(tmp_path, fake_agent, run, "--sides", "harness", "--model", "some-model")
    assert r.returncode == 0, r.stdout + r.stderr
    rows = json.loads((run / "reading/rows.json").read_text())
    status = json.loads(subprocess.run([sys.executable, "-m", "mathharness.cli", "-C", str(run / "tiny/harness"), "status", "--all",
                                        "--json"], capture_output=True, text=True, env=dict(os.environ, PYTHONPATH=str(REPO / "src"))).stdout)
    shown = [n["id"] for n in status["nodes"] if n["kind"] not in ("definition", "cited") and n["status"] in ("reviewed", "verified")]
    assert shown and [s["id"] for s in rows[0]["statements"]] == shown
    assert all(s["verdict"] == "pass" and s["usd"] == 0.5 for s in rows[0]["statements"])
    said = calls(tmp_path)
    assert len(said) == len(shown) and "this project presents as proved" in said[0]["prompt"]
    assert all(any(f"blueprint/{name}.md" in c["prompt"] for c in said) for name in shown)
    assert all(REPO not in Path(c["cwd"]).parents for c in said)                 # no referee can read the answers
    assert "--permission-mode" in said[0]["argv"] and "acceptEdits" not in said[0]["argv"] and "some-model" in said[0]["argv"]
    table = (run / "reading-by-referee.md").read_text()
    rests = sum(1 for n in status["nodes"] if n["id"] in shown and not n["solid"])      # the example has one such statement
    assert rests == 1 and f"| tiny | harness | {len(shown)} | 1 | {len(shown)} | 0 | 0 | 0 | ${0.5 * len(shown):.2f} |" in table


def test_a_referee_sees_no_earlier_review_and_no_notes_between_the_sessions(tmp_path):
    run = results(tmp_path)
    harness = reading.copy_for_referee(run / "tiny/harness", "harness", tmp_path / "copy/harness")
    assert (harness / "blueprint").is_dir() and not (harness / "checks").exists() and not (harness / "journal").exists()
    plain = reading.copy_for_referee(run / "tiny/plain", "plain", tmp_path / "copy/plain")
    assert (plain / "result.md").is_file() and not (plain / "NOTES.md").exists()
    assert (run / "tiny/harness/checks").is_dir() and (run / "tiny/plain/NOTES.md").is_file()      # the results stay as they are


def test_the_plain_sides_statements_are_listed_once_and_the_list_is_kept(tmp_path, fake_agent):
    run = results(tmp_path)
    listed = 'Here is the list:\n[{"id": "Statement 1", "title": "one and one", "line": 1}, {"id": "Statement 2", "title": "all even", "line": 4}]'
    r = read(tmp_path, fake_agent, run, "--sides", "plain", "--list", said=listed)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "2 statement(s) presented as proved" in r.stdout and "Statement 2: all even" in r.stdout
    assert [s["id"] for s in json.loads((run / "reading/tiny/plain/statements.json").read_text())] == ["Statement 1", "Statement 2"]
    assert not (run / "reading-by-referee.md").exists() and len(calls(tmp_path)) == 1
    read(tmp_path, fake_agent, run, "--sides", "plain", "--list", said="not a list")
    assert len(calls(tmp_path)) == 1                                              # the kept list is used, nobody is asked again


def test_a_list_that_cannot_be_read_stops_the_reading_with_a_message(tmp_path, fake_agent):
    run = results(tmp_path)
    r = read(tmp_path, fake_agent, run, "--sides", "plain", said="I could not find any statement.")
    assert r.returncode != 0 and "could not be listed" in r.stderr


def test_what_the_referee_does_not_pass_is_named_with_its_reason(tmp_path, fake_agent):
    run = results(tmp_path)
    two_statements(run)
    r = read(tmp_path, fake_agent, run, "--sides", "plain", said="3 is odd.\nREASON: 3 is not even\nVERDICT: **false**")
    assert r.returncode == 0, r.stdout + r.stderr
    table = (run / "reading-by-referee.md").read_text()
    assert "| tiny | plain | 2 | it does not say | 0 | 0 | 2 | 0 | $1.00 |" in table
    assert "- **Statement 2** (all even): false. 3 is not even" in table
    report = (run / "reading/tiny/plain/02-statement-2.md").read_text()
    assert report.endswith("3 is odd.\nREASON: 3 is not even\nVERDICT: **false**\n") and '"verdict": "false"' in report
    assert any('"Statement 2" (all even) in the file `result.md`, near line 4.' in c["prompt"] for c in calls(tmp_path))


def test_a_statement_that_has_a_report_is_not_read_again_and_one_without_a_verdict_is(tmp_path, fake_agent):
    run = results(tmp_path)
    two_statements(run)
    read(tmp_path, fake_agent, run, "--sides", "plain", said="I ran out of time.")
    assert len(calls(tmp_path)) == 2 and not list((run / "reading/tiny/plain").glob("0*.md"))
    assert "| tiny | plain | 2 | it does not say | 0 | 0 | 0 | 2 |" in (run / "reading-by-referee.md").read_text()
    read(tmp_path, fake_agent, run, "--sides", "plain")
    assert len(calls(tmp_path)) == 4 and len(list((run / "reading/tiny/plain").glob("0*.md"))) == 2
    read(tmp_path, fake_agent, run, "--sides", "plain")
    assert len(calls(tmp_path)) == 4
    assert "| tiny | plain | 2 | it does not say | 2 | 0 | 0 | 0 | $1.00 |" in (run / "reading-by-referee.md").read_text()


def test_a_trial_reads_only_the_first_statements(tmp_path, fake_agent):
    run = results(tmp_path)
    two_statements(run)
    read(tmp_path, fake_agent, run, "--sides", "plain", "--first", "1")
    assert len(calls(tmp_path)) == 1 and "| tiny | plain | 1 |" in (run / "reading-by-referee.md").read_text()
