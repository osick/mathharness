import json

import pytest

from conftest import (
    add_fake_host,
    blueprint,
    computation,
    good_report,
    lean_node,
    ledger,
    lemma,
    make_lean_project,
    record_review,
    write_node,
    write_toml_section,
)
from mathharness import evidence, review


def packet(project, node_id):
    led = ledger(project)
    return review.packet(project, led, led.bp[node_id])


@pytest.fixture
def two_level(accepted):
    write_node(accepted, "dep", "lemma", title="The dependency", body="DEPSTATEMENT holds.\n\n## Proof\nDEPPROOF secret reasoning.\n\n## Notes\nDEPNOTES")
    write_node(accepted, "x", "lemma", title="The one under review",
               body="XSTATEMENT uses [[dep]].\n\n## Proof\nXPROOF by [[dep]].\n\n## Notes\nXNOTES author remarks")
    return accepted


# --- packet --------------------------------------------------------------------------------------------------------------------
def test_packet_has_the_statement_the_proof_and_the_problem(two_level):
    p = packet(two_level, "x")
    assert "XSTATEMENT" in p and "XPROOF" in p
    assert "What are the eigenvalues of the grid graph?" in p
    assert "The one under review" in p and "`x`" in p


def test_packet_names_a_new_file_for_the_report_and_the_one_command_that_records_it(two_level, monkeypatch):
    monkeypatch.setattr(review, "stamp", lambda: "20300301T100000Z")
    p = packet(two_level, "x")
    assert "to a new file, `notes/review/x-20300301T100000Z.md`" in p and "here-document" in p
    assert "    mh review x --verdict <pass|gap|false> --by <your name or role> --report notes/review/x-20300301T100000Z.md" in p


def test_packet_shows_dependency_statements_but_not_their_proofs(two_level):
    p = packet(two_level, "x")
    assert "DEPSTATEMENT" in p
    assert "DEPPROOF" not in p


def test_packet_does_not_show_notes_of_the_statement_or_its_dependencies(two_level):
    p = packet(two_level, "x")
    assert "XNOTES" not in p and "DEPNOTES" not in p


def test_packet_says_how_solid_a_dependency_is(two_level):
    assert "not solid yet" in packet(two_level, "x")
    record_review(two_level, "dep")
    assert "not solid yet" not in packet(two_level, "x")


def test_packet_without_dependencies_says_it_stands_alone(accepted):
    lemma(accepted, "solo")
    assert "Nothing: it stands on its own." in packet(accepted, "solo")


def test_packet_marks_a_dependency_missing_from_the_blueprint(accepted):
    write_node(accepted, "x", body="S [[ghost]].\n\n## Proof\nP.")
    assert "(not in the blueprint)" in packet(accepted, "x")


def test_packet_includes_source_and_bounds_of_cited_and_bounded_dependencies(accepted):
    write_node(accepted, "c", "cited", body="A cited theorem.", source="R. Hartshorne, Algebraic Geometry (1977), p. 13")
    write_node(accepted, "b", "computation", body="Holds up to 9.", check="python x.py", bounds="n at most 9")
    write_node(accepted, "x", body="S [[c]] [[b]].\n\n## Proof\nP.")
    p = packet(accepted, "x")
    assert "Source: R. Hartshorne" in p and "Bounds: n at most 9" in p


def test_packet_for_cited_statement_asks_for_a_comparison_and_shows_the_source(accepted):
    write_node(accepted, "c", "cited", body="A cited theorem.", source="Somebody, A Book (2001), Theorem 4")
    p = packet(accepted, "c")
    assert "cited from the literature" in p and "Somebody, A Book (2001), Theorem 4" in p
    assert "(no proof in words" not in p


def test_packet_for_a_computation_shows_command_and_bounds_and_asks_to_read_the_script(accepted):
    computation(accepted, "c")
    p = packet(accepted, "c")
    assert "rests on a computation" in p and "Command: `" in p and "Bounds: n up to 10" in p
    assert "no proof in words" in p


def test_packet_for_lean_statement_asks_to_read_back_the_lean_statement(accepted):
    make_lean_project(accepted)
    lean_node(accepted, "t", ["Lattice.thm"])
    p = packet(accepted, "t")
    assert "read ONLY the Lean statement" in p and "No Lean check of the present text is recorded yet" in p
    assert "`Lattice.thm`" in p


def test_packet_shows_the_lean_statement_once_it_was_checked(accepted):
    make_lean_project(accepted)
    lean_node(accepted, "t", ["Lattice.thm"])
    bp = blueprint(accepted)
    from mathharness.verify import machine_basis

    body = "**Passed**\n\n## What Lean checked\n```lean\n@Lattice.thm : forall n, n + 0 = n\n```"
    evidence.write(accepted, "t", "lean", "pass", bp.seal("t"), "mh verify", body, basis=machine_basis(accepted, bp["t"]), signature="h1")
    p = packet(accepted, "t")
    assert "@Lattice.thm : forall n, n + 0 = n" in p and "No Lean check" not in p


def test_packet_without_lean_or_computation_has_neither_extra(two_level):
    p = packet(two_level, "x")
    assert "rests on a computation" not in p and "This statement is proved in Lean" not in p


def test_packet_tells_the_reviewer_how_to_report(two_level):
    p = packet(two_level, "x")
    assert "mh review x --verdict" in p and "## Attempts to break it" in p
    assert "at least 2 genuinely different attempts" in p


def test_packet_respects_min_attempts_from_the_config(two_level):
    project = write_toml_section(two_level, "[review]\nmin_attempts = 4")
    assert "at least 4 genuinely different attempts" in packet(project, "x")


def test_packet_cuts_a_very_long_problem(two_level):
    two_level.problem_path.write_text("# P\n\n" + "A long line of the question.\n" * 400)
    assert "(… the rest is in PROBLEM.md)" in packet(two_level, "x")


# --- lint_report -----------------------------------------------------------------------------------------------------------------
def lint(project, report, verdict="pass"):
    return review.lint_report(project, verdict, report)


def test_good_report_passes_lint(project):
    assert lint(project, good_report()) == []


def test_good_gap_and_false_reports_pass_lint(project):
    assert lint(project, good_report(), "gap") == [] and lint(project, good_report(), "false") == []


def test_report_without_attempts_section_is_rejected(project):
    report = good_report().replace("## Attempts to break it", "## Things I did")
    assert any("no section `## Attempts to break it`" in p for p in lint(project, report))


def test_report_with_too_few_attempts_is_rejected(project):
    report = "## Attempts to break it\n- only one attempt, with an outcome that is described at some length here\n\n" + "x" * 500
    assert any("lists 1 attempt(s)" in p for p in lint(project, report))


def test_report_with_no_bullets_at_all_is_rejected(project):
    report = "## Attempts to break it\nI thought about it hard.\n\n## Verdict\npass\n" + "x" * 500
    assert any("lists 0 attempt(s)" in p for p in lint(project, report))


@pytest.mark.parametrize("bullets", [
    "1. first attempt and its outcome\n2. second attempt and its outcome",
    "1) first attempt and its outcome\n2) second attempt and its outcome",
    "* first attempt and its outcome\n* second attempt and its outcome",
    "- first attempt and its outcome\n- second attempt and its outcome",
])
def test_every_bullet_style_counts(project, bullets):
    report = f"## Attempts to break it\n{bullets}\n\n## Verdict\npass\n" + "x" * 500
    assert lint(project, report) == []


def test_attempts_heading_is_case_insensitive(project):
    report = good_report().replace("## Attempts to break it", "## ATTEMPTS TO BREAK IT")
    assert lint(project, report) == []


def test_bullets_after_the_attempts_section_do_not_count(project):
    report = ("## Attempts to break it\n- one attempt\n\n## The proof, step by step\n- step a\n- step b\n- step c\n\n"
              "## Verdict\npass\n") + "x" * 400
    assert any("lists 1 attempt(s)" in p for p in lint(project, report))


def test_min_attempts_from_the_config_is_enforced(project):
    project = write_toml_section(project, "[review]\nmin_attempts = 4")
    assert any("at least 4" in p for p in lint(project, good_report()))


def test_short_report_is_rejected(project):
    report = "## Attempts to break it\n- a\n- b\n## Verdict\npass"
    assert any("too short" in p for p in lint(project, report))


@pytest.mark.parametrize("verdict", ["gap", "false"])
def test_gap_or_false_needs_a_verdict_section(project, verdict):
    report = good_report().replace("## Verdict", "## Conclusion")
    assert any("needs a `## Verdict` section" in p for p in lint(project, report, verdict))


def test_pass_does_not_need_a_verdict_section(project):
    report = good_report().replace("## Verdict", "## Conclusion")
    assert lint(project, report, "pass") == []


def test_several_problems_are_all_reported(project):
    assert len(lint(project, "nothing", "gap")) == 3


def test_sub_bullets_of_one_attempt_are_not_separate_attempts(project):
    report = ("## Attempts to break it\n- one attempt, described here in some detail\n  - sub point a of it\n  - sub point b of it\n\n"
              "## Verdict\npass\n") + "x" * 400
    assert lint(project, report) != []


# --- record -----------------------------------------------------------------------------------------------------------------------
def test_record_binds_the_review_to_the_present_seal(two_level):
    led = ledger(two_level)
    path = review.record(two_level, led, led.bp["x"], "pass", "agent-a", good_report(), model="m1")
    rec = evidence.load(two_level)["x"][0]
    assert rec.path == path and rec.seal == led.bp.seal("x")
    assert (rec.kind, rec.verdict, rec.by, rec.get("model")) == ("review", "pass", "agent-a", "m1")
    assert rec.get("statement") == led.bp["x"].statement_hash


def test_record_after_an_edit_binds_to_the_new_seal(two_level):
    old = blueprint(two_level).seal("x")
    lemma(two_level, "x", proof="Rewritten proof.")
    record_review(two_level, "x")
    rec = evidence.load(two_level)["x"][0]
    assert rec.seal == blueprint(two_level).seal("x") != old


def test_record_rejects_unknown_verdicts(two_level):
    led = ledger(two_level)
    with pytest.raises(ValueError):
        review.record(two_level, led, led.bp["x"], "maybe", "a", good_report())


def test_record_keeps_the_report_as_the_body(two_level):
    record_review(two_level, "x")
    assert "## Attempts to break it" in evidence.load(two_level)["x"][0].body


def test_record_carries_the_lean_signature_of_the_present_machine_check(accepted):
    make_lean_project(accepted)
    lean_node(accepted, "t", ["Lattice.thm"])
    bp = blueprint(accepted)
    from mathharness.verify import machine_basis

    body = "## What Lean checked\n```lean\n@Lattice.thm : True\n```"
    evidence.write(accepted, "t", "lean", "pass", bp.seal("t"), "mh verify", body, basis=machine_basis(accepted, bp["t"]), signature="abc123")
    record_review(accepted, "t")
    assert [r for r in evidence.load(accepted)["t"] if r.kind == "review"][0].get("signature") == "abc123"


def test_record_without_a_lean_check_carries_no_signature(accepted):
    lean_node(accepted, "t")
    record_review(accepted, "t")
    assert evidence.load(accepted)["t"][0].get("signature") == ""


def test_two_records_in_one_second_do_not_overwrite_each_other(two_level):
    a = record_review(two_level, "x")
    b = record_review(two_level, "x", "gap")
    assert a != b and a.exists() and b.exists()


# --- external reviewer through a fake agent -----------------------------------------------------------------------------------------
def test_external_review_reads_the_verdict_line_and_gives_a_blind_prompt(two_level, fake_agent, monkeypatch, tmp_path):
    project = add_fake_host(two_level, fake_agent)
    log = tmp_path / "agent.log"
    monkeypatch.setenv("FAKE_LOG", str(log))
    monkeypatch.setenv("FAKE_RESULT", good_report() + "\nVERDICT: gap\n")
    led = ledger(project)
    verdict, report, _ = review.external(project, led, led.bp["x"], "fake")
    assert verdict == "gap" and "Attempts to break it" in report
    prompt = json.loads(log.read_text().splitlines()[0])["prompt"]
    assert "XSTATEMENT" in prompt and "DEPPROOF" not in prompt
    assert "mh review x --verdict" not in prompt and "VERDICT: pass" in prompt


def test_external_review_takes_the_last_verdict_line(two_level, fake_agent, monkeypatch):
    project = add_fake_host(two_level, fake_agent)
    monkeypatch.setenv("FAKE_RESULT", "VERDICT: pass\nlater thoughts\n**VERDICT: false**")
    led = ledger(project)
    assert review.external(project, led, led.bp["x"], "fake")[0] == "false"


def test_external_review_without_a_verdict_line_is_an_error(two_level, fake_agent, monkeypatch):
    project = add_fake_host(two_level, fake_agent)
    monkeypatch.setenv("FAKE_RESULT", "I think it is fine.")
    led = ledger(project)
    with pytest.raises(RuntimeError, match="no `VERDICT:` line"):
        review.external(project, led, led.bp["x"], "fake")
