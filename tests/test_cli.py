import json

import pytest

from conftest import (
    PROBLEM_TEXT,
    computation,
    good_report,
    lemma,
    record_review,
    write_node,
)
from mathharness import __version__, evidence, journal
from mathharness import project as projmod


@pytest.fixture
def goal_project(accepted):
    """main (theorem, plan only) -> lemma l1 (proved) and l2 (open); definition d."""
    write_node(accepted, "d", "definition", title="The grid", body="The grid graph.")
    write_node(accepted, "main", "theorem", title="Main result", body="Main [[d]].\n\n## Plan\nUse [[l1]] and [[l2]].")
    lemma(accepted, "l1", statement="Claim one [[d]].", title="Claim one")
    write_node(accepted, "l2", title="Claim two", body="Claim two.")
    return accepted


@pytest.fixture
def report_file(project):
    p = project.root / "notes" / "report.md"
    p.write_text(good_report())
    return p


# --- init ---------------------------------------------------------------------------------------------------------------------------
def test_init_creates_a_project(mh, tmp_path):
    r = mh("init", str(tmp_path / "fresh"), "--title", "My problem")
    assert r.code == 0 and "A new project in" in r.out
    root = tmp_path / "fresh"
    for name in ("mh.toml", "PROBLEM.md", "AGENTS.md", "CLAUDE.md", ".gitignore", ".claude/settings.json", "blueprint", "journal", ".git"):
        assert (root / name).exists(), name
    assert "# My problem" in (root / "PROBLEM.md").read_text()


def test_init_without_git(mh, tmp_path):
    assert mh("init", str(tmp_path / "nogit"), "--no-git").code == 0
    assert not (tmp_path / "nogit" / ".git").exists()


def test_init_into_an_existing_project_refuses_and_changes_nothing(mh, project):
    before = (project.root / "mh.toml").read_text()
    r = mh("init", str(project.root))
    assert r.code != 0 and "already a mathharness project" in r.err
    assert (project.root / "mh.toml").read_text() == before


def test_init_into_an_existing_project_exits_with_code_2(mh, project):
    assert mh("init", str(project.root)).code == 2


def test_init_into_a_folder_with_a_problem_file_keeps_it(mh, tmp_path):
    d = tmp_path / "has-problem"
    d.mkdir()
    (d / "PROBLEM.md").write_text("# Mine\n\nMy words.\n")
    assert mh("init", str(d)).code == 0
    assert (d / "PROBLEM.md").read_text() == "# Mine\n\nMy words.\n"


# --- status, brief, next, show ----------------------------------------------------------------------------------------------------------
def test_status_of_a_fresh_project_says_the_goal_is_not_stated(mh):
    r = mh("status")
    assert r.code == 0 and "Eigenvalues of lattices" in r.out and "goal   (not stated yet: blueprint/main.md)" in r.out
    assert "route  0 of 0" in r.out


def test_status_shows_goal_route_and_next_steps(mh, goal_project):
    r = mh("status")
    assert r.code == 0
    assert "goal   Main result [main]" in r.out and "open" in r.out
    assert "route  1 of 4 statements solid" in r.out
    assert "the route to the goal" in r.out and "prove" in r.out and "Claim two" in r.out


def test_status_lists_off_route_statements_only_with_all(mh, goal_project):
    lemma(goal_project, "aside", title="Aside")
    assert "1 statement(s) are not on the route" in mh("status").out and "Aside" not in mh("status").out
    assert "not on the route to the goal" in mh("status", "--all").out and "Aside" in mh("status", "--all").out


def test_status_shows_open_questions_under_needs_you(mh, project):
    mh("ask", "Should we use periodic boundary?")
    r = mh("status")
    assert "needs you (1)" in r.out and "periodic boundary" in r.out and "mh answer" in r.out


def test_status_json_parses_and_has_the_whole_state(mh, goal_project):
    record_review(goal_project, "l1")
    data = json.loads(mh("status", "--json").out)
    assert data["goals"] == ["main"] and data["progress"] == {"solid": 2, "total": 4}
    nodes = {n["id"]: n for n in data["nodes"]}
    assert nodes["l1"]["status"] == "reviewed" and nodes["l1"]["solid"] and nodes["l2"]["status"] == "open"
    assert nodes["main"]["on_route"] and nodes["main"]["is_goal"] and nodes["l1"]["checks"][0]["verdict"] == "pass"
    assert data["problem_frozen"] is True and data["goal_reached"] is False
    assert [n["action"] for n in data["next"]]


def test_status_json_of_an_empty_project(mh):
    data = json.loads(mh("status", "--json").out)
    assert data["nodes"] == [] and data["progress"] == {"solid": 0, "total": 0}


def test_status_of_a_solved_project_says_so(mh, accepted):
    write_node(accepted, "main", "definition", body="Done.")
    assert "The goal is solid" in mh("status").out


def test_no_command_inside_a_project_prints_the_status(mh):
    assert "goal" in mh().out


def test_brief_has_the_rules_and_the_dead_ends(mh, goal_project):
    mh("log", "--dead-end", "Tried a direct computation", "--why", "it needs n^6 steps")
    mh("log", "A finding about the grid")
    r = mh("brief")
    assert r.code == 0 and "how this works" in r.out
    assert "dead ends" in r.out and "Tried a direct computation" in r.out and "n^6 steps" in r.out
    assert "latest notes" in r.out and "A finding about the grid" in r.out


def test_brief_shows_what_the_mathematician_said(mh, project):
    mh("ask", "Square grids only?")
    qid = journal.load(project)[0].id
    mh("answer", qid, "Yes, only square grids.")
    out = mh("brief").out
    assert "taken as given" in out and "Yes, only square grids." in out


def test_next_without_a_goal_says_plan(mh):
    r = mh("next")
    assert r.code == 0 and r.out.startswith("plan") and "blueprint/main.md" in r.out


def test_next_lists_titles_ids_and_reasons(mh, goal_project):
    out = mh("next").out
    assert "review  Claim one  [l1]" in out and "prove   Claim two  [l2]" in out and "prove   Main result  [main]" in out
    assert out.index("review") < out.index("Claim two")


def test_next_json(mh, goal_project):
    steps = json.loads(mh("next", "--json").out)
    assert [(s["action"], s["node"]) for s in steps] == [("review", "l1"), ("prove", "l2"), ("prove", "main")]
    assert all(s["why"] for s in steps)


def test_next_when_the_goal_is_solid(mh, accepted):
    write_node(accepted, "main", "definition", body="Done.")
    assert "The goal is solid" in mh("next").out


def test_next_with_a_goal_but_nothing_to_do_says_so(mh, accepted):
    write_node(accepted, "main", "conjecture", body="Open, and only a conjecture.")
    out = mh("next").out
    assert "prove" in out  # a conjecture that is the goal is still listed


def test_show_prints_status_text_and_checks(mh, goal_project):
    record_review(goal_project, "l1")
    out = mh("show", "l1").out
    assert "Claim one  [l1]" in out and "status  reviewed" in out and "Claim one [[d]]." in out
    assert "Proof." in out and "uses" in out and "used by" in out and "review" in out and "checks" in out


def test_show_marks_checks_of_an_older_text(mh, goal_project):
    record_review(goal_project, "l1")
    lemma(goal_project, "l1", statement="Claim one, strengthened [[d]].", title="Claim one")
    out = mh("show", "l1").out
    assert "(of an older text)" in out and "changed since its last review" in out


def test_show_unknown_id_hints_and_exits_2(mh, goal_project):
    r = mh("show", "l")
    assert r.code == 2 and "There is no statement `l`" in r.err and "Did you mean: " in r.err and "l1" in r.err


def test_show_unknown_id_without_a_near_miss_points_to_status(mh, goal_project):
    r = mh("show", "zzz")
    assert r.code == 2 and "mh status --all" in r.err


# --- new ---------------------------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("kind", ["definition", "lemma", "proposition", "theorem", "corollary", "conjecture", "computation", "cited"])
def test_new_creates_a_statement_file_of_each_kind(mh, project, kind):
    r = mh("new", kind, "my-thing")
    assert r.code == 0 and r.out.strip() == "blueprint/my-thing.md"
    text = (project.blueprint_dir / "my-thing.md").read_text()
    assert f"kind: {kind}" in text and "title: My thing" in text
    assert ("source:" in text) == (kind == "cited") and ("check:" in text and "bounds:" in text) == (kind == "computation")
    assert ("## Plan" in text) == (kind in ("lemma", "proposition", "theorem", "corollary"))


def test_new_with_title_and_uses(mh, project):
    write_node(project, "a")
    mh("new", "lemma", "b", "--title", "Bee: the lemma", "--uses", "a, c")
    out = mh("check")
    text = (project.blueprint_dir / "b.md").read_text()
    assert 'title: "Bee: the lemma"' in text and "uses: [a, c]" in text
    assert "uses `c`, which is not in the blueprint" in out.out and out.code == 1


@pytest.mark.parametrize("bad", ["Upper", "with space", "under_score", "dot.dot", ""])
def test_new_rejects_bad_ids(mh, project, bad):
    r = mh("new", "lemma", bad)
    assert r.code == 2 and "lower-case letters, digits and hyphens" in r.err
    assert list(project.blueprint_dir.glob("*.md")) == []


def test_new_refuses_to_overwrite(mh, project):
    mh("new", "lemma", "x")
    first = (project.blueprint_dir / "x.md").read_text()
    (project.blueprint_dir / "x.md").write_text(first + "\nedited")
    r = mh("new", "lemma", "x")
    assert r.code == 2 and "exists already" in r.err and (project.blueprint_dir / "x.md").read_text().endswith("edited")


def test_new_with_an_unknown_kind_is_a_usage_error(mh):
    assert mh("new", "poem", "x").code == 2


def test_new_cited_with_source(mh, project):
    mh("new", "cited", "c", "--source", "A. Author, Book (2000), p. 5")
    assert "A. Author, Book (2000), p. 5" in (project.blueprint_dir / "c.md").read_text()


def test_fresh_lemma_from_new_is_open_not_claimed(mh, project):
    mh("new", "lemma", "x")
    assert json.loads(mh("status", "--json", "--all").out)["nodes"][0]["status"] == "open"


@pytest.mark.parametrize("kind", ["lemma", "definition", "conjecture", "cited", "computation"])
def test_a_fresh_template_is_a_todo_until_it_is_written(mh, project, kind):
    """A file straight from `mh new` has no live link, counts for nothing, and `mh check` says it is unwritten."""
    mh("new", kind, "t")
    text = (project.blueprint_dir / "t.md").read_text()
    assert "[[their-id]]" in text and "TODO" in text
    r = mh("check")
    assert r.code == 1 and "still the template's placeholder" in r.out and "not in the blueprint" not in r.out
    node = json.loads(mh("status", "--json", "--all").out)["nodes"][0]
    assert node["status"] not in ("reviewed", "verified", "cited") and (kind == "definition" or not node["solid"])


def test_a_template_passes_check_once_its_placeholders_are_written(mh, project):
    mh("new", "cited", "c", "--source", "A. Author, Book (2000), Theorem 2")
    path = project.blueprint_dir / "c.md"
    path.write_text(path.read_text().replace("TODO: the statement", "Every such thing is so"))
    assert mh("check").code == 0
    assert json.loads(mh("status", "--json", "--all").out)["nodes"][0]["status"] == "cited"


# --- check -------------------------------------------------------------------------------------------------------------------------------------
def test_check_of_a_clean_project(mh, goal_project):
    r = mh("check")
    assert r.code == 0 and r.out.strip().startswith("OK: 4 statement(s)")


def test_check_reports_errors_with_exit_code_1(mh, goal_project):
    (goal_project.blueprint_dir / "bad.md").write_text("---\nkind: lemma\nstatus: reviewed\n---\nS\n")
    r = mh("check")
    assert r.code == 1 and "error" in r.out and "remove `status`" in r.out and "1 error(s)" in r.out


def test_check_strict_fails_on_warnings(mh, project):
    r = mh("check")
    assert r.code == 0 and "warning" in r.out
    r = mh("check", "--strict")
    assert r.code == 1 and "(--strict)" in r.out


def test_check_quiet_hides_warnings_but_keeps_errors(mh, project):
    r = mh("check", "--quiet")
    assert r.code == 0 and "not frozen" not in r.out and "warning" not in r.out
    (project.blueprint_dir / "bad.md").write_text("---\nkind: lemma\nstatus: x\n---\nS\n")
    r = mh("check", "--quiet")
    assert r.code == 1 and "remove `status`" in r.out


def test_check_counts_warnings_in_the_ok_line(mh, project):
    assert "warning(s)" in mh("check").out


# --- packet ---------------------------------------------------------------------------------------------------------------------------------------
def test_packet_prints_what_a_reviewer_reads(mh, goal_project):
    r = mh("packet", "l1")
    assert r.code == 0 and "Review packet: Claim one" in r.out and "Claim one [[d]]." in r.out and "The grid graph." in r.out


def test_packet_of_an_unknown_statement_exits_2(mh, goal_project):
    assert mh("packet", "nope").code == 2


# --- review ---------------------------------------------------------------------------------------------------------------------------------------------
def test_review_records_a_good_report_and_says_what_it_is_now(mh, goal_project, report_file):
    r = mh("review", "l1", "--verdict", "pass", "--by", "agent-a", "--report", str(report_file))
    assert r.code == 0 and "Recorded: pass by agent-a" in r.out and "is now: reviewed" in r.out
    recs = evidence.load(goal_project)["l1"]
    assert len(recs) == 1 and recs[0].verdict == "pass" and recs[0].by == "agent-a"


def test_the_packet_names_its_text_and_a_review_of_a_changed_text_is_not_taken(mh, goal_project, report_file):
    import re

    code = re.search(r"--read (\w+)", mh("packet", "l1").out).group(1)
    statement = goal_project.root / "blueprint/l1.md"
    before = statement.read_text()
    statement.write_text(before + "\nAnd one more step, which the referee never saw.\n")
    r = mh("review", "l1", "--verdict", "pass", "--by", "referee", "--report", str(report_file), "--read", code)
    assert r.code == 2 and "has changed since the packet you read" in r.err and "l1" not in evidence.load(goal_project)
    statement.write_text(before)
    r = mh("review", "l1", "--verdict", "pass", "--by", "referee", "--report", str(report_file), "--read", code)
    assert r.code == 0 and "mathharness" not in evidence.load(goal_project)["l1"][-1].body


def test_a_review_that_does_not_name_its_packet_is_taken_and_says_so(mh, goal_project, report_file):
    assert mh("review", "l1", "--verdict", "pass", "--by", "referee", "--report", str(report_file)).code == 0
    assert "does not say which packet was read" in evidence.load(goal_project)["l1"][-1].body


def test_review_refuses_a_report_that_is_on_record_already(mh, goal_project, report_file):
    # seen in a real run: a referee could not write its report, and an older file of the same name was recorded
    assert mh("review", "l1", "--verdict", "pass", "--by", "referee", "--report", str(report_file)).code == 0
    statement = goal_project.root / "blueprint/l1.md"
    statement.write_text(statement.read_text() + "\nAnd one more step.\n")
    r = mh("review", "l1", "--verdict", "pass", "--by", "another referee", "--report", str(report_file))
    assert r.code == 2 and "is on record already" in r.err and "new file" in r.err
    assert len(evidence.load(goal_project)["l1"]) == 1
    report_file.write_text(report_file.read_text().replace("n = 0, 1, 2", "n = 0, 1, 2, 3"))
    assert mh("review", "l1", "--verdict", "pass", "--by", "another referee", "--report", str(report_file)).code == 0


def test_review_reads_the_report_from_stdin(mh, goal_project):
    r = mh("review", "l1", "--verdict", "gap", "--report", "-", stdin=good_report())
    assert r.code == 0 and "is now: gap" in r.out and "a review found a hole" in r.out
    assert evidence.load(goal_project)["l1"][0].by == "reviewer"


def test_review_with_a_bad_report_is_refused_and_writes_nothing(mh, goal_project, project):
    bad = project.root / "notes" / "bad.md"
    bad.write_text("Looks fine to me.")
    r = mh("review", "l1", "--verdict", "pass", "--report", str(bad))
    assert r.code == 2 and "The report is not taken" in r.err and "Attempts to break it" in r.err
    assert evidence.load(goal_project) == {} and not project.checks_dir.exists()


def test_review_without_verdict_or_report_says_how(mh, goal_project):
    r = mh("review", "l1")
    assert r.code == 2 and "mh review <id> --verdict" in r.err
    assert mh("review", "l1", "--verdict", "pass").code == 2


def test_review_with_a_missing_report_file(mh, goal_project):
    r = mh("review", "l1", "--verdict", "pass", "--report", "nope.md")
    assert r.code == 2 and "no such file" in r.err


def test_review_with_an_invalid_verdict_is_a_usage_error(mh, goal_project, report_file):
    assert mh("review", "l1", "--verdict", "maybe", "--report", str(report_file)).code == 2


@pytest.mark.parametrize("target,needle", [("d", "definition has nothing to review"), ("l2", "has no proof yet")])
def test_review_of_a_definition_or_a_statement_without_proof_is_refused(mh, goal_project, report_file, target, needle):
    r = mh("review", target, "--verdict", "pass", "--report", str(report_file))
    assert r.code == 2 and needle in r.err and evidence.load(goal_project) == {}


def test_review_of_a_conjecture_is_refused(mh, accepted, report_file):
    write_node(accepted, "j", "conjecture", body="Maybe.\n\n## Proof\nhere")
    r = mh("review", "j", "--verdict", "pass", "--report", str(report_file))
    assert r.code == 2 and "conjecture has nothing to review" in r.err


def test_review_of_an_unknown_statement(mh, goal_project, report_file):
    assert mh("review", "zzz", "--verdict", "pass", "--report", str(report_file)).code == 2


def test_review_of_a_cited_statement_needs_no_proof(mh, accepted, report_file):
    write_node(accepted, "c", "cited", body="Theorem.", source="Book p. 1")
    assert mh("review", "c", "--verdict", "pass", "--report", str(report_file)).code == 0


def test_review_false_refutes(mh, goal_project, report_file):
    r = mh("review", "l1", "--verdict", "false", "--report", str(report_file))
    assert r.code == 0 and "is now: refuted" in r.out


def test_review_by_a_human_name_skips_the_report_lint(mh, goal_project, project):
    short = project.root / "notes" / "short.md"
    short.write_text("fine")
    assert mh("review", "l1", "--verdict", "pass", "--by", "human:alice", "--report", str(short)).code == 0


def test_review_via_a_fake_agent_records_the_agents_verdict(mh, goal_project, fake_agent, monkeypatch):
    from conftest import add_fake_host

    add_fake_host(goal_project, fake_agent)
    monkeypatch.setenv("FAKE_RESULT", good_report() + "\nVERDICT: pass\n")
    r = mh("review", "l1", "--via", "fake")
    assert r.code == 0 and "Recorded: pass by fake (headless, blind)" in r.out
    assert evidence.load(goal_project)["l1"][0].by == "fake (headless, blind)"


def test_review_via_an_agent_without_a_verdict_exits_2(mh, goal_project, fake_agent, monkeypatch):
    from conftest import add_fake_host

    add_fake_host(goal_project, fake_agent)
    monkeypatch.setenv("FAKE_RESULT", "no verdict here")
    r = mh("review", "l1", "--via", "fake")
    assert r.code == 2 and "no `VERDICT:` line" in r.err and evidence.load(goal_project) == {}


def test_review_via_a_short_agent_report_is_taken_with_a_remark(mh, goal_project, fake_agent, monkeypatch):
    from conftest import add_fake_host

    add_fake_host(goal_project, fake_agent)
    monkeypatch.setenv("FAKE_RESULT", "VERDICT: pass")
    assert mh("review", "l1", "--via", "fake").code == 0
    assert "this report was taken although" in evidence.load(goal_project)["l1"][0].body


# --- sign ---------------------------------------------------------------------------------------------------------------------------------------------------
def test_sign_yes_records_a_human_signature(mh, goal_project):
    r = mh("sign", "l1", "--yes")
    assert r.code == 0 and "Signed (pass) as human:Test Person" in r.out and "is now: reviewed" in r.out
    rec = evidence.load(goal_project)["l1"][0]
    assert rec.kind == "sign" and rec.human and rec.verdict == "pass"


def test_sign_works_without_a_terminal_even_without_yes(mh, goal_project):
    assert mh("sign", "l1").code == 0


def test_sign_gap_and_note(mh, goal_project):
    r = mh("sign", "l1", "--gap", "step 2 is not justified", "--yes")
    assert r.code == 0 and "is now: gap" in r.out
    assert "step 2 is not justified" in evidence.load(goal_project)["l1"][0].body


def test_sign_false_refutes(mh, goal_project):
    r = mh("sign", "l1", "--false", "n = 3 is a counterexample", "--yes")
    assert r.code == 0 and "is now: refuted" in r.out


def test_sign_with_note_only(mh, goal_project):
    mh("sign", "l1", "--note", "read it twice", "--yes")
    assert "read it twice" in evidence.load(goal_project)["l1"][0].body


def test_sign_overrides_an_agents_gap(mh, goal_project):
    record_review(goal_project, "l1", "gap")
    assert "is now: reviewed" in mh("sign", "l1", "--yes").out


def test_sign_unknown_statement_exits_2(mh, goal_project):
    r = mh("sign", "zzz", "--yes")
    assert r.code == 2 and "There is no statement" in r.err and evidence.load(goal_project) == {}


def test_sign_binds_to_the_present_text(mh, goal_project):
    mh("sign", "l1", "--yes")
    lemma(goal_project, "l1", statement="Claim one, changed.", title="Claim one")
    assert [n["status"] for n in json.loads(mh("status", "--json").out)["nodes"] if n["id"] == "l1"] == ["claimed"]


def test_sign_false_with_an_empty_reason_does_not_sign_pass(mh, goal_project):
    mh("sign", "l1", "--false", "", "--yes")
    recs = evidence.load(goal_project).get("l1", [])
    assert not recs or recs[0].verdict != "pass"


# --- problem --------------------------------------------------------------------------------------------------------------------------------------------------
def test_problem_show_before_and_after_acceptance(mh, project):
    r = mh("problem", "show")
    assert r.code == 0 and "not accepted yet" in r.out
    project.problem_path.write_text(PROBLEM_TEXT)
    mh("problem", "accept")
    assert "(as accepted)" in mh("problem", "show").out


def test_problem_accept_first_time_freezes_without_a_journal_entry(mh, project):
    project.problem_path.write_text(PROBLEM_TEXT)
    r = mh("problem", "accept")
    assert r.code == 0 and "The question is accepted" in r.out
    project = projmod.load(project.root)
    assert project.problem_frozen() == project.problem_hash() and len(project.problem_frozen()) == 64
    assert journal.load(project) == []
    assert 'sha256 = "' + project.problem_hash() + '"' in (project.root / "mh.toml").read_text()


def test_problem_accept_when_unchanged_says_nothing_to_do(mh, accepted):
    assert "Nothing to do" in mh("problem", "accept").out and journal.load(accepted) == []


def test_problem_accept_when_changed_needs_a_reason(mh, accepted):
    frozen = accepted.problem_frozen()
    accepted.problem_path.write_text(PROBLEM_TEXT + "\nA new paragraph.\n")
    r = mh("problem", "accept")
    assert r.code == 2 and "Say why" in r.err
    assert "CHANGED since it was accepted" in mh("problem", "show").out
    assert "sha256 = \"" + frozen + "\"" in (accepted.root / "mh.toml").read_text() and journal.load(accepted) == []


def test_problem_accept_with_a_reason_writes_a_journal_entry_and_refreezes(mh, accepted):
    accepted.problem_path.write_text(PROBLEM_TEXT + "\nA new paragraph.\n")
    r = mh("problem", "accept", "--reason", "The mathematician narrowed it to square grids.")
    assert r.code == 0 and "change is in the journal" in r.out
    (entry,) = journal.load(accepted)
    assert entry.kind == "decision" and "Test Person" in entry.title and "square grids" in entry.body
    assert mh("check").code == 0 and "as accepted" in mh("problem", "show").out


def test_problem_accept_of_an_empty_file_is_refused(mh, project):
    project.problem_path.write_text("  \n")
    r = mh("problem", "accept")
    assert r.code == 2 and "PROBLEM.md is empty" in r.err


def test_problem_accept_keeps_the_rest_of_mh_toml_as_it_is(mh, project):
    project.problem_path.write_text(PROBLEM_TEXT)
    before = (project.root / "mh.toml").read_text()
    mh("problem", "accept")
    after = (project.root / "mh.toml").read_text()
    assert after.replace(project.problem_hash(), "") == before and "# The fingerprint of PROBLEM.md" in after


# --- log, ask, answer, search ----------------------------------------------------------------------------------------------------------------------------------------
def test_log_adds_a_note_and_prints_its_path(mh, project):
    r = mh("log", "Found that the spectrum is symmetric")
    assert r.code == 0 and r.out.startswith("journal/") and "found-that-the-spectrum-is-symmetric" in r.out
    assert journal.load(project)[0].kind == "note"


def test_log_dead_end_needs_a_reason(mh, project):
    r = mh("log", "--dead-end", "Direct computation")
    assert r.code == 2 and "--why" in r.err and journal.load(project) == []


def test_log_dead_end_with_reason_and_reopen_condition(mh, project):
    r = mh("log", "--dead-end", "Direct computation", "--why", "needs n^6", "--reopen-if", "a faster solver appears", "--node", "l1, l2")
    assert r.code == 0
    e = journal.load(project)[0]
    assert e.kind == "dead-end" and e.meta["why"] == "needs n^6" and e.meta["reopen_if"] == "a faster solver appears" and e.nodes == ["l1", "l2"]


def test_log_decision_and_body_from_stdin(mh, project):
    mh("log", "--decision", "Only square grids", "--body", "-", stdin="Because the problem says so.\n")
    e = journal.load(project)[0]
    assert e.kind == "decision" and e.body.strip() == "Because the problem says so."


def test_log_lists_entries_and_dead_ends(mh, project):
    assert "The journal is empty." in mh("log").out
    mh("log", "A note")
    mh("log", "--dead-end", "A dead end", "--why", "it fails")
    out = mh("log").out
    assert "· A note" in out and "✗ A dead end — it fails" in out
    only = mh("log", "--dead-end").out
    assert "A dead end" in only and "A note" not in only
    assert mh("log", "--last", "1").out.count("\n") == 1


def test_ask_shows_under_needs_you_and_answer_closes_it(mh, project):
    r = mh("ask", "Is the boundary periodic?", "--context", "It changes the spectrum.", "--node", "l1")
    assert r.code == 0 and "Asked." in r.out
    (q,) = journal.load(project)
    assert q.open and q.nodes == ["l1"] and "It changes the spectrum." in q.body
    r = mh("answer", q.id, "No, Dirichlet.")
    assert r.code == 0 and "Answered: Is the boundary periodic?" in r.out
    assert "needs you" not in mh("status").out and "No, Dirichlet." in mh("brief").out


def test_answer_by_a_unique_part_of_the_id(mh, project):
    mh("ask", "Is the boundary periodic?")
    assert mh("answer", "boundary", "No.").code == 0


def test_answer_of_an_unknown_question_lists_the_open_ones(mh, project):
    mh("ask", "Is the boundary periodic?")
    r = mh("answer", "nope", "x")
    assert r.code == 2 and "No question `nope`" in r.err and "is-the-boundary-periodic" in r.err


def test_answer_with_nothing_open_says_so(mh, project):
    r = mh("answer", "nope", "x")
    assert r.code == 2 and "None is open." in r.err


def test_answer_does_not_work_on_a_note(mh, project):
    mh("log", "A note")
    assert mh("answer", "a-note", "x").code == 2


def test_search_finds_statements_journal_and_notes_ranked_by_hits(mh, goal_project):
    mh("log", "Chebyshev polynomials give the spectrum")
    (goal_project.root / "notes" / "scratch.txt").write_text("chebyshev chebyshev chebyshev\n")
    r = mh("search", "Chebyshev")
    assert r.code == 0 and "notes/scratch.txt" in r.out and "journal/" in r.out
    assert r.out.index("notes/scratch.txt") < r.out.index("journal/")


def test_search_requires_all_words(mh, goal_project):
    assert mh("search", "claim", "two").code == 0
    assert mh("search", "claim", "zebra").code == 1


def test_search_miss_exits_1_with_a_message(mh, goal_project):
    r = mh("search", "zebra")
    assert r.code == 1 and "Nothing in the blueprint" in r.out


def test_search_ignores_checks_and_other_folders(mh, goal_project):
    record_review(goal_project, "l1")
    assert mh("search", "Attempts").code == 1


# --- verify ----------------------------------------------------------------------------------------------------------------------------------------------------
def test_verify_with_nothing_to_do(mh, goal_project):
    r = mh("verify")
    assert r.code == 0 and "Nothing to verify" in r.out


def test_verify_a_passing_computation_on_the_route(mh, accepted):
    computation(accepted, "main", title="The check")
    r = mh("verify")
    assert r.code == 0 and "[1/1] The check [main]:" in r.out and "at most 600 s" in r.out
    assert "run  pass" in r.out and "1 passed, 0 failed." in r.out
    assert "Nothing to verify on the route to the goal." in mh("verify").out  # it has a passing machine check now


def test_verify_a_failing_computation_exits_1(mh, accepted):
    computation(accepted, "main", code="raise SystemExit(2)\n")
    r = mh("verify")
    assert r.code == 1 and "run  fail" in r.out and "exit code 2" in r.out and "0 passed, 1 failed." in r.out


def test_verify_by_id_reruns_even_with_a_valid_check(mh, accepted):
    computation(accepted, "main")
    mh("verify", "main")
    assert mh("verify", "main").code == 0 and len(evidence.load(accepted)["main"]) == 2


def test_verify_default_checks_only_the_route_and_hints_at_the_rest(mh, accepted):
    computation(accepted, "main")
    write_node(accepted, "main", "theorem", body="Main [[on]].\n\n## Proof\nBy [[on]].")
    computation(accepted, "on")
    computation(accepted, "off1")
    computation(accepted, "off2")
    r = mh("verify")
    assert "[1/1]" in r.out and "[on]" in r.out and "off1" not in r.out
    assert "2 statement(s) off the route to the goal" in r.out and "mh verify --everything" in r.out
    assert set(evidence.load(accepted)) == {"on"}


def test_verify_everything_covers_the_pending_checks_everywhere_but_not_passing_ones(mh, accepted):
    computation(accepted, "main")
    computation(accepted, "off1")
    mh("verify", "off1")
    computation(accepted, "off2")
    r = mh("verify", "--everything")
    assert "[1/2]" in r.out and "off2" in r.out and "[main]" in r.out and "off1" not in r.out and "2 passed, 0 failed." in r.out
    assert "off the route" not in r.out


def test_verify_all_reruns_everything_everywhere(mh, accepted):
    computation(accepted, "main")
    computation(accepted, "off1")
    mh("verify", "--everything")
    r = mh("verify", "--all")
    assert "2 passed, 0 failed." in r.out and len(evidence.load(accepted)["main"]) == 2 and len(evidence.load(accepted)["off1"]) == 2


def test_verify_nothing_pending_but_off_route_pending_says_so(mh, accepted):
    write_node(accepted, "main", "definition", body="Done.")
    computation(accepted, "off1")
    r = mh("verify")
    assert r.code == 0 and "Nothing to verify on the route to the goal." in r.out and "1 statement(s) off the route" in r.out


def test_verify_a_check_that_could_not_run_is_not_recorded_and_is_not_a_pass(mh, accepted):
    write_node(accepted, "main", "computation", body="S.", check="no-such-program-xyz", bounds="n<3")
    r = mh("verify")
    assert r.code == 1 and "run  not run" in r.out and "0 passed, 0 failed, 1 could not be run here (nothing recorded for those)." in r.out
    assert "Not complete: 1 check(s) could not be run. This is not a pass." in r.out
    assert evidence.load(accepted) == {}


def test_verify_mixed_results_end_with_exit_code_1(mh, accepted):
    write_node(accepted, "main", "theorem", body="Main [[a]] [[b]] [[c]].\n\n## Proof\nBy those.")
    computation(accepted, "a")
    computation(accepted, "b", code="raise SystemExit(1)\n")
    write_node(accepted, "c", "computation", body="S.", check="no-such-program-xyz", bounds="n<3")
    r = mh("verify")
    assert r.code == 1 and "1 passed, 1 failed, 1 could not be run here" in r.out and set(evidence.load(accepted)) == {"a", "b"}


def test_verify_unknown_id_exits_2(mh, accepted):
    assert mh("verify", "nope").code == 2


def test_verify_statement_without_lean_or_computation_exits_2(mh, goal_project):
    r = mh("verify", "l1")
    assert r.code == 2 and "names no Lean declaration" in r.err


def test_verify_makes_a_computation_verified_after_review(mh, accepted, report_file):
    computation(accepted, "main")
    mh("verify")
    mh("review", "main", "--verdict", "pass", "--report", str(report_file))
    assert json.loads(mh("status", "--json", "--all").out)["nodes"][0]["status"] == "verified"


def test_verify_after_a_failure_runs_it_again_not_nothing_to_do(mh, accepted):
    computation(accepted, "main", code="raise SystemExit(1)\n")
    mh("verify")
    r = mh("verify")
    assert r.code == 1 and "run  fail" in r.out


def test_verify_ctrl_c_says_what_is_recorded(mh, accepted, monkeypatch):
    from mathharness import verify as v

    computation(accepted, "main")

    def boom(*a, **k):
        raise KeyboardInterrupt

    monkeypatch.setattr(v, "run_check", boom)
    r = mh("verify")
    assert "Stopped. What was checked so far is recorded." in r.out and "0 passed, 0 failed." in r.out
    assert r.code == 1 and "Not complete: 1 statement(s) were not finished. This is not a pass." in r.out


def test_verify_with_a_bad_timeout_header_falls_back_to_the_default(mh, accepted):
    computation(accepted, "main", timeout="soon")
    assert mh("verify").code == 0


# --- doctor, upgrade, version ---------------------------------------------------------------------------------------------------------------------------------------------
def test_doctor_in_a_project(mh, project):
    r = mh("doctor")
    assert r.code == 0 and "python" in r.out and "git" in r.out and f"project {project.name}" in r.out and "record consistent" in r.out


def test_doctor_reports_errors_in_the_record(mh, project):
    (project.blueprint_dir / "bad.md").write_text("---\nkind: lemma\nstatus: x\n---\nS\n")
    r = mh("doctor")
    assert r.code == 1 and "1 error(s)" in r.out


def test_doctor_notes_a_missing_pre_commit_hook(mh, project):
    (project.root / ".git/hooks/pre-commit").unlink()
    assert "no pre-commit hook" in mh("doctor").out


def test_doctor_outside_a_project_points_to_init(mh, tmp_path, monkeypatch):
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    r = mh("doctor")
    assert "not inside a project" in r.out and "mh init" in r.out


def test_upgrade_registers_the_lean_tools_when_asked(mh, project):
    assert mh("upgrade").code == 0 and not (project.root / ".mcp.json").exists()
    r = mh("upgrade", "--lean-tools")
    assert r.code == 0 and "lean-lsp-mcp" in r.out
    assert "lean-lsp" in json.loads((project.root / ".mcp.json").read_text())["mcpServers"]


def test_upgrade_refreshes_agent_files_and_is_then_quiet(mh, project):
    (project.root / "AGENTS.md").write_text("old instructions")
    r = mh("upgrade")
    assert r.code == 0 and "updated AGENTS.md" in r.out and f"mathharness {__version__}" in r.out
    assert "updated" not in mh("upgrade").out


def test_version_flag(mh, capsys):
    r = mh("--version")
    assert r.code == 0 and __version__ in r.out


# --- outside a project, and -C ------------------------------------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("argv", [["status"], ["brief"], ["next"], ["check"], ["show", "x"], ["packet", "x"], ["verify"], ["log"],
                                  ["ask", "q"], ["search", "x"], ["problem", "show"], ["run"], ["sign", "x"]])
def test_commands_outside_a_project_exit_2_and_name_mh_init(mh, tmp_path, monkeypatch, argv):
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    r = mh(*argv)
    assert r.code == 2 and "mh init" in r.err and "is not inside a mathharness project" in r.err


def test_no_command_outside_a_project_prints_help(mh, tmp_path, monkeypatch):
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    r = mh()
    assert r.code == 0 and "usage: mh" in r.out


def test_dash_c_works_in_another_project_folder(mh, goal_project, tmp_path, monkeypatch):
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    r = mh("-C", str(goal_project.root), "status")
    assert r.code == 0 and "Main result" in r.out
    assert mh("-C", str(goal_project.root / "blueprint"), "check").code == 0  # a subfolder finds its project


def test_dash_c_to_a_folder_that_is_no_project_exits_2(mh, tmp_path):
    (tmp_path / "plain").mkdir()
    assert mh("-C", str(tmp_path / "plain"), "status").code == 2


def test_commands_work_from_a_subfolder_of_the_project(mh, goal_project, monkeypatch):
    monkeypatch.chdir(goal_project.root / "blueprint")
    assert mh("status").code == 0


# --- MH_HEADLESS --------------------------------------------------------------------------------------------------------------------------------------------------------------------
@pytest.fixture
def headless(monkeypatch):
    monkeypatch.setenv("MH_HEADLESS", "1")


def test_headless_refuses_sign(mh, goal_project, headless):
    r = mh("sign", "l1", "--yes")
    assert r.code == 2 and "mathematician's to do" in r.err and evidence.load(goal_project) == {}


def test_headless_refuses_answer(mh, project, headless, monkeypatch):
    monkeypatch.delenv("MH_HEADLESS")
    mh("ask", "Question?")
    monkeypatch.setenv("MH_HEADLESS", "1")
    r = mh("answer", "question", "x")
    assert r.code == 2 and journal.load(project)[0].open


def test_headless_refuses_problem_accept(mh, project, headless):
    project.problem_path.write_text(PROBLEM_TEXT)
    r = mh("problem", "accept")
    assert r.code == 2 and project.problem_frozen() == ""


def test_headless_still_allows_problem_show_and_status(mh, project, headless):
    assert mh("problem", "show").code == 0 and mh("status").code == 0


def test_headless_refuses_a_review_signed_by_a_human(mh, goal_project, headless, report_file):
    r = mh("review", "l1", "--verdict", "pass", "--by", "human:alice", "--report", str(report_file))
    assert r.code == 2 and evidence.load(goal_project) == {}


def test_headless_allows_an_agents_review_ask_and_log(mh, goal_project, headless, report_file):
    assert mh("review", "l1", "--verdict", "pass", "--by", "agent", "--report", str(report_file)).code == 0
    assert mh("ask", "q?").code == 0 and mh("log", "n").code == 0


def test_headless_empty_value_does_not_count_as_headless(mh, goal_project, monkeypatch):
    monkeypatch.setenv("MH_HEADLESS", "")
    assert mh("sign", "l1", "--yes").code == 0


# --- robustness (found by testing) ------------------------------------------------------------------------------------------------------------------------------------------------------
def test_a_broken_mh_toml_gives_a_message_not_a_traceback(mh, project):
    (project.root / "mh.toml").write_text('name = "p\n[broken')
    assert mh("status").code == 2


def test_a_broken_statement_file_does_not_break_status(mh, goal_project):
    (goal_project.blueprint_dir / "bad.md").write_text("---\nkind: lemma\nnot a pair\n---\nS\n")
    assert mh("status", "--all").code == 0 and mh("check").code == 1
