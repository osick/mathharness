import pytest

from conftest import PROBLEM_TEXT, computation, lean_node, make_lean_project, record_review, write_node
from mathharness import check as checkmod
from mathharness.project import Project


def findings(project: Project):
    return checkmod.check(project)


def errors(project):
    return [f for f in findings(project) if f.level == "error"]


def warnings(project):
    return [f for f in findings(project) if f.level == "warning"]


def texts(items):
    return " | ".join(f"{f.where}: {f.text}" for f in items)


def has(items, *needles):
    return any(all(n in f"{f.where} {f.text}" for n in needles) for f in items)


@pytest.fixture
def clean(accepted):
    """An accepted question, a goal, a definition and a lemma that uses it: nothing to report."""
    write_node(accepted, "d", "definition", title="The grid", body="The grid graph.")
    write_node(accepted, "main", "theorem", title="Main", body="Main claim, over [[d]].\n\n## Proof\nBy [[l]].")
    write_node(accepted, "l", title="Lemma", body="Claim [[d]].\n\n## Proof\nEasy.")
    return accepted


def test_a_clean_project_has_no_findings(clean):
    assert findings(clean) == []


def test_clean_project_with_a_review_record_has_no_findings(clean):
    record_review(clean, "l")
    assert findings(clean) == []


# --- the question --------------------------------------------------------------------------------------------------
def test_missing_problem_file_is_an_error(clean):
    clean.problem_path.unlink()
    assert has(errors(clean), "PROBLEM.md", "missing")


def test_unaccepted_question_is_a_warning_not_an_error(project):
    f = findings(project)
    assert has(f, "not frozen") and not errors(project)


def test_changed_frozen_question_is_an_error(clean):
    clean.problem_path.write_text(PROBLEM_TEXT + "\nAnd also something else.\n")
    assert has(errors(clean), "PROBLEM.md", "changed since it was accepted")


def test_question_whitespace_changes_are_not_a_change(clean):
    clean.problem_path.write_text(PROBLEM_TEXT.replace("\n", "  \n") + "\n\n\n")
    assert findings(clean) == []


def test_goal_without_statement_is_a_warning(accepted):
    f = findings(accepted)
    assert has(f, "goal `main`", "no statement") and not errors(accepted)


# --- statements: errors ----------------------------------------------------------------------------------------------
def test_broken_header_is_an_error_with_the_line(clean):
    (clean.blueprint_dir / "bad.md").write_text("---\nkind: lemma\nnot a pair\n---\nS\n")
    assert has(errors(clean), "blueprint/bad.md", "line 3")


def test_bad_id_is_an_error(clean):
    write_node(clean, "Bad_Name", body="S.\n\n## Proof\nP.")
    assert has(errors(clean), "Bad_Name.md", "file name is its id")


@pytest.mark.parametrize("kind", ["", "poem", "Lemma"])
def test_kind_must_be_known(clean, kind):
    (clean.blueprint_dir / "k.md").write_text(f"---\ntitle: K\n{'kind: ' + kind if kind else ''}\n---\nS\n")
    assert has(errors(clean), "k.md", "`kind` must be one of")


def test_status_key_in_header_is_an_error(clean):
    write_node(clean, "l", title="Lemma", body="Claim [[d]].\n\n## Proof\nEasy.", status="reviewed")
    assert has(errors(clean), "l.md", "remove `status`")


def test_empty_statement_is_an_error(clean):
    write_node(clean, "e", body="## Proof\nonly a proof")
    assert has(errors(clean), "e.md", "statement is empty")


def test_use_of_a_missing_statement_is_an_error(clean):
    write_node(clean, "l", title="Lemma", body="Claim [[ghost]].\n\n## Proof\nEasy.")
    assert has(errors(clean), "l.md", "`ghost`", "not in the blueprint")


def test_header_uses_of_a_missing_statement_is_an_error(clean):
    write_node(clean, "l", title="Lemma", body="Claim.\n\n## Proof\nEasy.", uses=["ghost"])
    assert has(errors(clean), "`ghost`")


def test_plan_link_to_a_missing_statement_is_an_error_while_there_is_no_proof(clean):
    write_node(clean, "p", title="P", body="Claim.\n\n## Plan\nWill use [[ghost]].")
    assert has(errors(clean), "p.md", "`ghost`")


def test_plan_link_to_a_missing_statement_is_only_a_warning_once_there_is_a_proof(clean):
    write_node(clean, "p", title="P", body="Claim.\n\n## Plan\nOld idea [[ghost]].\n\n## Proof\nDone.")
    assert not has(errors(clean), "ghost") and has(warnings(clean), "ghost")


def test_notes_link_to_a_missing_statement_is_a_warning(clean):
    write_node(clean, "l", title="Lemma", body="Claim [[d]].\n\n## Proof\nEasy.\n\n## Notes\nSee [[ghost]].")
    assert has(warnings(clean), "l.md", "ghost") and not errors(clean)


def test_cited_without_source_is_an_error(clean):
    write_node(clean, "c", "cited", title="C", body="A theorem.")
    assert has(errors(clean), "c.md", "`source`")


def test_computation_needs_check_and_bounds(clean):
    write_node(clean, "c", "computation", title="C", body="Holds up to 5.")
    e = errors(clean)
    assert has(e, "c.md", "`check:`") and has(e, "c.md", "`bounds`")


def test_a_non_imported_computation_without_check_is_still_an_error(clean):
    write_node(clean, "c", "computation", title="C", body="Holds.\n\n## Proof\nBy hand.", bounds="n<3")
    assert has(errors(clean), "c.md", "`check:`")


def test_a_imported_computation_without_check_is_accepted(clean):
    write_node(clean, "c", "computation", title="C", body="Holds.\n\n## Proof\nBy an earlier computation.", bounds="n<3", imported=True)
    assert not has(errors(clean), "c.md")


def test_a_imported_computation_still_needs_its_bounds(clean):
    write_node(clean, "c", "computation", title="C", body="Holds.\n\n## Proof\nBy an earlier computation.", imported=True)
    assert has(errors(clean), "c.md", "`bounds`")


def test_computation_with_check_and_bounds_is_clean(clean):
    computation(clean, "c", title="C")
    assert findings(clean) == []


def test_circular_argument_is_an_error(clean):
    write_node(clean, "a", title="A", body="A [[b]].")
    write_node(clean, "b", title="B", body="B [[a]].")
    assert has(errors(clean), "circular argument")


# --- statements: warnings ------------------------------------------------------------------------------------------------
def test_unknown_header_key_is_a_warning(clean):
    write_node(clean, "l", title="Lemma", body="Claim [[d]].\n\n## Proof\nEasy.", colour="red")
    assert has(warnings(clean), "l.md", "unknown header key `colour`") and not errors(clean)


def test_known_keys_and_lean_module_do_not_warn(clean):
    write_node(clean, "l", title="Lemma", body="Claim [[d]].\n\n## Proof\nEasy.", author="x", tags=["a"], timeout=5,
               imported="L1", lean_module="Mod", expect="y")
    assert not has(warnings(clean), "unknown header key")


def test_missing_title_is_a_warning(clean):
    write_node(clean, "l", title=None, body="Claim [[d]].\n\n## Proof\nEasy.")
    assert has(warnings(clean), "l.md", "`title`") and not errors(clean)


@pytest.mark.parametrize("kind,extra", [("definition", {}), ("cited", {"source": "Book p. 1"})])
def test_proof_on_a_definition_or_cited_is_a_warning(clean, kind, extra):
    write_node(clean, "x", kind, title="X", body="S.\n\n## Proof\nignored", **extra)
    assert has(warnings(clean), "x.md", "no proof to check")


def test_proof_on_a_conjecture_is_not_flagged_by_check(clean):
    write_node(clean, "j", "conjecture", title="J", body="S.\n\n## Proof\nsomething")
    assert not has(findings(clean), "j.md")


def test_lean_declaration_without_lean_project_is_a_warning(clean):
    lean_node(clean, "t", title="T")
    assert has(warnings(clean), "t.md", "no Lean project")


def test_lean_declaration_with_lean_project_is_clean(clean):
    make_lean_project(clean)
    lean_node(clean, "t", title="T")
    assert not has(findings(clean), "t.md")


# --- check records -------------------------------------------------------------------------------------------------------------
def test_hand_written_junk_under_checks_is_an_error(clean):
    d = clean.checks_dir / "l"
    d.mkdir(parents=True)
    (d / "forged.md").write_text("I reviewed it and it is fine.\n")
    assert has(errors(clean), "checks/l/forged.md", "not a check record")


def test_record_with_an_unknown_kind_is_an_error(clean):
    d = clean.checks_dir / "l"
    d.mkdir(parents=True)
    (d / "x.md").write_text("---\nnode: l\nkind: vibes\nverdict: pass\nseal: abc\nat: 2030-01-01T00:00:00Z\n---\nfine\n")
    assert has(errors(clean), "x.md")


@pytest.mark.parametrize("drop", ["seal", "verdict", "at"])
def test_record_missing_a_field_is_an_error(clean, drop):
    meta = {"node": "l", "kind": "review", "verdict": "pass", "seal": "abc", "at": "2030-01-01T00:00:00Z"}
    del meta[drop]
    d = clean.checks_dir / "l"
    d.mkdir(parents=True)
    (d / "x.md").write_text("---\n" + "".join(f"{k}: {v}\n" for k, v in meta.items()) + "---\nfine\n")
    assert has(errors(clean), "x.md")


def test_record_with_a_broken_header_is_an_error(clean):
    d = clean.checks_dir / "l"
    d.mkdir(parents=True)
    (d / "x.md").write_text("---\nnot a pair\n---\n")
    assert has(errors(clean), "x.md")


def test_real_records_are_accepted(clean):
    record_review(clean, "l")
    assert not has(errors(clean), "checks/")


def test_record_of_a_removed_statement_is_a_warning(clean):
    record_review(clean, "l")
    (clean.blueprint_dir / "l.md").unlink()
    write_node(clean, "main", "theorem", title="Main", body="Main over [[d]].\n\n## Proof\nBy hand.")
    f = findings(clean)
    assert has(f, "checks/l/", "no longer in the blueprint") and not has(errors(clean), "checks/")


def test_non_markdown_files_under_checks_are_ignored(clean):
    d = clean.checks_dir / "l"
    d.mkdir(parents=True)
    (d / "notes.txt").write_text("junk")
    assert findings(clean) == []


def test_loose_markdown_directly_in_checks_is_not_read(clean):
    clean.checks_dir.mkdir()
    (clean.checks_dir / "loose.md").write_text("junk")
    assert findings(clean) == []


# --- found by testing --------------------------------------------------------------------------------------------------------------
def test_two_files_with_the_same_id_in_different_folders_are_reported(clean):
    write_node(clean, "x", title="X1", body="One.")
    sub = clean.blueprint_dir / "sub"
    sub.mkdir()
    (sub / "x.md").write_text("---\nkind: lemma\ntitle: X2\n---\nTwo.\n")
    assert has(findings(clean), "x")


def test_loading_a_project_does_not_share_default_dicts_with_other_projects(tmp_path):
    from mathharness import project as projmod

    for name in ("a", "b"):
        (tmp_path / name).mkdir()
        (tmp_path / name / "mh.toml").write_text(f'name = "{name}"\n')
    a = projmod.load(tmp_path / "a")
    try:
        a.config["problem"]["sha256"] = "abc"
        assert projmod.load(tmp_path / "b").problem_frozen() == ""
    finally:
        projmod.DEFAULTS["problem"]["sha256"] = ""  # undo the leak so that no other test sees it
