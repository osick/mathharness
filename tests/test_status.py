import pytest

from conftest import (
    blueprint,
    computation,
    lean_node,
    lean_record,
    ledger,
    lemma,
    record_review,
    review_with_signature,
    run_record,
    sign,
    status_of,
    write_node,
)
from mathharness import evidence
from mathharness.status import Ledger
from mathharness.verify import run_check


def st(project, node_id):
    return ledger(project).states[node_id]


def use_goals(project, *goals):
    project.config["goal"] = list(goals)


# --- the plain statuses ------------------------------------------------------------------------------------------
def test_definition_is_a_solid_definition(project):
    write_node(project, "d", "definition", body="A graph is ...")
    assert (st(project, "d").status, st(project, "d").solid) == ("definition", True)


def test_cited_with_source_but_not_compared_is_on_record_and_carries_nothing(project):
    write_node(project, "c", "cited", body="Theorem.", source="A. Author, Book (1999), p. 3")
    state = st(project, "c")
    assert (state.status, state.solid) == ("cited", False)
    assert "nobody has compared it with its source yet" in state.notes


def test_cited_is_solid_once_a_referee_compared_it_with_its_source(project):
    write_node(project, "c", "cited", body="Theorem.", source="A. Author, Book (1999), p. 3")
    record_review(project, "c")
    state = st(project, "c")
    assert (state.status, state.solid) == ("cited", True) and "compared with its source by" in state.notes[0]


def test_cited_is_solid_once_the_mathematician_signed_it(project):
    write_node(project, "c", "cited", body="Theorem.", source="A. Author, Book (1999), p. 3")
    sign(project, "c")
    assert st(project, "c").solid and "signed by alice" in st(project, "c").notes[0]


def test_cited_that_the_source_does_not_say_is_a_gap(project):
    write_node(project, "c", "cited", body="Theorem.", source="A. Author, Book (1999), p. 3")
    record_review(project, "c", verdict="gap")
    assert (st(project, "c").status, st(project, "c").solid) == ("gap", False)


def test_changing_the_source_line_voids_the_comparison(project):
    write_node(project, "c", "cited", body="Theorem.", source="A. Author, Book (1999), p. 3")
    record_review(project, "c")
    write_node(project, "c", "cited", body="Theorem.", source="A. Author, Book (1999), p. 4")
    assert not st(project, "c").solid


def test_replacing_the_stored_copy_of_a_source_voids_the_comparison(project):
    (project.root / "refs").mkdir(exist_ok=True)
    (project.root / "refs/book.md").write_text("Theorem 3. Everything is so.\n")
    write_node(project, "c", "cited", body="Theorem.", source="A. Author, Book (1999), Theorem 3", ref="refs/book.md")
    record_review(project, "c")
    assert st(project, "c").solid
    (project.root / "refs/book.md").write_text("Theorem 3. Almost everything is so.\n")
    assert not st(project, "c").solid


def test_an_uncompared_citation_on_the_route_is_next_for_comparison(project):
    write_node(project, "c", "cited", body="Theorem.", source="A. Author, Book (1999), p. 3")
    write_node(project, "main", "theorem", body="M.\n\n## Proof\nBy [[c]].")
    record_review(project, "main")
    steps = Ledger(project).next_steps()
    assert ("review", "c", "compare it with its source") in steps and not st(project, "main").solid


def test_cited_without_source_is_open_and_says_why(project):
    write_node(project, "c", "cited", body="Theorem.")
    s = st(project, "c")
    assert s.status == "open" and not s.solid and "source" in s.notes[0]


def test_cited_passed_by_review_notes_the_comparison(project):
    write_node(project, "c", "cited", body="Theorem.", source="Book p. 3")
    record_review(project, "c")
    s = st(project, "c")
    assert s.status == "cited" and "compared" in s.notes[0]


def test_cited_with_a_gap_review_is_a_gap(project):
    write_node(project, "c", "cited", body="Theorem.", source="Book p. 3")
    record_review(project, "c", "gap")
    assert (st(project, "c").status, st(project, "c").solid) == ("gap", False)


def test_cited_review_of_old_source_does_not_count(project):
    write_node(project, "c", "cited", body="Theorem.", source="Book p. 3")
    record_review(project, "c", "gap")
    write_node(project, "c", "cited", body="Theorem.", source="Book p. 4")
    assert status_of(project, "c") == "cited"


def test_lemma_without_proof_is_open(project):
    lemma(project, "a", proof="")
    assert st(project, "a").status == "open"


def test_lemma_with_only_a_plan_is_open(project):
    write_node(project, "a", body="S.\n\n## Plan\nFirst this, then that.")
    assert st(project, "a").status == "open"


def test_conjecture_is_open_even_if_reviewed(project):
    write_node(project, "j", "conjecture", body="Maybe true.")
    assert (st(project, "j").status, st(project, "j").solid) == ("open", False)


def test_conjecture_with_a_proof_stays_open_and_says_how_to_have_it_checked(project):
    write_node(project, "j", "conjecture", body="Maybe.\n\n## Proof\nHere is one.")
    s = st(project, "j")
    assert s.status == "open" and "lemma or a theorem" in s.notes[0]


def test_unknown_kind_and_missing_kind_are_open_with_a_note(project):
    write_node(project, "z", "poem", body="S.")
    (project.blueprint_dir / "nokind.md").write_text("No header here.\n")
    assert st(project, "z").status == "open" and "unknown kind" in st(project, "z").notes[0]
    assert st(project, "nokind").status == "open" and "kind" in st(project, "nokind").notes[0]


def test_broken_header_is_open_with_the_parse_error(project):
    (project.blueprint_dir / "bad.md").write_text("---\nkind: lemma\nnot a pair\n---\nS\n")
    assert st(project, "bad").status == "open" and "line 3" in st(project, "bad").notes[0]


def test_lemma_with_proof_is_claimed(project):
    lemma(project, "a")
    assert (st(project, "a").status, st(project, "a").solid) == ("claimed", False)


def test_passed_review_makes_it_reviewed_and_solid(project):
    lemma(project, "a")
    record_review(project, "a")
    s = st(project, "a")
    assert (s.status, s.solid) == ("reviewed", True)


def test_gap_review_makes_it_a_gap(project):
    lemma(project, "a")
    record_review(project, "a", "gap")
    s = st(project, "a")
    assert (s.status, s.solid) == ("gap", False) and "a review found a hole" in s.notes[-1]


def test_review_of_an_older_text_does_not_count(project):
    lemma(project, "a")
    record_review(project, "a")
    lemma(project, "a", proof="A different proof.")
    s = st(project, "a")
    assert s.status == "claimed" and "changed since its last review" in s.notes


def test_review_of_an_older_gap_does_not_count_either(project):
    lemma(project, "a")
    record_review(project, "a", "gap")
    lemma(project, "a", proof="A repaired proof.")
    assert status_of(project, "a") == "claimed"


def test_title_and_notes_edits_keep_the_review(project):
    lemma(project, "a")
    record_review(project, "a")
    write_node(project, "a", title="A new title", body="Every x is y.\n\n## Proof\nObvious, by induction.\n\n## Notes\nnew note")
    assert status_of(project, "a") == "reviewed"


def test_gap_on_present_text_is_not_overridden_by_a_later_agent_pass(project):
    lemma(project, "a")
    record_review(project, "a", "gap", by="agent-a")
    record_review(project, "a", "pass", by="agent-b")
    assert status_of(project, "a") == "gap"


def test_agent_pass_then_agent_gap_is_a_gap(project):
    lemma(project, "a")
    record_review(project, "a", "pass")
    record_review(project, "a", "gap", by="agent-b")
    assert status_of(project, "a") == "gap"


def test_gap_is_overridden_by_a_human_signature(project):
    lemma(project, "a")
    record_review(project, "a", "gap")
    sign(project, "a", "pass")
    s = st(project, "a")
    assert s.status == "reviewed" and s.signed is not None


def test_gap_is_overridden_by_a_review_by_human(project):
    lemma(project, "a")
    record_review(project, "a", "gap")
    record_review(project, "a", "pass", by="human:alice")
    assert status_of(project, "a") == "reviewed"


def test_human_gap_beats_a_later_agent_pass(project):
    lemma(project, "a")
    sign(project, "a", "gap")
    record_review(project, "a", "pass")
    assert status_of(project, "a") == "gap"


def test_later_human_word_replaces_an_earlier_human_word(project):
    lemma(project, "a")
    sign(project, "a", "gap")
    sign(project, "a", "pass")
    assert status_of(project, "a") == "reviewed"


def test_human_signature_of_an_older_text_does_not_count(project):
    lemma(project, "a")
    sign(project, "a", "pass")
    lemma(project, "a", proof="changed")
    assert status_of(project, "a") == "claimed"


# --- refuted -----------------------------------------------------------------------------------------------------
def test_false_verdict_refutes(project):
    lemma(project, "a")
    record_review(project, "a", "false")
    s = st(project, "a")
    assert (s.status, s.solid) == ("refuted", False) and "agent-a" in s.notes[0]


def test_refuted_survives_a_new_proof_while_the_statement_is_unchanged(project):
    lemma(project, "a")
    record_review(project, "a", "false")
    lemma(project, "a", proof="A cleverer, different proof of the same false statement.")
    assert status_of(project, "a") == "refuted"


def test_refuted_survives_title_and_notes_edits(project):
    lemma(project, "a")
    record_review(project, "a", "false")
    write_node(project, "a", title="Renamed", body="Every x is y.\n\n## Proof\nObvious, by induction.\n\n## Notes\nn")
    assert status_of(project, "a") == "refuted"


def test_refuted_lifts_when_the_statement_changes(project):
    lemma(project, "a")
    record_review(project, "a", "false")
    lemma(project, "a", statement="Every x is y, if x > 0.")
    s = st(project, "a")
    assert s.status == "claimed" and "changed since its last review" in s.notes


def test_refuted_lifts_when_the_statement_changes_only_by_kind(project):
    lemma(project, "a")
    record_review(project, "a", "false")
    write_node(project, "a", "theorem", body="Every x is y.\n\n## Proof\nObvious, by induction.")
    assert status_of(project, "a") == "claimed"


def test_agent_pass_after_false_does_not_lift_the_refutation(project):
    lemma(project, "a")
    record_review(project, "a", "false")
    record_review(project, "a", "pass", by="agent-b")
    assert status_of(project, "a") == "refuted"


def test_human_pass_on_the_same_statement_after_false_lifts_the_refutation(project):
    lemma(project, "a")
    record_review(project, "a", "false")
    sign(project, "a", "pass")
    assert status_of(project, "a") == "reviewed"


def test_human_false_refutes_a_conjecture(project):
    write_node(project, "j", "conjecture", body="All graphs are planar.")
    sign(project, "j", "false")
    assert status_of(project, "j") == "refuted"


def test_refuted_also_when_the_dependency_changed(project):
    """The seal moved (a used statement changed) but the statement itself did not: still false."""
    write_node(project, "d", body="D.")
    write_node(project, "a", body="Every x is y, using [[d]].\n\n## Proof\nP.")
    record_review(project, "a", "false")
    write_node(project, "d", body="D, changed.")
    assert status_of(project, "a") == "refuted"


# --- machine checks ------------------------------------------------------------------------------------------------
def test_computation_without_run_is_claimed_with_a_note_to_verify(project):
    computation(project, "c")
    s = st(project, "c")
    assert s.status == "claimed" and "mh verify c" in s.notes[0]


def test_computation_run_pass_alone_is_still_claimed(project):
    computation(project, "c")
    run_check(project, blueprint(project), blueprint(project)["c"])
    s = st(project, "c")
    assert s.status == "claimed" and "no independent review" in s.notes[-1]


def test_computation_run_pass_and_review_pass_is_verified_by_rerun(project):
    computation(project, "c")
    run_check(project, blueprint(project), blueprint(project)["c"])
    record_review(project, "c")
    s = st(project, "c")
    assert (s.status, s.how, s.solid) == ("verified", "re-run", True)


def test_computation_review_without_run_is_only_reviewed(project):
    computation(project, "c")
    record_review(project, "c")
    assert status_of(project, "c") == "reviewed"


def test_failing_computation_is_a_gap(project):
    computation(project, "c", code="raise SystemExit(1)\n")
    run_check(project, blueprint(project), blueprint(project)["c"])
    record_review(project, "c")
    s = st(project, "c")
    assert s.status == "gap" and "computation fails" in s.notes[-1]


def test_stale_machine_basis_after_editing_the_script(project):
    computation(project, "c")
    run_check(project, blueprint(project), blueprint(project)["c"])
    record_review(project, "c")
    assert status_of(project, "c") == "verified"
    (project.root / "code" / "c.py").write_text("print('something else')\n")
    s = st(project, "c")
    assert s.machine is None and s.status != "verified"
    assert any("changed since it was last checked" in n for n in s.notes)


def test_stale_basis_makes_verify_the_next_step(project):
    computation(project, "c")
    run_check(project, blueprint(project), blueprint(project)["c"])
    (project.root / "code" / "c.py").write_text("print(2)\n")
    use_goals(project, "c")
    assert ledger(project).next_steps()[0][:2] == ("verify", "c")


def test_machine_record_of_an_older_seal_is_ignored(project):
    computation(project, "c")
    run_check(project, blueprint(project), blueprint(project)["c"])
    write_node(project, "c", "computation", body="A changed claim.", check=blueprint(project)["c"].check, bounds="n up to 10")
    s = st(project, "c")
    assert s.machine is None and "not machine-checked yet" in s.notes[0]


def test_lean_pass_with_matching_signature_is_verified(project):
    lean_node(project, "t")
    review_with_signature(project, "t", "sig-1")  # reviewer saw the Lean statement
    lean_record(project, "t", signature="sig-1")
    s = st(project, "t")
    assert (s.status, s.how, s.solid) == ("verified", "Lean", True)


def test_lean_pass_with_different_signature_is_only_reviewed(project):
    lean_node(project, "t")
    review_with_signature(project, "t", "sig-OLD")
    lean_record(project, "t", signature="sig-1")
    s = st(project, "t")
    assert s.status == "reviewed" and any("has not compared" in n for n in s.notes)


def test_lean_pass_with_review_made_before_the_lean_check_is_only_reviewed(project):
    lean_node(project, "t")
    record_review(project, "t")  # no Lean record yet: the review carries no signature
    lean_record(project, "t", signature="sig-1")
    assert status_of(project, "t") == "reviewed"


def test_lean_pass_with_human_signature_is_verified_without_matching(project):
    lean_node(project, "t")
    lean_record(project, "t", signature="sig-1")
    sign(project, "t", "pass")
    assert status_of(project, "t") == "verified"


def test_lean_fail_is_a_gap_even_when_reviewed(project):
    lean_node(project, "t")
    record_review(project, "t")
    lean_record(project, "t", verdict="fail")
    s = st(project, "t")
    assert s.status == "gap" and "Lean build fails" in s.notes[-1]


def test_lean_pass_without_review_is_claimed(project):
    lean_node(project, "t")
    lean_record(project, "t")
    assert status_of(project, "t") == "claimed"


def test_lean_node_with_no_machine_check_asks_for_verify(project):
    lean_node(project, "t")
    assert "mh verify t" in st(project, "t").notes[0]


def test_machine_record_with_wrong_basis_does_not_count(project):
    lean_node(project, "t")
    bp = blueprint(project)
    evidence.write(project, "t", "lean", "pass", bp.seal("t"), "mh verify", "x", basis="lean:somethingelse", signature="s")
    s = st(project, "t")
    assert s.machine is None and any("changed since it was last checked" in n for n in s.notes)


def test_a_failing_run_check_is_not_hidden_by_a_later_pass_of_the_other_machine_check(project):
    """A node with both `lean:` and `check:`: both machine checks have to pass."""
    write_node(project, "t", "theorem", body="S.", lean="A.b", check="python3 code/x.py", bounds="n<3")
    lean_record(project, "t", verdict="fail")
    run_record(project, "t", "pass")
    record_review(project, "t")
    assert status_of(project, "t") == "gap"



# --- solid propagation ---------------------------------------------------------------------------------------------
def test_reviewed_on_an_unreviewed_dependency_is_not_solid(project):
    lemma(project, "base")
    write_node(project, "top", body="S [[base]].\n\n## Proof\nBy [[base]].")
    record_review(project, "top")
    s = st(project, "top")
    assert s.status == "reviewed" and not s.solid and s.weak == ["base"]


def test_becomes_solid_when_the_dependency_is_reviewed(project):
    lemma(project, "base")
    write_node(project, "top", body="S [[base]].\n\n## Proof\nBy [[base]].")
    record_review(project, "top")
    record_review(project, "base")
    assert st(project, "top").solid


def test_cited_and_definitions_do_not_weaken(project):
    write_node(project, "d", "definition", body="D.")
    write_node(project, "c", "cited", body="C.", source="Book p. 1")
    record_review(project, "c")  # compared with its source
    write_node(project, "top", body="S [[d]] [[c]].\n\n## Proof\nBy [[c]].")
    record_review(project, "top")
    assert st(project, "top").solid


def test_solidity_propagates_through_a_chain(project):
    lemma(project, "a")
    write_node(project, "b", body="B.\n\n## Proof\nBy [[a]].")
    write_node(project, "c", body="C.\n\n## Proof\nBy [[b]].")
    for n in "abc":
        record_review(project, n)
    assert all(st(project, n).solid for n in "abc")
    lemma(project, "a", statement="Changed statement.")
    assert not st(project, "a").solid and not st(project, "b").solid and not st(project, "c").solid


def test_definition_that_uses_an_unchecked_statement_is_not_solid(project):
    lemma(project, "a", proof="")
    write_node(project, "d", "definition", body="D built on [[a]].")
    assert st(project, "d").status == "definition" and not st(project, "d").solid


def test_missing_dependency_blocks_solidity(project):
    write_node(project, "x", body="S [[ghost]].\n\n## Proof\nP.")
    record_review(project, "x")
    assert status_of(project, "x") == "reviewed" and not st(project, "x").solid


def test_cycle_members_are_never_solid(project):
    write_node(project, "a", body="A [[b]].\n\n## Proof\nP.")
    write_node(project, "b", body="B [[a]].\n\n## Proof\nP.")
    record_review(project, "a")
    record_review(project, "b")
    assert not st(project, "a").solid and not st(project, "b").solid


def test_changing_a_dependency_statement_voids_the_review_of_its_user(project):
    write_node(project, "dep", body="D.")
    write_node(project, "x", body="X [[dep]].\n\n## Proof\nP [[dep]].")
    record_review(project, "x")
    write_node(project, "dep", body="D, but different.")
    assert status_of(project, "x") == "claimed"


def test_changing_a_dependency_proof_keeps_the_review_of_its_user(project):
    write_node(project, "dep", body="D.\n\n## Proof\none")
    write_node(project, "x", body="X [[dep]].\n\n## Proof\nP [[dep]].")
    record_review(project, "x")
    write_node(project, "dep", body="D.\n\n## Proof\ntwo")
    assert status_of(project, "x") == "reviewed"


# --- progress, goals, route --------------------------------------------------------------------------------------------
def build_route(project):
    write_node(project, "d", "definition", body="D.")
    lemma(project, "l1", statement="L1 [[d]].")
    lemma(project, "l2", statement="L2.")
    write_node(project, "main", "theorem", body="Main.\n\n## Proof\nBy [[l1]] and [[l2]].")
    lemma(project, "aside", statement="Not needed.")


def test_progress_counts_solid_statements_on_the_route(project):
    build_route(project)
    assert ledger(project).progress() == (1, 4)  # only the definition
    record_review(project, "l1")
    assert ledger(project).progress() == (2, 4)


def test_off_route_lists_what_the_goal_does_not_rest_on(project):
    build_route(project)
    assert ledger(project).off_route() == ["aside"]


def test_goal_reached_needs_the_goal_and_everything_below_solid(project):
    build_route(project)
    for n in ("l1", "l2"):
        record_review(project, n)
    assert not ledger(project).goal_reached()
    record_review(project, "main")
    assert ledger(project).goal_reached()


def test_goal_not_reached_when_the_goal_is_reviewed_but_a_lemma_is_not(project):
    build_route(project)
    record_review(project, "l1")
    record_review(project, "main")
    assert status_of(project, "main") == "reviewed" and not ledger(project).goal_reached()


def test_goal_reached_with_several_goals_when_any_one_is_solid(project):
    write_node(project, "main", "theorem", body="Main, not proved.")
    write_node(project, "alt", "definition", body="An alternative answer.")
    use_goals(project, "main", "alt")
    assert ledger(project).goal_reached()


def test_goal_not_reached_when_no_goal_exists(project):
    assert not ledger(project).goal_reached() and ledger(project).progress() == (0, 0)


def test_goal_not_reached_when_goal_statement_missing_but_others_solid(project):
    write_node(project, "other", "definition", body="D.")
    assert not ledger(project).goal_reached()


# --- next steps --------------------------------------------------------------------------------------------------
def actions(project):
    return [(a, n) for a, n, _ in ledger(project).next_steps()]


def test_next_without_a_goal_file_says_plan(project):
    steps = ledger(project).next_steps()
    assert len(steps) == 1 and steps[0][0] == "plan" and "blueprint/main.md" in steps[0][2]


def test_next_without_a_goal_file_names_the_configured_goal(project):
    use_goals(project, "answer")
    assert "blueprint/answer.md" in ledger(project).next_steps()[0][2]


def test_next_goal_without_a_route_says_plan_on_the_goal(project):
    write_node(project, "main", "theorem", body="Main.")
    assert actions(project) == [("plan", "main")]


def test_next_goal_with_a_plan_rests_on_open_statements_first(project):
    write_node(project, "main", "theorem", body="Main.\n\n## Plan\nUse [[a]] and [[b]].")
    lemma(project, "a", proof="")
    lemma(project, "b", proof="")
    assert actions(project) == [("prove", "a"), ("prove", "b"), ("prove", "main")]
    assert "not solid yet" in ledger(project).next_steps()[-1][2]


def test_next_orders_fix_before_verify_before_review_before_prove(project):
    write_node(project, "main", "theorem", body="Main.\n\n## Plan\nUse [[o]] [[r]] [[v]] [[g]].")
    lemma(project, "o", proof="")
    lemma(project, "r")
    computation(project, "v")
    lemma(project, "g")
    record_review(project, "g", "gap")
    assert actions(project) == [("fix", "g"), ("verify", "v"), ("review", "r"), ("prove", "o"), ("prove", "main")]


def test_next_after_a_review_of_a_lean_proof_with_a_different_signature(project):
    lean_node(project, "t")
    use_goals(project, "t")
    review_with_signature(project, "t", "other")
    lean_record(project, "t", signature="sig-1")
    steps = ledger(project).next_steps()
    assert steps[0][:2] == ("review", "t") and "Lean statement" in steps[0][2]


def test_next_verify_comes_before_review_for_a_claimed_computation(project):
    computation(project, "main")
    assert actions(project) == [("verify", "main")]
    run_record(project, "main")
    assert actions(project) == [("review", "main")]


def test_next_reviewed_computation_without_run_wants_verify(project):
    computation(project, "main")
    record_review(project, "main")
    assert actions(project) == [("verify", "main")]


def test_next_refuted_but_still_used_says_reroute_first(project):
    write_node(project, "main", "theorem", body="Main.\n\n## Plan\nUse [[bad]] and [[todo]].")
    lemma(project, "bad")
    record_review(project, "bad", "false")
    lemma(project, "todo", proof="")
    acts = actions(project)
    assert acts[0] == ("reroute", "bad") and ("prove", "todo") in acts


def test_next_refuted_and_not_used_is_not_listed(project):
    write_node(project, "main", "theorem", body="Main.\n\n## Plan\nUse [[todo]].")
    lemma(project, "todo", proof="")
    lemma(project, "bad")
    record_review(project, "bad", "false")
    assert ("reroute", "bad") not in actions(project)


def test_next_only_lists_the_route_not_off_route_statements(project):
    write_node(project, "main", "theorem", body="Main.\n\n## Plan\nUse [[a]].")
    lemma(project, "a", proof="")
    lemma(project, "aside")
    assert ("review", "aside") not in actions(project)


def test_next_open_conjecture_on_the_route_says_prove_refute_or_route_around(project):
    write_node(project, "main", "theorem", body="Main.\n\n## Proof\nBy [[j]].")
    write_node(project, "j", "conjecture", body="Maybe.")
    acts = {(a, n): why for a, n, why in ledger(project).next_steps()}
    assert "route around" in acts[("prove", "j")]


def test_next_is_empty_when_the_goal_is_solid(project):
    write_node(project, "main", "definition", body="D.")
    assert ledger(project).next_steps() == []


def test_next_a_reviewed_statement_on_a_weak_dependency_is_not_itself_a_step(project):
    lemma(project, "base")
    write_node(project, "main", "theorem", body="M [[base]].\n\n## Proof\nBy [[base]].")
    record_review(project, "main")
    assert actions(project) == [("review", "base")]


def test_next_when_the_goal_itself_is_refuted_says_something(project):
    lemma(project, "main")
    record_review(project, "main", "false")
    assert actions(project) != []


# --- ordering of same-second records (found by testing) ------------------------------------------------------------------
@pytest.fixture
def frozen_clock(monkeypatch):
    monkeypatch.setattr(evidence, "now", lambda: "2030-01-01T00:00:00Z")
    monkeypatch.setattr(evidence, "stamp", lambda: "20300101T000000Z")


def test_records_written_in_the_same_second_are_read_in_the_order_they_were_written(project, frozen_clock):
    lemma(project, "a")
    first = record_review(project, "a", "gap", by="human:alice")
    second = record_review(project, "a", "pass", by="human:alice")
    recs = evidence.load(project)["a"]
    assert [r.path for r in recs] == [first, second]
