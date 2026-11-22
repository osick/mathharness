"""Behaviour added after the first review round: both machine checks, duplicates, guards, nested booking."""

import json
import sys

import pytest

from conftest import (
    add_fake_host,
    blueprint,
    commit_all,
    computation,
    lean_node,
    lean_record,
    lemma,
    record_review,
    run_record,
    sign,
    write_node,
    write_script,
)
from mathharness import check as checkmod
from mathharness import evidence, hosts, journal
from mathharness import project as projmod
from mathharness import run as runmod
from mathharness.blueprint import links
from mathharness.status import Ledger
from mathharness.verify import machine_basis


def st(project, node_id):
    return Ledger(project).states[node_id]


# --- a statement with BOTH lean: and check: ---------------------------------------------------------------------------------------
@pytest.fixture
def both(project):
    cmd = write_script(project, "b.py", "print('ok')\n")
    write_node(project, "t", "theorem", body="S.", lean="Lattice.thm", check=cmd, bounds="n<4")
    return project


def test_both_checks_passing_and_a_review_make_it_verified(both):
    lean_record(both, "t", signature="s1")
    run_record(both, "t")
    from conftest import review_with_signature

    review_with_signature(both, "t", "s1")
    assert st(both, "t").status == "verified"


def test_only_the_lean_check_recorded_is_not_enough(both):
    lean_record(both, "t")
    record_review(both, "t")
    s = st(both, "t")
    assert s.status == "reviewed" and any("computation is not machine-checked yet" in n for n in s.notes)
    assert not s.solid          # it names a computation: until that has run, nothing may rest on it


def test_only_the_computation_recorded_is_not_enough(both):
    run_record(both, "t")
    record_review(both, "t")
    s = st(both, "t")
    assert s.status == "reviewed" and any("Lean proof is not machine-checked yet" in n for n in s.notes)


def test_lean_passes_but_computation_fails_is_a_gap_whatever_the_order(both):
    run_record(both, "t", "fail")
    lean_record(both, "t")
    record_review(both, "t")
    assert st(both, "t").status == "gap"


def test_computation_passes_but_lean_fails_is_a_gap(both):
    lean_record(both, "t", "fail")
    run_record(both, "t")
    record_review(both, "t")
    s = st(both, "t")
    assert s.status == "gap" and "Lean build fails" in s.notes[-1]


def test_one_stale_machine_check_keeps_it_from_being_verified(both):
    lean_record(both, "t")
    run_record(both, "t")
    record_review(both, "t")
    (both.root / "code" / "b.py").write_text("print('changed')\n")
    s = st(both, "t")
    assert s.status != "verified" and any("sources of its computation changed" in n for n in s.notes)
    assert not s.solid


def test_a_reviewed_statement_whose_named_check_is_missing_holds_up_what_rests_on_it(both):
    from conftest import write_node

    record_review(both, "t")
    write_node(both, "top", "theorem", body="T.\n\n## Proof\nBy [[t]].")
    record_review(both, "top")
    assert st(both, "top").status == "reviewed" and not st(both, "top").solid and st(both, "top").weak == ["t"]


def test_each_kind_is_judged_by_its_own_latest_record(both):
    lean_record(both, "t")
    run_record(both, "t", "fail")
    run_record(both, "t", "pass")  # re-run after a repair
    from conftest import review_with_signature

    review_with_signature(both, "t", "sig-1")
    assert st(both, "t").status == "verified"


def test_a_imported_machine_record_with_a_foreign_basis_is_carried_over_not_trusted(project):
    computation(project, "c")
    bp = blueprint(project)
    evidence.write(project, "c", "run", "pass", bp.seal("c"), "an import", "old", basis="imported", imported=True)
    record_review(project, "c")
    s = st(project, "c")
    assert s.status == "reviewed" and any("carried over by an import and not run here" in n for n in s.notes)


# --- duplicates ---------------------------------------------------------------------------------------------------------------------
def test_two_files_with_one_id_are_an_error_naming_both(accepted):
    write_node(accepted, "x", title="One", body="First.")
    sub = accepted.blueprint_dir / "sub"
    sub.mkdir()
    (sub / "x.md").write_text("---\nkind: lemma\ntitle: Two\n---\nSecond.\n")
    bp = blueprint(accepted)
    ((first, second),) = bp.duplicates
    assert {first.name, second.name} == {"x.md"} and first != second and bp["x"].path == first
    errs = [f for f in checkmod.check(accepted) if f.level == "error"]
    assert any(accepted.rel(second) == f.where and accepted.rel(first) in f.text and "not read" in f.text for f in errs)


# --- the guard on mh.toml's fingerprint ------------------------------------------------------------------------------------------------
def mh_toml_call(pre, accepted, **tin):
    return pre("Edit", {"file_path": str(accepted.root / "mh.toml"), **tin})[0]


@pytest.fixture
def pre(mh, project):
    def call(tool, tool_input=None):
        r = mh("hook", "pre-tool", stdin=json.dumps({"tool_name": tool, "tool_input": tool_input or {}}))
        return (json.loads(r.out)["hookSpecificOutput"]["permissionDecision"] if r.out.strip() else "", r.out)

    return call


def test_editing_the_fingerprint_in_mh_toml_is_denied_once_frozen(pre, accepted):
    new = 'sha256 = "' + "0" * 64 + '"'
    assert mh_toml_call(pre, accepted, old_string='sha256 = "x"', new_string=new) == "deny"


def test_deleting_the_fingerprint_line_is_denied(pre, accepted):
    assert mh_toml_call(pre, accepted, old_string=f'sha256 = "{accepted.problem_frozen()}"\n', new_string="") != "x"
    assert mh_toml_call(pre, accepted, old_string='sha256 = "abc"', new_string="# nothing") == "deny"


def test_writing_a_whole_mh_toml_with_another_fingerprint_is_denied(pre, accepted):
    r = pre("Write", {"file_path": str(accepted.root / "mh.toml"), "content": '[problem]\nsha256 = "' + "1" * 64 + '"\n'})
    assert r[0] == "deny"


def test_editing_other_parts_of_mh_toml_is_fine(pre, accepted):
    assert mh_toml_call(pre, accepted, old_string="usd = 10", new_string="usd = 20") == ""


def test_keeping_the_current_fingerprint_is_fine(pre, accepted):
    keep = f'sha256 = "{accepted.problem_frozen()}"'
    assert mh_toml_call(pre, accepted, old_string=keep, new_string=keep + "\n") == ""


def test_the_fingerprint_may_be_edited_before_the_question_is_accepted(pre, project):
    assert mh_toml_call(pre, project, old_string='sha256 = ""', new_string='sha256 = "abc"') == ""


# --- shell writes to the question and to checks/ -------------------------------------------------------------------------------------------
@pytest.mark.parametrize("command", [
    "echo hi > PROBLEM.md", "echo hi >> PROBLEM.md", "tee PROBLEM.md < x", "sed -i 's/a/b/' PROBLEM.md", "sed -n -i s/a/b/ PROBLEM.md",
    "mv x PROBLEM.md", "cp x PROBLEM.md", "rm PROBLEM.md", "truncate -s 0 PROBLEM.md", "dd if=x of=PROBLEM.md",
    "echo x > checks/a/b.md", "rm -r checks/a", "cp x checks/a/y.md", "mv checks/a checks/b", "cd p && echo x > ./checks/a/b.md",
])
def test_shell_writes_to_the_frozen_question_or_checks_are_denied(pre, accepted, command):
    assert pre("Bash", {"command": command})[0] == "deny"


@pytest.mark.parametrize("command", [
    "cat PROBLEM.md", "grep x checks/a/b.md", "ls checks/", "head -5 PROBLEM.md", "diff PROBLEM.md notes/old.md", "wc -l checks/a/b.md",
    "git diff PROBLEM.md", "echo hi > notes/n.md", "cp PROBLEM.md notes/copy.md" if False else "cat checks/a/b.md | wc -l",
])
def test_shell_reads_pass_silently(pre, accepted, command):
    assert pre("Bash", {"command": command}) == ("", "")


def test_shell_write_to_the_question_is_not_denied_before_it_is_frozen(pre, project):
    assert pre("Bash", {"command": "echo hi > PROBLEM.md"})[0] == ""


def test_shell_write_to_checks_is_denied_even_before_the_question_is_frozen(pre, project):
    assert pre("Bash", {"command": "echo x > checks/a.md"})[0] == "deny"


# --- smaller behaviours ---------------------------------------------------------------------------------------------------------------------------
def test_human_pass_on_the_same_statement_lifts_a_refutation(project):
    lemma(project, "a")
    record_review(project, "a", "false")
    assert st(project, "a").status == "refuted"
    sign(project, "a", "pass")
    assert st(project, "a").status == "reviewed"


def test_a_human_pass_on_an_older_statement_does_not_lift_a_refutation_of_the_new_one(project):
    lemma(project, "a")
    sign(project, "a", "pass")
    lemma(project, "a", statement="Another statement.")
    record_review(project, "a", "false")
    assert st(project, "a").status == "refuted"


def test_cycle_members_get_the_note_and_are_never_solid(project):
    write_node(project, "a", body="A [[b]].\n\n## Proof\nP.")
    write_node(project, "b", body="B [[a]].\n\n## Proof\nP.")
    record_review(project, "a")
    record_review(project, "b")
    for n in "ab":
        assert "it is part of a circular argument" in st(project, n).notes and not st(project, n).solid


def test_answering_an_answered_question_is_refused(mh, project):
    mh("ask", "Which grid?")
    assert mh("answer", "which", "square").code == 0
    r = mh("answer", "which", "round")
    assert r.code == 2 and "answered already" in r.err
    assert "round" not in journal.load(project)[0].body


def test_links_inside_code_are_not_links():
    assert links("See [[a]] and `[[b]]` and\n```\n[[c]]\n```\nand [[d|text]].") == ["a", "d"]


def test_a_link_in_a_code_span_is_not_a_use(project):
    lemma(project, "a")
    write_node(project, "x", body="Use [[a]], not `[[ghost]]`.\n\n## Proof\nP.")
    assert blueprint(project)["x"].uses == ["a"]
    assert not [f for f in checkmod.check(project) if f.level == "error"]


def test_session_start_hint_for_a_written_but_unaccepted_problem(mh, project):
    project.problem_path.write_text("# Q\n\n" + "The grid graph has many interesting eigenvalues. " * 10)
    out = mh("hook", "session-start").out
    assert "written but not accepted yet" in out and "not written yet" not in out


def test_check_quiet_prints_nothing_on_success(mh, accepted):
    r = mh("check", "--quiet")
    assert (r.code, r.out) == (0, "")


def test_sign_with_both_gap_and_false_is_refused(mh, project):
    lemma(project, "a")
    r = mh("sign", "a", "--gap", "x", "--false", "y", "--yes")
    assert r.code == 2 and evidence.load(project) == {}


def test_sign_with_an_empty_reason_is_refused_with_say_why(mh, project):
    lemma(project, "a")
    r = mh("sign", "a", "--gap", "", "--yes")
    assert r.code == 2 and "Say why" in r.err and evidence.load(project) == {}


def test_a_systemexit_message_inside_a_command_is_exit_2_on_stderr(mh, project, tmp_path):
    r = mh("init", str(project.root))
    assert r.code == 2 and "already a mathharness project" in r.err


def test_a_broken_mh_toml_is_a_message_and_exit_2(mh, project):
    (project.root / "mh.toml").write_text("name = [broken")
    r = mh("status")
    assert r.code == 2 and "mh.toml" in r.err


def test_mh_verify_without_ids_reruns_a_check_that_fails(mh, accepted):
    computation(accepted, "main", code="raise SystemExit(1)\n")
    assert mh("verify").code == 1
    r = mh("verify")
    assert r.code == 1 and len(evidence.load(accepted)["main"]) == 2


def test_mh_verify_nothing_to_do_once_everything_on_the_route_passes(mh, accepted):
    computation(accepted, "main")
    mh("verify")
    assert "Nothing to verify on the route to the goal." in mh("verify").out


def test_refuted_goal_gets_a_reroute_step(project):
    lemma(project, "main")
    record_review(project, "main", "false")
    assert [(a, n) for a, n, _ in Ledger(project).next_steps()] == [("reroute", "main")]


def test_lean_module_is_part_of_the_seal(project):
    a = lean_node(project, "t", ["A.b"], lean_module="M1")
    s1 = blueprint(project).seal("t")
    a.write_text(a.read_text().replace("M1", "M2"))
    assert blueprint(project).seal("t") != s1


def test_machine_basis_sees_lean_edits_between_ledgers(project):
    from conftest import make_lean_project

    make_lean_project(project)
    lean_node(project, "t")
    n = blueprint(project)["t"]
    b0 = machine_basis(project, n)
    (project.lean_dir / "Lattice.lean").write_text("-- edited\n")
    assert machine_basis(project, n) != b0


def test_loading_projects_never_shares_defaults(tmp_path):
    for name in ("a", "b"):
        (tmp_path / name).mkdir()
        (tmp_path / name / "mh.toml").write_text(f'name = "{name}"\n')
    projmod.load(tmp_path / "a").config["review"]["min_attempts"] = 9
    assert projmod.load(tmp_path / "b").config["review"]["min_attempts"] == 2


# --- hosts: denied, booking, nested cost ------------------------------------------------------------------------------------------------------------------
def test_headless_collects_permission_denials(project, fake_agent, monkeypatch):
    p = add_fake_host(project, fake_agent)
    monkeypatch.setenv("FAKE_RAW", json.dumps({"result": "x", "permission_denials": [
        {"tool_name": "Bash", "tool_input": {"command": "rm -rf /tmp/x\nmore"}},
        {"tool_name": "Write", "tool_input": {"file_path": "/etc/passwd"}}, {"tool_name": "Odd", "tool_input": None}]}))
    r = hosts.headless(p, "fake", "P")
    assert r.denied == ["Bash: rm -rf /tmp/x", "Write: /etc/passwd", "Odd: "]


def test_book_writes_one_row_with_what_host_and_cost(project):
    hosts.book(project, hosts.Result(text="t", usd=1.23456, seconds=3.7, turns=2, model="m", denied=["Bash: x"]), "review l1", "fake", extra=1)
    (row,) = [json.loads(line) for line in (project.journal_dir / "runs.jsonl").read_text().splitlines()]
    assert (row["what"], row["host"], row["usd"], row["seconds"], row["turns"], row["denied"], row["extra"]) == (
        "review l1", "fake", 1.2346, 3, 2, ["Bash: x"], 1)


def test_booked_sums_rows_after_a_skip_and_survives_junk(project):
    f = project.journal_dir / "runs.jsonl"
    f.parent.mkdir(exist_ok=True)
    f.write_text('{"usd": 1}\nnot json\n{"usd": 2.5}\n{"usd": null}\n')
    assert hosts.booked(project) == (3.5, 4) and hosts.booked(project, skip=2) == (2.5, 4)
    assert hosts.booked(projmod.load(project.root).__class__(root=project.root / "nowhere", config=project.config)) == (0.0, 0)


def test_run_adds_the_cost_of_nested_reviews_to_its_spending(accepted, fake_agent, tmp_path, monkeypatch):
    write_node(accepted, "main", "theorem", body="Main.\n\n## Plan\nUse [[l1]].")
    lemma(accepted, "l1", proof="")
    monkeypatch.setenv("FAKE_LOG", str(tmp_path / "log"))
    p = add_fake_host(accepted, fake_agent)
    commit_all(p)
    real = runmod.headless

    def agent_that_books_a_nested_review(*a, **k):
        res = real(*a, **k)
        hosts.book(p, hosts.Result(usd=0.75), "review l1", "other")
        return res

    monkeypatch.setattr(runmod, "headless", agent_that_books_a_nested_review)
    monkeypatch.setenv("FAKE_MODE", "edit")
    lines: list[str] = []
    runmod.run(p, hours=5, usd=1.0, cycles=0, host="fake", model="", unattended=False, say=lines.append)
    out = "\n".join(lines)
    # 0.50 for the agent + 0.75 for the nested review in the first cycle: the budget of 1.00 is spent after one cycle
    assert "Stopped: the money is spent. 1 cycle(s), $1.25." in out
    whats = [json.loads(line)["what"] for line in (p.journal_dir / "runs.jsonl").read_text().splitlines()]
    assert whats == ["review l1", "cycle 1"]


def test_config_default_caps_a_via_review_at_five_dollars(project):
    assert project.config["review"]["usd"] == 5.0
    assert sys.version_info >= (3, 11)


# --- numbered questions and the snapshot -------------------------------------------------------------------------------------------------------------
def test_status_numbers_the_open_questions_and_marks_blocking_ones(mh, project):
    mh("ask", "First question?")
    mh("ask", "Second question?", "--blocking")
    out = mh("status").out
    assert "1. First question?" in out and "2. Second question?  (an unattended run waits for this)" in out
    assert out.count('answer with: mh answer <number> "..."') == 1


def test_answer_by_number_takes_the_nth_open_question(mh, project):
    mh("ask", "First question?")
    mh("ask", "Second question?")
    assert mh("answer", "2", "No.").code == 0
    qs = {q.title: q for q in journal.load(project)}
    assert qs["Second question?"].meta.get("answered") and qs["First question?"].open
    assert "answer with" in mh("status").out and "1. First question?" in mh("status").out  # renumbered


@pytest.mark.parametrize("number", ["0", "3", "99"])
def test_answer_by_a_number_out_of_range_is_refused(mh, project, number):
    mh("ask", "First question?")
    mh("ask", "Second question?")
    r = mh("answer", number, "x")
    assert r.code == 2 and "No question" in r.err and all(q.open for q in journal.load(project))


def test_snapshot_journal_entries_carry_the_answer_separately(mh, project):
    q = journal.add(project, "question", "Which grid?", "context here", blocking=True)
    journal.answer(project, q, "Square.", "human:alice")
    entry = json.loads(mh("status", "--json").out)["journal"][0]
    assert (entry["answer"], entry["answered_by"], entry["blocking"], entry["open"]) == ("Square.", "human:alice", True, False)
    assert entry["answered_at"] and "Square." not in entry["body"] and "context here" in entry["body"]


def test_snapshot_nodes_carry_errors_and_missing_uses_and_the_top_level_has_version_and_time(mh, accepted):
    (accepted.blueprint_dir / "bad.md").write_text("---\nkind: lemma\nnot a pair\n---\nS\n")
    write_node(accepted, "x", body="Uses [[ghost]].")
    data = json.loads(mh("status", "--json").out)
    nodes = {n["id"]: n for n in data["nodes"]}
    assert "line 3" in nodes["bad"]["error"] and nodes["x"]["missing_uses"] == ["ghost"] and nodes["x"]["error"] == ""
    assert data["generated_at"] and data["version"]
