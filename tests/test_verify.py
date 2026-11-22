import json
import sys

import pytest

from conftest import (
    blueprint,
    computation,
    edit_toml,
    lean_node,
    ledger,
    make_lean_project,
    record_review,
    write_node,
    write_script,
)
from mathharness import evidence, verify
from mathharness.verify import command_inputs, lean_check, lean_module, machine_basis, run_check


def last_record(project, node_id):
    return evidence.load(project)[node_id][-1]


def run(project, node_id):
    bp = blueprint(project)
    path = run_check(project, bp, bp[node_id])
    return [r for r in evidence.load(project)[node_id] if r.path == path][0]


# --- command_inputs ---------------------------------------------------------------------------------------------------------------
def test_command_inputs_finds_the_files_the_command_names(project):
    write_script(project, "a.py", "print(1)\n")
    (project.root / "data.txt").write_text("x")
    got = command_inputs(project, f"{sys.executable} code/a.py data.txt --flag missing.txt")
    assert [p.name for p in got] == ["a.py", "data.txt"]


def test_command_inputs_ignores_files_outside_the_project(project, tmp_path):
    outside = tmp_path / "outside.py"
    outside.write_text("x")
    assert command_inputs(project, f"python {outside} ../outside.py") == []


def test_command_inputs_ignores_directories_and_missing_files(project):
    (project.root / "code").mkdir(exist_ok=True)
    assert command_inputs(project, "python code nothing.py") == []


def test_command_inputs_survives_unbalanced_quotes(project):
    write_script(project, "a.py", "print(1)\n")
    assert command_inputs(project, "python 'code/a.py") == []  # falls back to splitting on spaces; must not raise


def test_command_inputs_handles_quoted_paths(project):
    write_script(project, "a b.py", "print(1)\n")
    assert [p.name for p in command_inputs(project, "python 'code/a b.py'")] == ["a b.py"]


def test_machine_basis_changes_when_the_script_changes_and_not_otherwise(project):
    computation(project, "c")
    node = blueprint(project)["c"]
    b0 = machine_basis(project, node)
    assert machine_basis(project, node) == b0
    (project.root / "code" / "c.py").write_text("print('changed')\n")
    assert machine_basis(project, node) != b0


def test_machine_basis_is_empty_for_a_node_with_nothing_to_run(project):
    write_node(project, "l", body="S.\n\n## Proof\nP.")
    assert machine_basis(project, blueprint(project)["l"]) == ""


# --- a computation --------------------------------------------------------------------------------------------------------------------
def test_run_check_pass_is_recorded_with_basis_and_output(project):
    computation(project, "c", code="print('all good', 42)\n")
    rec = run(project, "c")
    assert (rec.kind, rec.verdict, rec.by) == ("run", "pass", "mh verify")
    assert rec.seal == blueprint(project).seal("c")
    assert rec.get("basis") == machine_basis(project, blueprint(project)["c"])
    assert "all good 42" in rec.body and "**Passed**" in rec.body and "Bounds: n up to 10" in rec.body
    assert rec.get("output")


def test_run_check_nonzero_exit_is_a_failure_with_stderr(project):
    computation(project, "c", code="import sys\nsys.stderr.write('boom\\n')\nsys.exit(3)\n")
    rec = run(project, "c")
    assert rec.verdict == "fail" and "exit code 3" in rec.body and "boom" in rec.body


def test_run_check_expect_found_passes(project):
    computation(project, "c", code="print('result: OK')\n", expect="result: OK")
    assert run(project, "c").verdict == "pass"


def test_run_check_expect_missing_fails_even_with_exit_zero(project):
    computation(project, "c", code="print('result: nope')\n", expect="result: OK")
    rec = run(project, "c")
    assert rec.verdict == "fail" and "does not contain the expected text" in rec.body


def test_run_check_expect_is_only_looked_for_in_stdout(project):
    computation(project, "c", code="import sys\nsys.stderr.write('MAGIC')\n", expect="MAGIC")
    assert run(project, "c").verdict == "fail"


def test_run_check_timeout_fails_quickly(project):
    import time

    computation(project, "c", code="import time\nprint('start', flush=True)\ntime.sleep(30)\n", timeout=1)
    t0 = time.time()
    rec = run(project, "c")
    assert time.time() - t0 < 10
    assert rec.verdict == "fail" and "did not finish within 1 s" in rec.body


def test_run_check_runs_in_the_project_root(project):
    computation(project, "c", code="import os\nprint(os.getcwd())\n")
    assert str(project.root) in run(project, "c").body


def could_not_run(project, node_id, func=None):
    bp = blueprint(project)
    with pytest.raises(verify.CouldNotRun) as e:
        (func or run_check)(project, bp, bp[node_id])
    assert evidence.load(project) == {}  # nothing is recorded for a check that could not be run
    return str(e.value)


def test_run_check_missing_script_is_named_even_at_the_end_of_a_long_path(project):
    # seen on macOS, where the paths of Python and of the temporary folder alone fill 200 characters
    deep = "code/" + "/".join(["a-folder-with-a-long-name"] * 8)
    write_node(project, "c", "computation", body="S.", check=f"{sys.executable} {deep}/missing_script.py", bounds="n<3")
    assert "missing_script.py" in could_not_run(project, "c")


@pytest.mark.parametrize("command", ["definitely-not-a-command-xyz", "exit 127", "exit 126", "python3 code/missing_script.py"])
def test_run_check_that_cannot_be_run_raises_and_records_nothing(project, command):
    write_node(project, "c", "computation", body="S.", check=command, bounds="n<3")
    assert could_not_run(project, "c")


def test_run_check_missing_script_message_names_the_cause(project):
    write_node(project, "c", "computation", body="S.", check=f"{sys.executable} code/missing_script.py", bounds="n<3")
    assert "could not be run here" in could_not_run(project, "c") and "missing_script.py" in could_not_run(project, "c")


def test_run_check_ordinary_failure_with_stderr_is_still_recorded(project):
    computation(project, "c", code="import sys\nsys.stderr.write('assertion failed: 3 != 4\\n')\nsys.exit(1)\n")
    rec = run(project, "c")
    assert rec.verdict == "fail" and "assertion failed" in rec.body


def test_run_check_a_script_that_reads_stdin_gets_eof_instead_of_hanging(project):
    import time

    write_node(project, "c", "computation", body="S.", bounds="n<3",
               check=f"{sys.executable} -c \"import sys; sys.stdin.read(); print('ok')\"", timeout=20)
    t0 = time.time()
    rec = run(project, "c")
    assert rec.verdict == "pass" and "ok" in rec.body and time.time() - t0 < 10


def test_run_check_long_output_is_cut_to_a_tail(project):
    computation(project, "c", code="for i in range(500):\n    print('line', i)\n")
    rec = run(project, "c")
    assert "line 499" in rec.body and "line 0\n" not in rec.body


def test_run_check_record_makes_the_status_verified_after_review(project):
    computation(project, "c")
    run(project, "c")
    record_review(project, "c")
    assert ledger(project).states["c"].status == "verified"


def test_run_check_with_a_non_numeric_timeout_does_not_crash(project):
    computation(project, "c", timeout="soon")
    run(project, "c")


def test_verify_returns_a_triple_per_check_and_none_for_one_that_could_not_run(project, fake_lake):
    make_lean_project(project)
    write_node(project, "t", "theorem", body="S.", lean="Lattice.thm", check="no-such-program-xyz", bounds="n<4")
    bp = blueprint(project)
    out = verify.verify(project, bp, bp["t"])
    assert [(k, p is None) for k, p, _ in out] == [("lean", False), ("run", True)]
    assert "could not be run" in out[1][2] and len(evidence.load(project)["t"]) == 1


def test_verify_runs_both_lean_and_computation_when_a_node_names_both(project, fake_lake):
    make_lean_project(project)
    cmd = write_script(project, "both.py", "print('ok')\n")
    write_node(project, "t", "theorem", body="S.", lean="Lattice.thm", check=cmd, bounds="n<4")
    bp = blueprint(project)
    paths = verify.verify(project, bp, bp["t"])
    assert [r.kind for r in evidence.load(project)["t"]] == ["lean", "run"] and len(paths) == 2


# --- Lean, with a fake lake --------------------------------------------------------------------------------------------------------------
@pytest.fixture
def lean(project, fake_lake):
    make_lean_project(project)
    lean_node(project, "t", ["Lattice.thm"])
    return project


def lean_run(project, node_id="t"):
    bp = blueprint(project)
    path = lean_check(project, bp, bp[node_id])
    return [r for r in evidence.load(project)[node_id] if r.path == path][0]


def lake_calls(tmp_path):
    f = tmp_path / "lake.log"
    return [json.loads(line) for line in f.read_text().splitlines()] if f.exists() else []


def test_lean_pass_records_axioms_and_the_statement(lean):
    rec = lean_run(lean)
    assert (rec.kind, rec.verdict) == ("lean", "pass")
    assert "**Passed**" in rec.body and "`Lattice.thm`: propext, Classical.choice" in rec.body
    assert "## What Lean checked" in rec.body and "Lattice.thm : ∀ (n : Nat), n + 0 = n" in rec.body
    assert rec.get("signature") and rec.get("toolchain") == "leanprover/lean4:v4.9.0"
    assert rec.get("basis") == machine_basis(lean, blueprint(lean)["t"])


def test_lean_pass_makes_a_reviewed_statement_verified_when_the_reviewer_read_the_signature(lean):
    lean_run(lean)
    record_review(lean, "t")  # takes the signature of the present Lean check
    s = ledger(lean).states["t"]
    assert (s.status, s.how) == ("verified", "Lean")


def test_lean_no_axioms_at_all_passes(lean, monkeypatch):
    monkeypatch.setenv("FAKE_LAKE_AXIOMS", json.dumps({"Lattice.thm": []}))
    rec = lean_run(lean)
    assert rec.verdict == "pass" and "`Lattice.thm`: none" in rec.body


def test_lean_sorry_fails(lean, monkeypatch):
    monkeypatch.setenv("FAKE_LAKE_AXIOMS", json.dumps({"Lattice.thm": ["propext", "sorryAx"]}))
    rec = lean_run(lean)
    assert rec.verdict == "fail" and "contains `sorry`" in rec.body


def test_lean_extra_axiom_fails_and_names_it(lean, monkeypatch):
    monkeypatch.setenv("FAKE_LAKE_AXIOMS", json.dumps({"Lattice.thm": ["propext", "MyAxiom.magic"]}))
    rec = lean_run(lean)
    assert rec.verdict == "fail" and "beyond the standard ones: MyAxiom.magic" in rec.body


def test_lean_extra_axiom_is_fine_when_the_config_allows_it(lean, monkeypatch):
    project = edit_toml(lean, '"Quot.sound"]', '"Quot.sound", "MyAxiom.magic"]')
    monkeypatch.setenv("FAKE_LAKE_AXIOMS", json.dumps({"Lattice.thm": ["MyAxiom.magic"]}))
    rec = lean_run(project)
    assert rec.verdict == "pass" and "only the standard axioms" not in rec.body
    assert "not the standard list: `Classical.choice`, `MyAxiom.magic`, `Quot.sound`, `propext`" in rec.body


def test_lean_check_under_another_axiom_list_does_not_count_for_this_one(lean, monkeypatch):
    lean_run(lean)
    record_review(lean, "t")
    assert ledger(lean).states["t"].status == "verified"
    wider = edit_toml(lean, '"Quot.sound"]', '"Quot.sound", "MyAxiom.magic"]')
    s = ledger(wider).states["t"]
    assert s.status == "reviewed" and any("changed since it was last checked" in n for n in s.notes)
    monkeypatch.setenv("FAKE_LAKE_AXIOMS", json.dumps({"Lattice.thm": ["MyAxiom.magic"]}))
    lean_run(wider)
    back = edit_toml(wider, ', "MyAxiom.magic"]', ']')     # tightened again: the permissive pass is void
    assert ledger(back).states["t"].status == "reviewed"


def test_the_standard_axiom_list_in_any_order_leaves_the_basis_as_it_was(lean):
    before = machine_basis(lean, blueprint(lean)["t"])
    other = edit_toml(lean, '["propext", "Classical.choice", "Quot.sound"]', '["Quot.sound", "propext", "Classical.choice"]')
    assert machine_basis(other, blueprint(other)["t"]) == before and "axioms:" not in before


def test_lean_axiom_list_wrapped_over_several_lines_is_parsed(lean, monkeypatch):
    monkeypatch.setenv("FAKE_LAKE_AXIOMS", json.dumps({"Lattice.thm": ["propext,\n  Classical.choice", "Quot.sound"]}))
    assert lean_run(lean).verdict == "pass"


def test_lean_build_failure_fails_and_keeps_the_log(lean, monkeypatch):
    monkeypatch.setenv("FAKE_LAKE_BUILD", "fail")
    rec = lean_run(lean)
    assert rec.verdict == "fail" and "`lake build Lattice` fails" in rec.body and "type mismatch" in rec.body


def test_lean_build_failure_does_not_reach_the_probe(lean, monkeypatch, tmp_path):
    monkeypatch.setenv("FAKE_LAKE_BUILD", "fail")
    lean_run(lean)
    assert not any("probe" in c for c in lake_calls(tmp_path))


def test_lean_elaboration_failure_fails(lean, monkeypatch):
    monkeypatch.setenv("FAKE_LAKE_LEAN", "fail")
    rec = lean_run(lean)
    assert rec.verdict == "fail" and "cannot find or elaborate" in rec.body


def test_lean_that_prints_no_axioms_for_a_declaration_fails(lean, monkeypatch):
    monkeypatch.setenv("FAKE_LAKE_AXIOMS", json.dumps({"Lattice.thm": "skip"}))
    rec = lean_run(lean)
    assert rec.verdict == "fail" and "printed no axioms for Lattice.thm" in rec.body


def test_lean_missing_module_file_could_not_run_and_does_not_build(project, fake_lake, tmp_path):
    make_lean_project(project)
    lean_node(project, "t", ["Nowhere.thm"])
    assert "no module of the Lean project holds `Nowhere.thm`" in could_not_run(project, "t", lean_check)
    assert lake_calls(tmp_path) == []


def test_lean_without_a_lean_project_could_not_run(project, fake_lake):
    lean_node(project, "t")
    assert "no Lean project" in could_not_run(project, "t", lean_check)


def test_lean_without_lake_on_the_path_could_not_run_with_install_hint(lean, monkeypatch, tmp_path):
    empty = tmp_path / "empty"
    empty.mkdir()
    monkeypatch.setenv("PATH", str(empty))
    assert "`lake` is not installed" in could_not_run(lean, "t", lean_check)


def test_lean_build_timeout_could_not_run(lean, monkeypatch):
    from conftest import edit_toml

    p = edit_toml(lean, 'dir = "lean"', 'dir = "lean"\nbuild_timeout = 1')
    monkeypatch.setenv("FAKE_LAKE_SLEEP", "5")
    assert "did not finish" in could_not_run(p, "t", lean_check)


def test_a_status_with_a_check_that_could_not_run_is_not_a_gap(project):
    write_node(project, "c", "computation", body="S.\n\n## Proof\nBy computation.", check="no-such-program-xyz", bounds="n<3")
    could_not_run(project, "c")
    record_review(project, "c")
    s = ledger(project).states["c"]
    assert s.status == "reviewed" and "not machine-checked yet" in " ".join(s.notes)


def test_lean_probe_file_is_removed_afterwards_and_was_there_during(lean, tmp_path):
    lean_run(lean)
    assert list(lean.lean_dir.glob(".mh-probe-*")) == []
    probes = [c for c in lake_calls(tmp_path) if "probe" in c]
    assert len(probes) == 1 and probes[0]["probe"] == ".mh-probe-t.lean"
    assert "import Lattice" in probes[0]["text"] and "#print axioms Lattice.thm" in probes[0]["text"]
    assert "#check @Lattice.thm" in probes[0]["text"]


def test_lean_probe_file_is_removed_after_a_failure_too(lean, monkeypatch):
    monkeypatch.setenv("FAKE_LAKE_LEAN", "fail")
    lean_run(lean)
    assert list(lean.lean_dir.glob(".mh-probe-*")) == []


def test_lean_runs_lake_in_the_lean_directory_and_builds_the_module(lean, tmp_path):
    lean_run(lean)
    calls = lake_calls(tmp_path)
    assert calls[0]["args"] == ["build", "Lattice"] and calls[0]["cwd"] == str(lean.lean_dir.resolve())
    assert calls[1]["args"][:2] == ["env", "lean"]


def test_lean_recorded_signature_is_a_hash_of_the_type_line(lean, monkeypatch):
    rec1 = lean_run(lean)
    monkeypatch.setenv("FAKE_LAKE_TYPES", json.dumps({"Lattice.thm": "forall (n : Nat), n = n"}))
    rec2 = lean_run(lean)
    assert rec1.get("signature") != rec2.get("signature") and "n = n" in rec2.body


def test_lean_two_declarations_get_their_own_axioms_and_signatures(project, fake_lake, monkeypatch):
    make_lean_project(project, ("Lattice", "Other.Deep"))
    lean_node(project, "t", ["Lattice.a", "Other.Deep.b"])
    monkeypatch.setenv("FAKE_LAKE_AXIOMS", json.dumps({"Lattice.a": [], "Other.Deep.b": ["propext"]}))
    monkeypatch.setenv("FAKE_LAKE_TYPES", json.dumps({"Lattice.a": "TYPE_A", "Other.Deep.b": "TYPE_B"}))
    rec = lean_run(project)
    assert rec.verdict == "pass"
    assert "`Lattice.a`: none" in rec.body and "`Other.Deep.b`: propext" in rec.body
    assert "Lattice.a : TYPE_A" in rec.body and "Other.Deep.b : TYPE_B" in rec.body
    sig_section = rec.body.split("## What Lean checked")[1]
    assert "TYPE_A" in sig_section and "TYPE_B" in sig_section and "depends on axioms" not in sig_section


# What a real `lake` showed (Lean 4.12, 4.33 and 4.35, with and without Mathlib) and the first fake did not.
def test_lean_declaration_with_a_prime_in_its_name_is_read(project, fake_lake):
    make_lean_project(project)
    lean_node(project, "t", ["Lattice.thm'"])
    rec = lean_run(project)
    assert rec.verdict == "pass" and "`Lattice.thm'`: propext, Classical.choice" in rec.body
    assert "Lattice.thm' : ∀ (n : Nat), n + 0 = n" in rec.body


def test_lean_declaration_with_a_prime_and_no_axioms_is_read(project, fake_lake, monkeypatch):
    make_lean_project(project)
    lean_node(project, "t", ["Lattice.thm'"])
    monkeypatch.setenv("FAKE_LAKE_AXIOMS", json.dumps({"Lattice.thm'": []}))
    rec = lean_run(project)
    assert rec.verdict == "pass" and "`Lattice.thm'`: none" in rec.body


def test_lean_the_statement_before_a_primed_declaration_does_not_take_its_axioms_line(project, fake_lake):
    make_lean_project(project)
    lean_node(project, "t", ["Lattice.a", "Lattice.b'"])
    rec = lean_run(project)
    assert rec.verdict == "pass"
    assert "depends on axioms" not in rec.body.split("## What Lean checked")[1]


def test_lean_declaration_named_with_spaces_is_read(project, fake_lake):
    make_lean_project(project)
    lean_node(project, "t", ["Lattice.«odd name»"])
    rec = lean_run(project)
    assert rec.verdict == "pass" and "Lattice.«odd name» : ∀" in rec.body


def test_lean_alias_is_read_under_the_name_the_statement_gives(project, fake_lake, monkeypatch):
    make_lean_project(project)
    lean_node(project, "t", ["Lattice.short"])
    monkeypatch.setenv("FAKE_LAKE_PRINTED", json.dumps({"Lattice.short": "Lattice.Inner.long"}))
    rec = lean_run(project)
    assert rec.verdict == "pass" and "`Lattice.short`: propext, Classical.choice" in rec.body
    assert "Lattice.Inner.long : ∀" in rec.body  # what Lean checked is shown as Lean printed it


def test_lean_alias_with_sorry_fails(project, fake_lake, monkeypatch):
    make_lean_project(project)
    lean_node(project, "t", ["Lattice.short"])
    monkeypatch.setenv("FAKE_LAKE_PRINTED", json.dumps({"Lattice.short": "Lattice.Inner.long"}))
    monkeypatch.setenv("FAKE_LAKE_AXIOMS", json.dumps({"Lattice.short": ["sorryAx"]}))
    rec = lean_run(project)
    assert rec.verdict == "fail" and "`Lattice.short` contains `sorry`" in rec.body


def test_lean_first_build_writes_the_manifest_and_the_record_still_counts(lean):
    assert not (lean.lean_dir / "lake-manifest.json").exists()
    rec = lean_run(lean)
    assert (lean.lean_dir / "lake-manifest.json").exists()  # `lake build` wrote it
    assert rec.get("basis") == machine_basis(lean, blueprint(lean)["t"])
    assert not any("changed since" in n for n in ledger(lean).states["t"].notes)


def test_lean_elaboration_failure_keeps_what_lean_said(lean, monkeypatch):
    monkeypatch.setenv("FAKE_LAKE_LEAN", "fail")
    rec = lean_run(lean)
    assert "Unknown constant" in rec.body


def test_lean_one_bad_declaration_among_two_fails_the_node(project, fake_lake, monkeypatch):
    make_lean_project(project)
    lean_node(project, "t", ["Lattice.a", "Lattice.b"])
    monkeypatch.setenv("FAKE_LAKE_AXIOMS", json.dumps({"Lattice.b": ["sorryAx"]}))
    rec = lean_run(project)
    assert rec.verdict == "fail" and "`Lattice.b` contains `sorry`" in rec.body


def test_lean_module_hint_in_the_header_wins(project, fake_lake, tmp_path):
    make_lean_project(project, ("Lattice", "Special"))
    lean_node(project, "t", ["Lattice.thm"], lean_module="Special")
    lean_run(project)
    assert lake_calls(tmp_path)[0]["args"] == ["build", "Special"]


@pytest.mark.parametrize("decl,expected", [
    ("Lattice.thm", "Lattice"),
    ("Lattice.Deep.thm", "Lattice"),
    ("A.B.thm", "A.B"),
    ("A.B.C.thm", "A.B"),
    ("Nope.thm", None),
    ("single", None),
])
def test_lean_module_is_the_longest_existing_prefix(project, decl, expected):
    make_lean_project(project, ("Lattice", "A.B"))
    assert lean_module(project, decl) == expected


def test_lean_module_hint_is_returned_as_is(project):
    assert lean_module(project, "X.y", "Whatever") == "Whatever"


def test_lean_toolchain_changes_the_machine_basis(project, fake_lake):
    make_lean_project(project)
    lean_node(project, "t")
    node = blueprint(project)["t"]
    b0 = machine_basis(project, node)
    (project.lean_dir / "lean-toolchain").write_text("leanprover/lean4:v4.10.0\n")
    assert machine_basis(project, node) != b0


def test_editing_a_lean_source_changes_the_machine_basis_within_one_process(project, fake_lake):
    make_lean_project(project)
    lean_node(project, "t")
    node = blueprint(project)["t"]
    b0 = machine_basis(project, node)
    (project.lean_dir / "Lattice.lean").write_text("theorem placeholder : True := trivial -- edited\n")
    assert machine_basis(project, node) != b0


def test_lean_record_goes_stale_when_a_lean_source_changes(project, fake_lake):
    make_lean_project(project)
    lean_node(project, "t")
    lean_run(project)
    record_review(project, "t")
    assert ledger(project).states["t"].status == "verified"
    (project.lean_dir / "Lattice.lean").write_text("theorem placeholder : True := trivial -- edited\n")
    s = ledger(project).states["t"]
    assert s.status != "verified" and s.machine is None


def test_lean_tree_ignores_the_probe_files_and_lake_directory(project, fake_lake):
    make_lean_project(project)
    node_t = lean_node(project, "t")
    node = blueprint(project)["t"]
    b0 = machine_basis(project, node)
    (project.lean_dir / ".mh-probe-t.lean").write_text("junk")
    (project.lean_dir / ".lake").mkdir()
    (project.lean_dir / ".lake" / "pkg.lean").write_text("junk")
    assert machine_basis(project, node) == b0 and node_t.exists()


# A definition's Lean form is what it says, not its type. Seen with a real project: the record of the definition
# of "solvable" read `Solvable : Nat → Prop`, and no referee of a lemma was shown what Lean's `Solvable` means.
GOOD = {"Lattice.Good": {"equations": ["∀ (n : Nat), Lattice.Good n = (2 ≤ n)"]}}


def definition_node(project, node_id="good", decl="Lattice.Good"):
    return write_node(project, node_id, "definition", title="Good numbers", body="A number is good if it is at least 2.",
                      lean=[decl])


def checked(rec) -> str:
    return rec.body.split("## What Lean checked")[1]


def test_lean_definition_records_what_it_says_not_only_its_type(project, fake_lake, monkeypatch):
    make_lean_project(project)
    definition_node(project)
    monkeypatch.setenv("FAKE_LAKE_DEFS", json.dumps(GOOD))
    monkeypatch.setenv("FAKE_LAKE_TYPES", json.dumps({"Lattice.Good": "Nat → Prop"}))
    rec = lean_run(project, "good")
    assert rec.verdict == "pass"
    assert "Lattice.Good : Nat → Prop" in checked(rec)
    assert "theorem Lattice.Good.eq_1 : ∀ (n : Nat), Lattice.Good n = (2 ≤ n)" in checked(rec)
    assert "backward_defeq" not in checked(rec) and "equations:" not in checked(rec)  # Lean's bookkeeping is left out


def test_lean_definition_without_equations_is_recorded_as_lean_prints_it(project, fake_lake, monkeypatch):
    make_lean_project(project)
    definition_node(project, "point", "Lattice.Pt")
    printed = "structure Lattice.Pt : Type\nnumber of parameters: 0\nfields:\n  Lattice.Pt.x : Nat"
    monkeypatch.setenv("FAKE_LAKE_DEFS", json.dumps({"Lattice.Pt": {"print": printed}}))
    rec = lean_run(project, "point")
    assert rec.verdict == "pass" and printed in checked(rec) and "does not have equations" not in checked(rec)


def test_lean_statement_shows_the_definitions_it_uses(project, fake_lake, monkeypatch):
    make_lean_project(project)
    definition_node(project)
    write_node(project, "t", "theorem", body="Every number above 5 is [[good]].", lean=["Lattice.thm"])
    monkeypatch.setenv("FAKE_LAKE_DEFS", json.dumps(GOOD))
    rec = lean_run(project)
    assert rec.verdict == "pass"
    own, _, used = checked(rec).partition("-- the definitions it uses")
    assert "Lattice.thm : ∀ (n : Nat), n + 0 = n" in own and "Lattice.Good n = (2 ≤ n)" in used
    assert "Axioms" in rec.body and "`Lattice.Good`" not in rec.body.split("## Axioms")[1].split("##")[0]


def test_lean_a_changed_definition_changes_what_was_checked_for_everything_that_uses_it(project, fake_lake, monkeypatch):
    make_lean_project(project)
    definition_node(project)
    write_node(project, "t", "theorem", body="Every number above 5 is [[good]].", lean=["Lattice.thm"])
    monkeypatch.setenv("FAKE_LAKE_DEFS", json.dumps(GOOD))
    before = lean_run(project)
    monkeypatch.setenv("FAKE_LAKE_DEFS", json.dumps({"Lattice.Good": {"equations": ["∀ (n : Nat), Lattice.Good n = (3 ≤ n)"]}}))
    after = lean_run(project)
    assert before.get("signature") != after.get("signature")  # so a referee's comparison of the old form no longer counts


def test_lean_only_definitions_are_shown_with_a_statement_not_the_lemmas_it_uses(project, fake_lake, tmp_path):
    make_lean_project(project)
    write_node(project, "plain", "definition", title="In words only", body="A notion with no Lean form.")
    lean_node(project, "l", ["Lattice.lem"])
    write_node(project, "t", "theorem", body="By [[l]] and [[plain]].", lean=["Lattice.thm"])
    rec = lean_run(project)
    assert rec.verdict == "pass" and "definitions it uses" not in rec.body and "Lattice.lem" not in rec.body
    probe = lake_calls(tmp_path)[-1]["text"]
    assert "#print Lattice.thm" not in probe and "#print equations" not in probe  # a theorem's proof term is never printed


def test_lean_a_definition_in_another_module_is_built_and_imported(project, fake_lake, tmp_path):
    make_lean_project(project, modules=("Lattice", "Basics.Defs"))
    definition_node(project, "good", "Basics.Defs.Good")
    write_node(project, "t", "theorem", body="Every number above 5 is [[good]].", lean=["Lattice.thm"])
    rec = lean_run(project)
    assert rec.verdict == "pass" and "-- the definitions it uses" in checked(rec)
    probe = lake_calls(tmp_path)[-1]["text"]
    assert "import Lattice" in probe and "import Basics.Defs" in probe and "#print equations Basics.Defs.Good" in probe


def test_lean_a_used_definition_that_no_module_holds_is_named_and_does_not_stop_the_check(project, fake_lake):
    make_lean_project(project)
    definition_node(project, "good", "Nowhere.Good")
    write_node(project, "t", "theorem", body="Every number above 5 is [[good]].", lean=["Lattice.thm"])
    rec = lean_run(project)
    assert rec.verdict == "pass"
    assert "-- `Nowhere.Good` (the definition `good`): no module of the Lean project holds it" in checked(rec)
