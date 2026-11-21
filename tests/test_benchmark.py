"""The comparison script, run end to end with a stand-in for the agent program."""

import json
import os
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def run_benchmark(tmp_path, fake_agent, mode, *extra, cost="0.25", raw=""):
    bindir = tmp_path / "bin"
    bindir.mkdir(exist_ok=True)
    claude = bindir / "claude"
    claude.write_text(f'#!/bin/sh\nexec "{sys.executable}" "{fake_agent}" "$@"\n')
    claude.chmod(0o755)
    problems = tmp_path / "problems"
    problems.mkdir(exist_ok=True)
    (problems / "tiny.md").write_text("# A tiny problem\n\n## The question\n\nIs 1 + 1 = 2?\n")
    env = dict(os.environ, PATH=f"{bindir}{os.pathsep}{Path(sys.executable).parent}{os.pathsep}{os.environ['PATH']}",
               FAKE_STDIN="1", FAKE_MODE=mode, FAKE_COST=cost, FAKE_LOG=str(tmp_path / "calls.jsonl"),
               PYTHONPATH=str(REPO / "src"))
    if raw:
        env["FAKE_RAW"] = raw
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


def test_the_results_do_not_name_the_home_folder_either(tmp_path, fake_agent, monkeypatch):
    home = str(Path.home())
    monkeypatch.setenv("FAKE_RESULT", f"I looked at {home}/notes and at /tmp/x/{home.replace('/', '-')}-project/y")
    r = run_benchmark(tmp_path, fake_agent, "nothing", "--work", str(tmp_path / "work"), "--sides", "plain")
    assert r.returncode == 0, r.stdout + r.stderr
    kept = (tmp_path / "out/tiny/plain/last-message.md").read_text()
    assert kept == "I looked at <home>/notes and at /tmp/x/<home>-project/y"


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


def test_several_sessions_each_start_fresh_in_the_same_folder_and_share_the_budget(tmp_path, fake_agent):
    r = run_benchmark(tmp_path, fake_agent, "nothing", "--work", str(tmp_path / "work"), "--sides", "plain", "--sessions", "3")
    assert r.returncode == 0, r.stdout + r.stderr
    row = json.loads((tmp_path / "out/rows.json").read_text())[0]
    assert row["sessions"] == 3 and row["usd"] == 0.75
    calls = [json.loads(line) for line in (tmp_path / "calls.jsonl").read_text().splitlines()]
    assert [c["cwd"].endswith("work/tiny/plain") for c in calls] == [True, True, True]
    assert "This is session 2 of 3" in calls[1]["prompt"] and "Write what you can prove" in calls[1]["prompt"]
    assert "ended after 2 minutes" in calls[1]["prompt"]   # 0.1 h in three sessions
    budgets = [c["argv"][c["argv"].index("--max-budget-usd") + 1] for c in calls]
    assert budgets == ["1.00", "0.75", "0.50"]


def test_no_further_session_is_started_once_the_budget_is_spent(tmp_path, fake_agent):
    r = run_benchmark(tmp_path, fake_agent, "nothing", "--work", str(tmp_path / "work"), "--sides", "plain", "--sessions", "3",
                      cost="1.0")
    assert r.returncode == 0, r.stdout + r.stderr
    assert json.loads((tmp_path / "out/rows.json").read_text())[0]["sessions"] == 1


def test_the_harness_side_gets_as_many_cycles_as_the_plain_side_has_sessions(tmp_path, fake_agent):
    r = run_benchmark(tmp_path, fake_agent, "edit", "--work", str(tmp_path / "work"), "--sides", "harness", "--sessions", "2")
    assert r.returncode == 0, r.stdout + r.stderr
    assert json.loads((tmp_path / "out/rows.json").read_text())[0]["sessions"] == 2
    assert "cycle_minutes = 3" in (tmp_path / "out/tiny/harness/mh.toml").read_text()   # 0.1 h in two cycles


def test_files_that_come_with_a_problem_are_given_to_both_sides(tmp_path, fake_agent):
    (tmp_path / "problems/tiny/notes").mkdir(parents=True)
    (tmp_path / "problems/tiny/notes/given.txt").write_text("given with the problem\n")
    r = run_benchmark(tmp_path, fake_agent, "nothing", "--work", str(tmp_path / "work"))
    assert r.returncode == 0, r.stdout + r.stderr
    for side in ("plain", "harness"):
        assert (tmp_path / "out/tiny" / side / "notes/given.txt").read_text() == "given with the problem\n"
    assert "What Lean accepts" not in (tmp_path / "out/summary.md").read_text()   # no Lean project came with it


def test_a_session_that_failed_is_not_counted_and_the_work_goes_on_with_resume(tmp_path, fake_agent):
    args = ("--work", str(tmp_path / "work"), "--sides", "plain", "--sessions", "2")
    r = run_benchmark(tmp_path, fake_agent, "nothing", *args, raw="the usage limit is reached")
    assert r.returncode == 0, r.stdout + r.stderr
    row = json.loads((tmp_path / "out/rows.json").read_text())[0]
    assert row["sessions"] == 0 and "go on with --resume" in row["error"] and "usage limit" in row["error"]
    assert len((tmp_path / "calls.jsonl").read_text().splitlines()) == 1    # no second session after the failure
    again = run_benchmark(tmp_path, fake_agent, "nothing", *args)
    assert again.returncode != 0 and "--resume" in again.stderr
    r = run_benchmark(tmp_path, fake_agent, "nothing", *args, "--resume")
    assert r.returncode == 0, r.stdout + r.stderr
    rows = json.loads((tmp_path / "out/rows.json").read_text())
    assert len(rows) == 1 and rows[0]["sessions"] == 2 and rows[0]["usd"] == 0.5 and rows[0]["error"] == ""
    calls = [json.loads(line) for line in (tmp_path / "calls.jsonl").read_text().splitlines()]
    assert ["session 1 of 2" in c["prompt"] for c in calls] == [True, True, False] and "session 2 of 2" in calls[2]["prompt"]
    assert not (tmp_path / "work/tiny/plain/plain.sessions.jsonl").exists()   # the agent does not see the book


def test_a_folder_without_the_record_of_its_sessions_is_not_continued(tmp_path, fake_agent):
    args = ("--work", str(tmp_path / "work"), "--sides", "plain", "--sessions", "1")
    assert run_benchmark(tmp_path, fake_agent, "nothing", *args).returncode == 0
    (tmp_path / "work/tiny/plain.sessions.jsonl").unlink()
    r = run_benchmark(tmp_path, fake_agent, "nothing", *args, "--resume")
    assert r.returncode == 0, r.stdout + r.stderr
    assert "no record of its sessions" in json.loads((tmp_path / "out/rows.json").read_text())[0]["error"]
    assert len((tmp_path / "calls.jsonl").read_text().splitlines()) == 1    # no session was added


def test_the_harness_side_goes_on_with_the_cycles_that_are_missing(tmp_path, fake_agent):
    args = ("--work", str(tmp_path / "work"), "--sides", "harness", "--sessions", "3")
    r = run_benchmark(tmp_path, fake_agent, "stop", *args)        # the run is stopped after its first cycle
    assert r.returncode == 0, r.stdout + r.stderr
    row = json.loads((tmp_path / "out/rows.json").read_text())[0]
    assert row["cycles"] == 1 and "1 of 3 cycles done" in row["error"]
    r = run_benchmark(tmp_path, fake_agent, "edit", *args, "--resume")
    assert r.returncode == 0, r.stdout + r.stderr
    rows = json.loads((tmp_path / "out/rows.json").read_text())
    assert len(rows) == 1 and rows[0]["cycles"] == 3 and rows[0]["error"] == "" and rows[0]["usd"] == 0.75
    assert "blueprint" in os.listdir(tmp_path / "work/tiny/harness")


def test_resume_needs_the_number_of_sessions(tmp_path, fake_agent):
    r = run_benchmark(tmp_path, fake_agent, "nothing", "--work", str(tmp_path / "work"), "--resume")
    assert r.returncode != 0 and "--sessions" in r.stderr


def test_a_goal_that_comes_with_a_problem_is_the_goal_of_the_harness_side(tmp_path, fake_agent):
    (tmp_path / "problems").mkdir()
    goal = "---\nkind: theorem\ntitle: The goal\n---\n\nOne plus one is two.\n"
    (tmp_path / "problems/tiny.goal.md").write_text(goal)
    r = run_benchmark(tmp_path, fake_agent, "nothing", "--work", str(tmp_path / "work"))
    assert r.returncode == 0, r.stdout + r.stderr
    rows = json.loads((tmp_path / "out/rows.json").read_text())
    assert [(row["problem"], row["side"]) for row in rows] == [("tiny", "plain"), ("tiny", "harness")]   # the goal is no problem
    assert (tmp_path / "out/tiny/harness/blueprint/main.md").read_text() == goal
    assert not (tmp_path / "out/tiny/plain/blueprint").exists() and rows[1]["statements"] == 1


# ---- the score of Lean theorems over residue classes

sys.path.insert(0, str(REPO / "benchmark"))
import score as scoring  # noqa: E402


def test_the_share_of_integers_and_of_primes_that_classes_cover():
    assert scoring.shares([]) == {"modulus": 1, "share_of_integers": 0.0, "share_of_primes": 0.0, "exact": True,
                                  "classes_coprime": 1, "classes_left": 1}
    s = scoring.shares([(2, 0), (3, 0)])            # 0, 2, 3, 4 of the six classes modulo 6; neither of 1 and 5
    assert s["modulus"] == 6 and abs(s["share_of_integers"] - 4 / 6) < 1e-12 and s["share_of_primes"] == 0.0
    s = scoring.shares([(2, 0), (3, 0), (6, 5)])    # 5 modulo 6 is one of the two classes that hold primes
    assert abs(s["share_of_integers"] - 5 / 6) < 1e-12 and abs(s["share_of_primes"] - 0.5) < 1e-12
    assert (s["classes_left"], s["classes_coprime"]) == (1, 2)
    assert scoring.shares([(4, 1), (4, 3), (4, 3)])["share_of_primes"] == 1.0
    assert scoring.shares([(1, 0)])["share_of_integers"] == 1.0


def test_where_counting_takes_too_long_the_shares_are_sampled_and_come_out_the_same_each_time(monkeypatch):
    monkeypatch.setattr(scoring, "EXACT", 10)
    monkeypatch.setattr(scoring, "STEPS", 0)
    monkeypatch.setattr(scoring, "SAMPLE", 20000)
    s = scoring.shares([(4, 1), (3, 0)])            # modulo 12: integers 1/4 + 1/3 - 1/12 = 1/2; primes: 1, 5 of 1, 5, 7, 11
    assert s["exact"] is False and abs(s["share_of_integers"] - 0.5) < 0.02 and abs(s["share_of_primes"] - 0.5) < 0.02
    assert s == scoring.shares([(4, 1), (3, 0)])
    assert s["classes_coprime"] == 4 and s["classes_left"] is None      # a sample counts no classes


def test_a_large_modulus_is_counted_in_pieces_and_comes_out_as_in_one_piece(monkeypatch):
    classes = [(4, 1), (3, 0), (35, 6), (11, 7), (77, 76)]              # modulo 4620
    whole = scoring.shares(classes)
    assert whole["exact"] and whole["modulus"] == 4620 and whole["classes_coprime"] == 2 * 2 * 4 * 6 * 10
    by_hand = [n for n in range(4620) if n % 4 != 1 and n % 3 and n % 35 != 6 and n % 11 != 7 and n % 77 != 76]
    assert whole["share_of_integers"] == 1 - len(by_hand) / 4620
    assert whole["classes_left"] == sum(1 for n in by_hand if all(n % p for p in (2, 3, 5, 7, 11)))
    for piece in (1, 7, 100, 4619, 4620):
        monkeypatch.setattr(scoring, "PIECE", piece)
        assert scoring.shares(classes) == whole


def test_beyond_the_exact_limit_the_classes_are_counted_prime_by_prime_and_come_out_the_same(monkeypatch):
    import random
    rng = random.Random(1)
    for _ in range(40):
        moduli = [rng.choice([2, 3, 4, 5, 6, 7, 9, 10, 12, 14, 15, 21, 25, 35, 45, 49]) for _ in range(rng.randrange(1, 9))]
        classes = [(m, rng.randrange(m)) for m in moduli]
        whole = scoring.shares(classes)                     # every class looked at
        monkeypatch.setattr(scoring, "EXACT", 0)
        assert scoring.shares(classes) == whole             # counted prime by prime
        monkeypatch.undo()


def test_a_modulus_far_beyond_the_exact_limit_is_still_counted():
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]       # their product is 200560490130
    classes = [(p, r) for p in primes for r in range(p) if r != 1]      # all but: 1 modulo every one of them
    s = scoring.shares(classes + [(49, 1)])                 # and of the seven classes modulo 49 above 1 modulo 7, one more
    assert s["modulus"] == 200560490130 * 7 and s["exact"]
    assert s["classes_left"] == 6 and abs(s["share_of_integers"] - (1 - 6 / s["modulus"])) < 1e-15


FAKE_LAKE = r'''#!/usr/bin/env python3
"""A stand-in for `lake`: builds unless a file says BROKEN; answers a probe file as Lean would."""
import re, sys
from pathlib import Path
if sys.argv[1] == "build":
    if any("BROKEN" in p.read_text() for p in Path(".").rglob("*.lean")):
        print("error: FiveOverN/Results.lean:3:0: unexpected token"); sys.exit(1)
    sys.exit(0)
source = "\n".join(p.read_text() for p in Path(".").rglob("*.lean") if p.name != "Probe.lean")
code = 0
for i, line in enumerate(Path(sys.argv[3]).read_text().splitlines(), 1):
    name = line.rsplit(".", 1)[-1]
    body = re.search(r"theorem " + name + r"\b(.*)", source)
    if line.startswith("example") and (body is None or "WRONGFORM" in body.group(1)):
        print(f"Probe.lean:{i}:60: error: Type mismatch"); code = 1
    elif line.startswith("#print axioms") and body is not None:
        axioms = "sorryAx" if "sorry" in body.group(1) else "Lean.ofReduceBool" if "native" in body.group(1) else "propext, Quot.sound"
        print(f"'FiveOverN.{name}' depends on axioms: [{axioms}]")
sys.exit(code)
'''


def lean_side(tmp_path, monkeypatch, results: str, definition: str = "def Solvable := 5\n"):
    bindir = tmp_path / "lakebin"
    bindir.mkdir()
    (bindir / "lake").write_text(FAKE_LAKE)
    (bindir / "lake").chmod(0o755)
    monkeypatch.setenv("PATH", f"{bindir}{os.pathsep}{os.environ['PATH']}")
    for where, d in ((tmp_path / "given", "def Solvable := 5\n"), (tmp_path / "side", definition)):
        (where / "lean/FiveOverN").mkdir(parents=True)
        (where / "lean/FiveOverN.lean").write_text("import FiveOverN.Results\n")
        (where / "lean/FiveOverN/Solvable.lean").write_text(d)
        (where / "lean/FiveOverN/Results.lean").write_text("theorem mod_5_0 : given\n" if where.name == "given" else results)
    return scoring.score(tmp_path / "side", tmp_path / "given")


def test_only_theorems_lean_takes_for_what_their_name_says_are_counted(tmp_path, monkeypatch):
    s = lean_side(tmp_path, monkeypatch, "theorem mod_2_0 : by grind\ntheorem mod_3_0 : by sorry\n"
                                         "theorem mod_3_1 : WRONGFORM\ntheorem mod_3_2 : by native_decide\n"
                                         "theorem helper : by sorry\n  theorem mod_6_5 : fine\n")
    assert s["builds"] and s["error"] == "" and s["listed"] == 5 and s["accepted"] == 2
    why = {r["theorem"]: r["why"] for r in s["rejected"]}
    assert "sorry" in why["mod_3_0"] and "statement its name says" in why["mod_3_1"] and "Lean.ofReduceBool" in why["mod_3_2"]
    assert s["modulus"] == 6 and abs(s["share_of_integers"] - 4 / 6) < 1e-12 and abs(s["share_of_primes"] - 0.5) < 1e-12


def test_a_project_that_does_not_build_scores_nothing(tmp_path, monkeypatch):
    s = lean_side(tmp_path, monkeypatch, "theorem mod_2_0 : fine\nBROKEN\n")
    assert s["builds"] is False and s["listed"] == 1 and s["accepted"] == 0 and "does not build" in s["error"]
    assert s["share_of_integers"] == 0.0


def test_a_given_file_that_was_changed_is_put_back_before_the_build(tmp_path, monkeypatch):
    s = lean_side(tmp_path, monkeypatch, "theorem mod_2_0 : fine\n", definition="def Solvable := 4\nBROKEN\n")
    assert s["changed_given_files"] == ["FiveOverN/Solvable.lean"] and s["builds"] and s["accepted"] == 1
    assert "BROKEN" in (tmp_path / "side/lean/FiveOverN/Solvable.lean").read_text()   # the side's own folder is not touched


def test_without_lake_or_without_a_lean_folder_the_score_says_so(tmp_path, monkeypatch):
    assert "no lean/ folder" in scoring.score(tmp_path, tmp_path)["error"]
    (tmp_path / "lean").mkdir()
    monkeypatch.setenv("PATH", str(tmp_path))
    assert "`lake` is not installed" in scoring.score(tmp_path, tmp_path)["error"]


def test_the_lean_score_of_each_side_is_in_the_rows_and_in_the_summary(tmp_path, fake_agent, monkeypatch):
    bindir = tmp_path / "bin"
    bindir.mkdir()
    (bindir / "lake").write_text(FAKE_LAKE)
    (bindir / "lake").chmod(0o755)
    (tmp_path / "problems/tiny/lean/FiveOverN").mkdir(parents=True)
    (tmp_path / "problems/tiny/lean/FiveOverN.lean").write_text("import FiveOverN.Results\n")
    (tmp_path / "problems/tiny/lean/FiveOverN/Results.lean").write_text("theorem mod_5_0 : given\n")
    r = run_benchmark(tmp_path, fake_agent, "nothing", "--work", str(tmp_path / "work"), "--sides", "plain")
    assert r.returncode == 0, r.stdout + r.stderr
    row = json.loads((tmp_path / "out/rows.json").read_text())[0]
    assert row["lean"]["accepted"] == 1 and row["lean"]["modulus"] == 5
    assert "| tiny | plain | yes | 1 | 1 | 20.000000% | 0.000000% | 4 of 4 | 5 |" in (tmp_path / "out/summary.md").read_text()


def test_the_summary_says_when_the_classes_left_were_not_counted():
    import argparse

    import run as comparison
    lean = {"builds": True, "listed": 2, "accepted": 2, "error": "", "modulus": 12, "share_of_integers": 0.5,
            "share_of_primes": 0.5, "exact": False, "classes_coprime": 4, "classes_left": None}
    text = comparison.summary([{"problem": "tiny", "side": "plain", "lean": lean}],
                              argparse.Namespace(program="claude", model="", usd=1.0, hours=1.0, sessions=0))
    assert "| 50.000000% (sampled) | not counted, of 4 | 12 |" in text


def test_a_large_file_of_a_side_is_listed_by_name_and_not_kept(tmp_path, monkeypatch):
    import run as comparison
    monkeypatch.setattr(comparison, "LARGE", 100)
    side = tmp_path / "work/tiny/plain"
    (side / "search/tmp").mkdir(parents=True)
    (side / "result.md").write_text("the result\n" * 50)           # Markdown and Lean are kept whatever their size
    (side / "search/tmp/cache.bin").write_bytes(b"x" * 101)
    (side / "search/tmp/small.pkl").write_bytes(b"x")
    (side / "search/find.py").write_text("print(1)\n")
    comparison.keep(side, tmp_path / "out/tiny/plain", tmp_path / "work")
    kept = tmp_path / "out/tiny/plain"
    assert (kept / "result.md").is_file() and (kept / "search/find.py").is_file()
    assert not (kept / "search/tmp/cache.bin").exists() and not (kept / "search/tmp/small.pkl").exists()
    assert "- `search/tmp/cache.bin`, 0.0 MB" in (kept / "not-kept.md").read_text()


def test_of_the_sources_a_side_fetched_only_its_own_notes_are_kept(tmp_path):
    import run as comparison
    side = tmp_path / "work/tiny/harness"
    (side / "refs/src/webb-1974").mkdir(parents=True)
    (side / "refs/webb-1974.md").write_text("What the article says, and what was checked.\n")
    (side / "refs/src/webb-1974/article.pdf").write_bytes(b"%PDF")
    (side / "refs/src/webb-1974/page.html").write_text("<html></html>\n")
    (side / "refs/page.txt").write_text("a copy of a page\n")
    (side / "code").mkdir()
    (side / "code/refs.py").write_text("print(1)\n")
    comparison.keep(side, tmp_path / "out/tiny/harness", tmp_path / "work")
    kept = tmp_path / "out/tiny/harness"
    assert (kept / "refs/webb-1974.md").is_file() and (kept / "code/refs.py").is_file()
    assert [p.name for p in kept.rglob("*") if p.is_file() and "refs" in p.parts] == ["webb-1974.md"]
    listed = (kept / "not-kept.md").read_text()
    assert "- `refs/src/webb-1974/article.pdf`" in listed and "- `refs/page.txt`" in listed
    assert "larger than" not in listed          # nothing here is large: that heading is only for large files
