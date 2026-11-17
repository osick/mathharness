"""The seal is the fingerprint of exactly what a check covers."""

import pytest

from conftest import blueprint, write_node
from mathharness.blueprint import parse_node

STATEMENT = "For every $n$, $f(n) \\ge 0$."
PROOF = "By induction on $n$."


def make(project, statement=STATEMENT, proof=PROOF, notes="", **header):
    body = statement
    if proof is not None:
        body += f"\n\n## Proof\n{proof}"
    if notes:
        body += f"\n\n## Notes\n{notes}"
    write_node(project, "x", body=body, **header)
    return blueprint(project).seal("x")


@pytest.fixture
def base_seal(project):
    return make(project, author="A. Author")


def test_seal_is_stable_for_unchanged_text(project, base_seal):
    assert make(project, author="A. Author") == base_seal


def test_seal_ignores_trailing_whitespace(project, base_seal):
    assert make(project, statement=STATEMENT + "   ", proof=PROOF + " \t", author="A. Author") == base_seal


def test_seal_ignores_blank_line_runs_in_statement_and_proof(project):
    a = make(project, statement="Line one.\n\nLine two.", proof="P1\n\nP2")
    b = make(project, statement="Line one.\n\n\n\n\nLine two.", proof="P1\n\n\n\nP2")
    assert a == b


def test_seal_ignores_leading_and_trailing_blank_lines(project):
    a = make(project)
    b = make(project, statement="\n\n" + STATEMENT + "\n\n", proof="\n" + PROOF + "\n\n")
    assert a == b


def test_seal_ignores_crlf(project):
    a = make(project, statement="A.\nB.", proof="P.\nQ.")
    b = make(project, statement="A.\r\nB.", proof="P.\r\nQ.")
    assert a == b


def test_seal_ignores_title(project, base_seal):
    assert make(project, title="A different title", author="A. Author") == base_seal


def test_seal_ignores_leading_title_line(project, base_seal):
    write_node(project, "x", title=None, body=f"# Some title\n\n{STATEMENT}\n\n## Proof\n{PROOF}", author="A. Author")
    assert blueprint(project).seal("x") == base_seal


def test_seal_ignores_notes_section(project, base_seal):
    assert make(project, notes="what it does not show", author="A. Author") == base_seal


@pytest.mark.parametrize("header", [{"author": "Someone Else"}, {"tags": "[a, b]"}, {"timeout": 5}, {"imported": "L-3"}])
def test_seal_ignores_headers_that_are_not_content(project, base_seal, header):
    assert make(project, **{"author": "A. Author", **header}) == base_seal


def test_seal_ignores_a_plan_section_when_it_has_no_links(project, base_seal):
    write_node(project, "x", body=f"{STATEMENT}\n\n## Proof\n{PROOF}\n\n## Plan\nsomething", author="A. Author")
    assert blueprint(project).seal("x") == base_seal


def test_seal_changes_with_statement_text(project, base_seal):
    assert make(project, statement=STATEMENT.replace("\\ge", ">"), author="A. Author") != base_seal


def test_seal_changes_with_proof_text(project, base_seal):
    assert make(project, proof=PROOF + " Done.", author="A. Author") != base_seal


def test_seal_changes_when_proof_is_added(project):
    assert make(project, proof=None) != make(project)


@pytest.mark.parametrize("header", [
    {"lean": "A.b"}, {"check": "python x.py"}, {"expect": "OK"}, {"bounds": "n < 10"}, {"source": "Somebody 1999"}, {"kind": "theorem"},
])
def test_seal_changes_with_content_headers(project, base_seal, header):
    assert make(project, **{"author": "A. Author", **header}) != base_seal


def test_seal_changes_when_lean_declaration_changes(project):
    assert make(project, lean="A.b") != make(project, lean="A.c")


def test_seal_ignores_order_of_lean_declarations(project):
    assert make(project, lean=["A.b", "A.c"]) == make(project, lean=["A.c", "A.b"])


def test_seal_changes_when_check_command_changes(project):
    assert make(project, check="python a.py") != make(project, check="python b.py")


def test_seal_changes_when_expect_changes(project):
    assert make(project, check="python a.py", expect="x") != make(project, check="python a.py", expect="y")


def test_seal_changes_with_dependency_statement_but_not_dependency_proof(project):
    write_node(project, "dep", body="The dep statement.\n\n## Proof\nOriginal proof.")
    write_node(project, "x", body="Uses [[dep]].\n\n## Proof\nBecause [[dep]].")
    s0 = blueprint(project).seal("x")

    write_node(project, "dep", body="The dep statement.\n\n## Proof\nA completely different proof.")
    assert blueprint(project).seal("x") == s0, "only the dependency's proof changed"

    write_node(project, "dep", body="The dep statement, now stronger.\n\n## Proof\nOriginal proof.")
    assert blueprint(project).seal("x") != s0, "the dependency's statement changed"


@pytest.mark.parametrize("change", [{"kind": "theorem"}, {"source": "A. Author 2001"}, {"bounds": "n < 5"}])
def test_dependency_kind_source_and_bounds_are_part_of_its_statement_hash(project, change):
    write_node(project, "dep", body="The dep statement.")
    write_node(project, "x", body="Uses [[dep]].\n\n## Proof\nP.")
    s0 = blueprint(project).seal("x")
    write_node(project, "dep", body="The dep statement.", **change)
    assert blueprint(project).seal("x") != s0


def test_seal_follows_the_chain_only_one_step(project):
    """x uses mid uses base: changing base's statement changes mid's seal, not x's (x does not use base)."""
    write_node(project, "base", body="Base statement.")
    write_node(project, "mid", body="Mid uses [[base]].\n\n## Proof\nP.")
    write_node(project, "x", body="X uses [[mid]].\n\n## Proof\nP.")
    sx, sm = blueprint(project).seal("x"), blueprint(project).seal("mid")
    write_node(project, "base", body="Base statement changed.")
    assert blueprint(project).seal("mid") != sm
    assert blueprint(project).seal("x") == sx


def test_seal_changes_when_a_used_statement_is_added_or_removed(project):
    write_node(project, "dep", body="D.")
    write_node(project, "x", body="S.\n\n## Proof\nP.")
    s0 = blueprint(project).seal("x")
    write_node(project, "x", body="S.\n\n## Proof\nP. By [[dep]].")
    assert blueprint(project).seal("x") != s0


def test_statement_hash_includes_kind_source_and_bounds_and_statement(project):
    def h(**kw):
        return parse_node(_raw(project, {"kind": "lemma", **kw}, "S.")).statement_hash

    base = h()
    assert h() == base
    assert h(kind="theorem") != base
    assert h(source="Src") != base
    assert h(bounds="n<3") != base
    assert h(title="other", author="z") == base


def _raw(project, meta, body):
    from mathharness import frontmatter

    p = project.blueprint_dir / "h.md"
    p.write_text(frontmatter.dump(meta) + "\n" + body + "\n", encoding="utf-8")
    return p


def test_statement_hash_ignores_whitespace_noise(project):
    a = parse_node(_raw(project, {"kind": "lemma"}, "A.\n\nB."))
    b = parse_node(_raw(project, {"kind": "lemma"}, "A.   \n\n\n\nB.  "))
    assert a.statement_hash == b.statement_hash


def test_seal_changes_when_lean_module_changes(project):
    assert make(project, lean="A.b", lean_module="Mod1") != make(project, lean="A.b", lean_module="Mod2")
