import pytest

from conftest import computation, lemma, record_review, write_node
from mathharness import paper
from mathharness.status import Ledger


def tex(project, text):
    return paper.to_latex(text, Ledger(project))


def test_inline_and_display_math_pass_through_untouched(project):
    out = tex(project, r"Let $a_1 \le b_2 & 50\%$ and \(x_i\) and \[y_j\] hold.")
    assert r"$a_1 \le b_2 & 50\%$" in out and r"\(x_i\)" in out and r"\[y_j\]" in out


def test_double_dollar_becomes_a_display_environment(project):
    assert tex(project, "Then $$x_1 + y_2 = 3$$ holds.") == r"Then \[x_1 + y_2 = 3\] holds."


def test_multiline_display_formula_is_kept_together(project):
    out = tex(project, "Before.\n\n$$\nx_1 =\n  y_2\n$$\n\nAfter.")
    assert "x_1 =\n  y_2" in out and "\\_" not in out


def test_emphasis_spanning_math_is_converted_around_it(project):
    out = tex(project, r"This is *very $x_1*y$ good* indeed and **bold $a_2$**.")
    assert r"\emph{very $x_1*y$ good}" in out and r"\textbf{bold $a_2$}" in out


def test_special_characters_outside_math_are_escaped(project):
    out = tex(project, "A & B costs 5% of #1 in snake_case, but $a_b$ stays.")
    assert r"A \& B costs 5\% of \#1 in snake\_case" in out and "$a_b$" in out


def test_already_escaped_characters_are_not_escaped_twice(project):
    assert tex(project, r"fifty \% and a \& b") == r"fifty \% and a \& b"


def test_bullet_and_numbered_lists(project):
    out = tex(project, "- one\n- two\n\nText.\n\n1. first\n2. second")
    assert "\\begin{itemize}\n\\item one\n\\item two\n\\end{itemize}" in out
    assert "\\begin{enumerate}\n\\item first\n\\item second\n\\end{enumerate}" in out


def test_list_item_continuation_lines_join_the_item(project):
    assert "one\ntwo" in tex(project, "- one\n  two\n- three")
    assert tex(project, "- one\n  two\n- three").count("\\item") == 2


def test_code_blocks_are_verbatim_and_inline_code_is_texttt(project):
    out = tex(project, "Use `a_b` here.\n\n```\nx_1 = 5 % 3 & #\n```")
    assert r"\texttt{a\_b}" in out and "\\begin{verbatim}\nx_1 = 5 % 3 & #\n\\end{verbatim}" in out


def test_headings_become_paragraphs(project):
    assert "\\paragraph{Step 1}" in tex(project, "### Step 1\ntext")


def test_external_links_become_href(project):
    assert r"\href{https://example.org/a}{the \_page}" in tex(project, "See [the _page](https://example.org/a).")


def test_link_to_a_lemma_becomes_a_reference(project):
    lemma(project, "bound")
    assert tex(project, "By [[bound]] we win.") == r"By Lemma~\ref{s:bound} we win."


def test_link_to_a_lemma_with_text_keeps_the_text_and_the_reference(project):
    lemma(project, "bound")
    assert tex(project, "By [[bound|the bound]].") == r"By the bound (Lemma~\ref{s:bound})."


def test_link_to_a_definition_is_a_hyperref_with_its_words(project):
    write_node(project, "square-grid", "definition", body="D.")
    assert tex(project, "every [[square-grid]] and [[square-grid|grids]]") == \
        r"every \hyperref[s:square-grid]{square grid} and \hyperref[s:square-grid]{grids}"


@pytest.mark.parametrize("kind,name", [("theorem", "Theorem"), ("proposition", "Proposition"), ("corollary", "Corollary"),
                                       ("conjecture", "Conjecture"), ("computation", "Computation")])
def test_references_name_the_kind(project, kind, name):
    write_node(project, "x", kind, body="S.", **({"check": "python a.py", "bounds": "b"} if kind == "computation" else {}))
    assert tex(project, "[[x]]") == f"{name}~\\ref{{s:x}}"


def test_link_to_an_unknown_statement_is_plain_text(project):
    assert tex(project, "see [[ghost]] and [[ghost|that_one]]") == r"see ghost and that\_one"


# --- statements_tex ---------------------------------------------------------------------------------------------------------------------------
@pytest.fixture
def paper_project(accepted):
    write_node(accepted, "d", "definition", title="Grid", body="A grid.")
    lemma(accepted, "l1", statement="Claim [[d]].", title="Claim one")
    write_node(accepted, "main", "theorem", title="Main", body="Main.\n\n## Proof\nBy [[l1]].")
    lemma(accepted, "aside", title="Aside")
    return accepted


def statements(project, **kw):
    return paper.statements_tex(project, Ledger(project), **kw)


def test_statements_come_route_first_dependencies_first(paper_project):
    out = statements(paper_project)
    pos = {n: out.index(f"\\label{{s:{n}}}") for n in ("d", "l1", "main", "aside")}
    assert pos["d"] < pos["l1"] < pos["main"] < pos["aside"]
    assert "\\subsection*{Further results}" in out and out.index("Further results") < pos["aside"]


def test_each_statement_is_an_environment_with_proof_and_title(paper_project):
    out = statements(paper_project)
    assert "\\begin{theorem}[Main]\\label{s:main}" in out and "\\begin{definition}[Grid]" in out
    assert "\\begin{proof}\nBy Lemma~\\ref{s:l1}.\n\\end{proof}" in out


def test_status_lines_say_how_far_a_statement_is_checked(paper_project):
    out = statements(paper_project)
    assert "\\mhstatus{not yet; the proof has not been reviewed independently}" in out
    record_review(paper_project, "main")
    out = statements(paper_project)
    assert "reviewed independently by agent-a; rests on Lemma~\\ref{s:l1}, which is not yet checked" in out


def test_definitions_have_no_status_line(paper_project):
    out = statements(paper_project)
    block = out.split("\\label{s:d}")[1].split("\\begin{lemma}")[0]
    assert "mhstatus" not in block


def test_solid_only_leaves_out_what_is_not_solid(paper_project):
    record_review(paper_project, "l1")
    out = statements(paper_project, solid_only=True)
    assert "s:d}" in out and "s:l1}" in out and "s:main}" not in out and "s:aside}" not in out


def test_computation_statement_shows_command_and_bounds(accepted):
    computation(accepted, "c")
    out = statements(accepted)
    assert "\\begin{computation}" in out and "Bounds: n up to 10" in out


def test_cited_statement_title_has_its_source(accepted):
    write_node(accepted, "c", "cited", title="A result", body="Thm.", source="A. Author, Book (2000), p. 3")
    assert "[A result; A. Author, Book (2000), p. 3]" in statements(accepted)


# --- build ------------------------------------------------------------------------------------------------------------------------------------------------
def test_build_writes_statements_every_time_and_main_once(paper_project):
    main = paper.build(paper_project)
    assert main == paper_project.root / "paper" / "main.tex"
    assert "Eigenvalues of lattices" in main.read_text() and "statements" in main.read_text()
    main.write_text("MY OWN FRAME\n")
    (main.parent / "statements.tex").write_text("stale")
    lemma(paper_project, "l2", title="New one")
    paper.build(paper_project)
    assert main.read_text() == "MY OWN FRAME\n"
    assert "s:l2" in (main.parent / "statements.tex").read_text()


def test_build_to_another_path(paper_project, tmp_path):
    out = paper.build(paper_project, tmp_path / "x" / "paper.tex")
    assert out.exists() and (tmp_path / "x" / "statements.tex").exists()


def test_cli_paper(mh, paper_project):
    r = mh("paper", "--solid-only")
    assert r.code == 0 and "LaTeX written: paper/main.tex" in r.out
    assert "s:main" not in (paper_project.root / "paper" / "statements.tex").read_text()
