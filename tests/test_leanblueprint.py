import pytest

from conftest import computation, lean_node, lean_record, lemma, make_lean_project, write_node
from mathharness import leanblueprint, scaffold
from mathharness import project as projmod
from mathharness.blueprint import Blueprint
from mathharness.check import check
from mathharness.status import Ledger

CONTENT = r"""% The content of the blueprint: it is read by web.tex and by print.tex.
\chapter{Eigenvalues of paths}

Some text between the statements, which belongs to none of them: \emph{ignored}.

\begin{definition}[Path graph]
  \label{def:path}
  \lean{SimpleGraph.pathGraph}
  \leanok
  The \emph{path} $P_n$ has the vertices $1, \dots, n$ and the edges $\{i, i+1\}$. % a comment
\end{definition}

\begin{definition}[Adjacency matrix]\label{def:adjacency}\lean{SimpleGraph.adjMatrix}\mathlibok
  The adjacency matrix $A(G)$ of a graph $G$ has the entry $1$ at $(u, v)$ when $u \sim v$, and $0$ otherwise.
\end{definition}

\begin{lemma}[Chebyshev recurrence]
  \label{lem:chebyshev_recurrence}
  \lean{Path.charpoly_rec, Path.charpoly_zero}
  \leanok
  \uses{def:path, def:adjacency}
  The characteristic polynomial $p_n$ of $A(P_n)$ satisfies
  \begin{align}
    p_{n+1}(x) &= x\,p_n(x) - p_{n-1}(x), \label{eq:rec}
  \end{align}
  with $p_0 = 1$ and $p_1 = x$, for 100\% of the $n$.
\end{lemma}

\begin{proof}
  \leanok
  Expand the determinant along the last row; see \eqref{eq:rec}.
\end{proof}

\begin{theorem}
  A remark in the form of a theorem, which nobody gave a label.
\end{theorem}

\input{chapter/bounds}

\begin{theorem}[Eigenvalues of the path]
  \label{thm:main}
  \lean{Path.eigenvalues}
  \uses{def:path}
  \notready
  \discussion{12}
  The eigenvalues of $P_n$ are \[ 2\cos\Bigl(\frac{\pi j}{n+1}\Bigr), \qquad j = 1, \dots, n. \]
  In particular:
  \begin{itemize}
    \item they are \textbf{simple};
    \item they lie in $(-2, 2)$, by \cref{lem:bound}.
  \end{itemize}
\end{theorem}

\begin{proof}
  \uses{lem:chebyshev_recurrence, lem:bound, lem:nowhere}
  By Lemma~\ref{lem:chebyshev_recurrence}, $p_n(2\cos\theta) = \sin((n+1)\theta)/\sin\theta$ \cite{rivlin}.
\end{proof}
"""

BOUNDS = r"""\section{Bounds}

\begin{lemma}\label{lem:bound}
  Every eigenvalue $\lambda$ of $P_n$ satisfies $|\lambda| < 2$.
\end{lemma}

\begin{corollary}[Spectral radius]\label{cor:main}
  \uses{thm:main}
  The spectral radius of $P_n$ is $2\cos(\pi/(n+1))$.
\end{corollary}

\begin{proof}
  \proves{lem:bound}
  \uses{def:adjacency}
  The row sums of $A(P_n)$ are at most $2$, and
  \begin{enumerate}
    \item not all are equal;
    \item $A(P_n)$ is irreducible.
  \end{enumerate}
\end{proof}
"""

IDS = {"path", "adjacency", "chebyshev-recurrence", "bound", "thm-main", "cor-main"}


@pytest.fixture
def tex(tmp_path):
    """A Lean blueprint's content file: several environments, an \\input, a \\mathlibok, a label clash."""
    src = tmp_path / "lean-project" / "blueprint" / "src"
    (src / "chapter").mkdir(parents=True)
    (src / "content.tex").write_text(CONTENT, encoding="utf-8")
    (src / "chapter" / "bounds.tex").write_text(BOUNDS, encoding="utf-8")
    return src / "content.tex"


@pytest.fixture
def imported(project, tex):
    message = leanblueprint.import_tex(project, tex)
    return project, Blueprint(project), message


# --- ids ------------------------------------------------------------------------------------------------------
def test_an_id_is_the_label_without_its_prefix_when_that_is_unique():
    ids = leanblueprint.ids_for(["thm:main", "lem:open_ample", "def:Immersion", "entropy-def", "sec1.Thm2"])
    assert ids == {"thm:main": "main", "lem:open_ample": "open-ample", "def:Immersion": "immersion",
                   "entropy-def": "entropy-def", "sec1.Thm2": "sec1-thm2"}


def test_labels_that_would_share_an_id_keep_their_prefix():
    assert leanblueprint.ids_for(["thm:main", "cor:main", "lem:x"]) == {"thm:main": "thm-main", "cor:main": "cor-main", "lem:x": "x"}


def test_labels_that_still_share_an_id_are_numbered():
    assert leanblueprint.ids_for(["a_b", "a.b", "thm:É"]) == {"a_b": "a-b", "a.b": "a-b-2", "thm:É": "thm"}


def test_a_label_that_is_an_id_already_keeps_it():
    assert leanblueprint.ids_for(["pfr_bound'", "pfr-bound", "x"]) == {"pfr-bound": "pfr-bound", "pfr_bound'": "pfr-bound-2", "x": "x"}


# --- import ---------------------------------------------------------------------------------------------------
def test_one_statement_file_per_labelled_environment(imported):
    project, bp, message = imported
    assert set(bp.nodes) == IDS
    assert {n.id: n.kind for n in bp} == {"path": "definition", "adjacency": "cited", "chebyshev-recurrence": "lemma",
                                          "bound": "lemma", "thm-main": "theorem", "cor-main": "corollary"}
    assert not [f for f in check(project) if f.level == "error" and f.where.startswith("blueprint")]


def test_the_title_is_the_optional_argument_or_comes_from_the_label(imported):
    _, bp, _ = imported
    assert bp["thm-main"].title == "Eigenvalues of the path" and bp["path"].title == "Path graph"
    assert bp["bound"].title == "Bound"


def test_the_mapping_from_labels_to_ids_is_printed(imported):
    message = imported[2]
    for label, node_id in (("def:path", "path"), ("lem:chebyshev_recurrence", "chebyshev-recurrence"),
                           ("thm:main", "thm-main"), ("cor:main", "cor-main")):
        assert any(label in line and line.split("→")[1].split()[0] == node_id for line in message.split("\n") if "→" in line)
    assert "2 files" in message  # content.tex and the file it includes


def test_lean_names_are_carried_over(imported):
    _, bp, _ = imported
    assert bp["path"].lean == ["SimpleGraph.pathGraph"] and bp["thm-main"].lean == ["Path.eigenvalues"]
    assert bp["chebyshev-recurrence"].lean == ["Path.charpoly_rec", "Path.charpoly_zero"]
    assert bp["bound"].lean == []


def test_a_statement_in_mathlib_becomes_a_cited_statement(imported):
    _, bp, message = imported
    node = bp["adjacency"]
    assert (node.kind, node.source, node.lean) == ("cited", "Mathlib", ["SimpleGraph.adjMatrix"])
    assert "1 statement is marked as being in Mathlib" in message and "adjacency" in message.split("Mathlib")[-1]


def test_mathematics_stays_exactly_as_it_is(imported):
    _, bp, _ = imported
    assert r"$1, \dots, n$ and the edges $\{i, i+1\}$" in bp["path"].statement
    assert "\\begin{align}\np_{n+1}(x) &= x\\,p_n(x) - p_{n-1}(x), \\label{eq:rec}\n\\end{align}" in bp["chebyshev-recurrence"].statement
    assert r"\[ 2\cos\Bigl(\frac{\pi j}{n+1}\Bigr), \qquad j = 1, \dots, n. \]" in bp["thm-main"].statement


def test_bookkeeping_macros_and_comments_are_removed(imported):
    project, bp, _ = imported
    for node in bp:
        text = node.path.read_text(encoding="utf-8")
        for macro in ("\\lean{", "\\leanok", "\\uses", "\\notready", "\\mathlibok", "\\discussion", "\\proves", "a comment"):
            assert macro not in text, (node.id, macro)
        assert "\\label{" not in text.replace("\\label{eq:rec}", "")
    assert bp["path"].statement.startswith("The *path* $P_n$")


def test_common_text_markup_becomes_markdown(imported):
    _, bp, _ = imported
    assert bp["path"].statement.startswith("The *path* $P_n$")
    assert "- they are **simple**;\n- they lie in $(-2, 2)$, by [[bound]]." in bp["thm-main"].statement
    assert "1. not all are equal;\n2. $A(P_n)$ is irreducible." in bp["bound"].proof
    assert "for 100% of the $n$" in bp["chebyshev-recurrence"].statement
    assert "\\begin{itemize}" not in bp["thm-main"].statement and "\\item" not in bp["thm-main"].statement


def test_unknown_macros_stay_and_are_counted(imported):
    _, bp, message = imported
    assert r"see \eqref{eq:rec}." in bp["chebyshev-recurrence"].proof and r"\cite{rivlin}" in bp["thm-main"].proof
    assert "2 LaTeX macros outside formulas were left as they are" in message
    assert "\\cite" in message and "\\eqref" in message


def test_the_proof_is_the_proof_environment_that_follows(imported):
    _, bp, _ = imported
    assert bp["chebyshev-recurrence"].proof.startswith("Expand the determinant along the last row")
    assert bp["thm-main"].proof.startswith("By [[chebyshev-recurrence]], $p_n(2\\cos\\theta)")  # the link shows its title
    assert bp["path"].proof == "" and bp["cor-main"].proof == ""


def test_a_proof_that_names_its_statement_goes_there(imported):
    _, bp, _ = imported
    assert bp["bound"].proof.startswith("The row sums of $A(P_n)$ are at most $2$")
    assert bp["cor-main"].proof == ""


def test_every_uses_becomes_a_link(imported):
    _, bp, _ = imported
    uses = {n.id: set(n.uses) for n in bp}
    assert uses == {"path": set(), "adjacency": set(), "chebyshev-recurrence": {"path", "adjacency"}, "bound": {"adjacency"},
                    "thm-main": {"path", "chebyshev-recurrence", "bound"}, "cor-main": {"thm-main"}}


def test_uses_not_linked_in_the_text_are_a_last_line_of_the_proof_or_a_plan(imported):
    _, bp, _ = imported
    assert bp["chebyshev-recurrence"].proof.endswith("\n\nUses: [[path]], [[adjacency]].")
    assert bp["thm-main"].proof.endswith("\n\nUses: [[path]].")  # the other two are linked in the text already
    assert bp["cor-main"].plan == "Uses: [[thm-main]]."
    assert "Uses:" not in bp["path"].path.read_text(encoding="utf-8")


def test_a_uses_of_a_label_no_statement_has_is_left_out_and_said(imported):
    project, bp, message = imported
    assert "lem:nowhere" in message and "nowhere" not in bp["thm-main"].path.read_text(encoding="utf-8")


def test_an_environment_without_a_label_is_skipped_with_a_message(imported):
    _, bp, message = imported
    assert "without a \\label" in message and "A remark in the form of a theorem" in message
    assert not any("nobody gave a label" in n.statement for n in bp)


def test_leanok_writes_no_status(imported):
    project, bp, message = imported
    assert "3 statements name a Lean declaration; run `mh verify` to have them checked here" in message
    assert not list(project.checks_dir.glob("*/*.md"))
    assert all("status" not in n.meta for n in bp)
    states = Ledger(project).states
    assert states["chebyshev-recurrence"].status == "claimed" and states["chebyshev-recurrence"].machine is None


def test_an_existing_statement_file_is_never_overwritten(project, tex):
    mine = lemma(project, "bound", statement="My own bound.")
    before = mine.read_text(encoding="utf-8")
    message = leanblueprint.import_tex(project, tex)
    assert mine.read_text(encoding="utf-8") == before
    assert "Skipped" in message and "bound" in message.split("Skipped")[1].split("\n")[0]
    assert set(Blueprint(project).nodes) == IDS
    again = leanblueprint.import_tex(project, tex)
    assert "Written: 0 statement files" in again


def test_dry_run_writes_nothing_and_says_what_it_would_do(project, tex):
    message = leanblueprint.import_tex(project, tex, dry_run=True)
    assert len(Blueprint(project)) == 0
    assert "Nothing was written" in message and "6 statement files would be written" in message
    assert "chebyshev-recurrence" in message


def test_an_input_that_is_not_there_is_said(project, tmp_path):
    f = tmp_path / "content.tex"
    f.write_text("\\input{gone}\n\\begin{lemma}\\label{a} $x = x$.\\end{lemma}\n", encoding="utf-8")
    message = leanblueprint.import_tex(project, f)
    assert "\\input{gone}" in message and "a" in Blueprint(project)


def test_a_file_without_statements_cannot_be_imported(project, tmp_path):
    f = tmp_path / "content.tex"
    f.write_text("\\section{Nothing}\nJust words.\n", encoding="utf-8")
    with pytest.raises(ValueError, match="no definition, lemma"):
        leanblueprint.import_tex(project, f)


def import_text(project, tmp_path, text: str) -> str:
    f = tmp_path / "small" / "content.tex"
    f.parent.mkdir(exist_ok=True)
    f.write_text(text, encoding="utf-8")
    return leanblueprint.import_tex(project, f)


def test_a_reference_that_no_uses_lists_is_a_link_too_and_is_said(project, tmp_path):
    message = import_text(project, tmp_path, r"""
\begin{lemma}\label{lem:a} In the setting of Proposition~\ref{prop:b}, $x = y$. \end{lemma}
\begin{proposition}\label{prop:b}\uses{lem:a} Here $y = x$, see Section~\ref{sec:intro}. \end{proposition}
\begin{proof} By \ref{lem:a}. \end{proof}
""")
    bp = Blueprint(project)
    assert bp["a"].uses == ["b"] and bp["b"].uses == ["a"]
    assert bp["a"].statement == "In the setting of [[b]], $x = y$."
    assert "1 reference in the text (\\ref) to a statement that \\uses does not list" in message and "`mh check`" in message
    assert r"see Section~\ref{sec:intro}." in bp["b"].statement  # not a statement: it stays, and is counted
    assert "1 LaTeX macro outside formulas was left as it is: \\ref (1)." in message
    assert any("circular" in f.text for f in check(project))


def test_more_of_the_common_markup(project, tmp_path):
    import_text(project, tmp_path, r"""
\begin{definition}[{A \textit{good} pair, in \cite[p.~3]{book}}]\label{def:good}
  A pair is ``good'' if \textbf{both} hold, cf.\ \Cref{lem:one,lem:two} and \hyperref[lem:one]{the first lemma}:
  \begin{enumerate}
    \item[(i)]   it is \emph{very $x_1$-small};
    \item[(ii)] one of
      \begin{itemize}
        \item $a_1 = 0$,
        \item $b_1 = 0$.
      \end{itemize}
  \end{enumerate}
\end{definition}
\begin{lemma}\label{lem:one} One: \emph{not closed. \end{lemma}
\begin{lemma}\label{lem:two} Two. \end{lemma}
""")
    bp = Blueprint(project)
    good = bp["good"]
    assert good.title == r"A *good* pair, in \cite[p.~3]{book}"
    assert 'A pair is "good" if **both** hold, cf.\\ [[one]], [[two]] and [[one|the first lemma]]:' in good.statement
    assert "- (i) it is *very $x_1$-small*;\n- (ii) one of\n  - $a_1 = 0$,\n  - $b_1 = 0$." in good.statement
    assert good.uses == ["one", "two"]
    assert bp["one"].statement == r"One: \emph{not closed."  # markup that does not close stays as it is


def test_what_cannot_be_placed_is_said_and_not_lost_silently(project, tmp_path):
    message = import_text(project, tmp_path, r"""
\begin{definition}\label{def:a}\uses{def:c} First. \end{definition}
\begin{proof} Why the definition makes sense, by \ref{def:c}. \end{proof}
\begin{lemma}\label{def:a} Second, with the label of the first. \end{lemma}
\begin{proof} A proof of the lemma that was not read. \end{proof}
\begin{theorem}\label{def:c}\mathlibok\uses{def:a} Third. \end{theorem}
\begin{proof}\proves{thm:gone} Of nothing. \end{proof}
""")
    bp = Blueprint(project)
    assert set(bp.nodes) == {"a", "c"} and bp["a"].statement == "First."
    assert bp["a"].proof == "" and bp["a"].sections["Notes"] == "Why the definition makes sense, by [[c]]."  # a definition has no proof
    assert bp["a"].plan == "Uses: [[c]]." and (bp["c"].kind, bp["c"].plan) == ("cited", "Uses: [[a]].")
    assert "a lemma with the label def:a, which an earlier statement has" in message
    assert "a proof of thm:gone (\\proves), a label no statement has" in message


def test_inputs_are_also_found_from_the_folder_above(project, tmp_path):
    src = tmp_path / "src"
    (src / "chapter").mkdir(parents=True)
    (src / "chapter" / "main.tex").write_text("\\input{chapter/one}\n\\input{chapter/main}\n", encoding="utf-8")
    (src / "chapter" / "one.tex").write_text("\\begin{lemma}\\label{one} $1 = 1$.\\end{lemma}\n", encoding="utf-8")
    message = leanblueprint.import_tex(project, src / "chapter" / "main.tex")
    assert "one" in Blueprint(project) and "read from 2 files" in message and "Not found" not in message


def test_a_file_that_is_not_utf8_is_refused_with_what_to_do(project, tmp_path):
    f = tmp_path / "content.tex"
    f.write_bytes("\\begin{lemma}\\label{a} Carath\xe9odory.\\end{lemma}\n".encode("latin-1"))
    with pytest.raises(ValueError, match="not text in UTF-8. Save it as UTF-8"):
        leanblueprint.import_tex(project, f)
    assert len(Blueprint(project)) == 0


def test_cli_import_blueprint(mh, project, tex):
    r = mh("import-blueprint", str(tex), "--dry-run")
    assert r.code == 0 and "Nothing was written" in r.out and len(Blueprint(project)) == 0
    r = mh("import-blueprint", str(tex))
    assert r.code == 0 and "Written: 6 statement files in blueprint/" in r.out
    assert set(Blueprint(project).nodes) == IDS
    assert mh("check").code == 0


def test_cli_import_blueprint_refuses_what_it_cannot_read(mh, project, tmp_path):
    r = mh("import-blueprint", str(tmp_path / "nowhere.tex"))
    assert r.code == 2 and "no such file" in r.err and "content.tex" in r.err
    (tmp_path / "empty.tex").write_text("Words.\n", encoding="utf-8")
    r = mh("import-blueprint", str(tmp_path / "empty.tex"))
    assert r.code == 2 and "\\label" in r.err


# --- export ---------------------------------------------------------------------------------------------------
@pytest.fixture
def written(accepted):
    """A small project with every kind a Lean blueprint has, a statement in Mathlib and a conjecture."""
    write_node(accepted, "grid", "definition", title="Grid graph", body="A grid is a product of two paths.")
    write_node(accepted, "adjacency", "cited", title="Adjacency matrix", body="The matrix $A(G)$.", source="Mathlib",
               lean="SimpleGraph.adjMatrix")
    lemma(accepted, "rec", statement="For every [[grid]], $p_{n+1} = x p_n - p_{n-1}$ & more.", proof="Expand, using [[adjacency]].",
          title="A recurrence", lean=["Path.rec", "Path.rec_zero"])
    write_node(accepted, "bound", "proposition", title="A bound for $[0,1]$", body="Every eigenvalue is below $2$.", uses=["grid"])
    write_node(accepted, "main", "theorem", title="Eigenvalues", lean="Path.eigenvalues",
               body="The eigenvalues are $2\\cos(\\pi j/(n+1))$.\n\n## Proof\nBy [[rec]] and [[bound|the bound]].")
    write_node(accepted, "radius", "corollary", title="Spectral radius", body="It is $2$ in the limit.\n\n## Plan\nFrom [[main]].")
    write_node(accepted, "aside", "conjecture", title="A guess", body="The same holds for every tree, as in [[main]].")
    make_lean_project(accepted, ("Path",))
    return accepted


def content(project, **kw) -> str:
    """The exported statements, without the comment lines on top."""
    text = leanblueprint.content_tex(Ledger(project), **kw)[0]
    return "\n".join(line for line in text.split("\n") if not line.startswith("%"))


def block(text: str, node_id: str) -> str:
    """The environment of one statement and the proof after it."""
    start = text.rindex("\\begin{", 0, text.index(f"\\label{{{node_id}}}"))
    nxt = text.find("\n\n", start)
    return text[start:nxt if nxt > 0 else len(text)]


def test_a_comment_on_top_says_the_file_is_generated_and_from_what(written):
    text = leanblueprint.content_tex(Ledger(written))[0]
    first = text.split("\n")[0]
    assert first.startswith("% Generated by `mh paper --leanblueprint` from blueprint/") and written.name in first
    assert "\\newtheorem{conjecture}" in text  # the one environment leanblueprint's template does not have
    (written.blueprint_dir / "aside.md").unlink()
    assert "conjecture" not in leanblueprint.content_tex(Ledger(written))[0]


def test_one_environment_per_statement_in_the_order_of_the_argument(written):
    out = content(written)
    pos = {n: out.index(f"\\label{{{n}}}") for n in ("grid", "adjacency", "rec", "bound", "main", "radius", "aside")}
    assert pos["grid"] < pos["rec"] < pos["main"] and pos["bound"] < pos["main"] < pos["radius"]  # the route, dependencies first
    assert block(out, "main").startswith("\\begin{theorem}[Eigenvalues]\n\\label{main}\n\\lean{Path.eigenvalues}\n")
    assert block(out, "grid").startswith("\\begin{definition}[Grid graph]\n\\label{grid}\nA grid is")
    assert "\\begin{conjecture}[A guess]" in out and "\\begin{corollary}[Spectral radius]" in out
    assert "\\begin{proposition}[{A bound for $[0,1]$}]" in out


def test_lean_names_and_uses_are_written(written):
    out = content(written)
    rec = block(out, "rec")
    assert "\\lean{Path.rec, Path.rec_zero}" in rec
    statement, proof = rec.split("\\begin{proof}")
    assert "\\uses{grid}" in statement and "\\uses{adjacency}" in proof  # each where it is used
    assert "\\uses{rec, bound}" in block(out, "main").split("\\begin{proof}")[1]
    assert "\\uses{main}" in block(out, "radius") and "\\uses{grid}" in block(out, "bound")
    assert "\\uses" not in block(out, "grid")


def test_text_goes_through_the_conversion_the_paper_has(written):
    out = content(written)
    assert "For every \\hyperref[grid]{grid}, $p_{n+1} = x p_n - p_{n-1}$ \\& more." in out
    assert "By Lemma~\\ref{rec} and the bound (Proposition~\\ref{bound})." in out
    assert "s:" not in out


def test_a_statement_in_mathlib_is_marked_mathlibok(written):
    adjacency = block(content(written), "adjacency")
    assert adjacency.startswith("\\begin{theorem}[Adjacency matrix]\n\\label{adjacency}\n\\lean{SimpleGraph.adjMatrix}\n\\mathlibok\n")
    assert "\\leanok" not in adjacency


def test_leanok_exactly_when_the_lean_check_passed_for_the_present_text(written):
    assert "\\leanok" not in content(written)
    lean_record(written, "main")
    lean_record(written, "rec", verdict="fail")
    out = content(written)
    main = block(out, "main")
    assert main.count("\\leanok") == 2 and "\\leanok" in main.split("\\begin{proof}")[1]  # the statement and its proof
    assert out.count("\\leanok") == 2
    # the proof changes: the check was of another text and no longer counts
    path = written.blueprint_dir / "main.md"
    path.write_text(path.read_text(encoding="utf-8").replace("By [[rec]]", "Now by [[rec]]"), encoding="utf-8")
    assert "\\leanok" not in content(written)


def test_the_export_writes_no_status_anywhere(written):
    lean_record(written, "main")
    before = sorted(p.read_text(encoding="utf-8") for p in written.root.rglob("*.md"))
    leanblueprint.export(written)
    assert sorted(p.read_text(encoding="utf-8") for p in written.root.rglob("*.md")) == before


def test_the_line_an_import_wrote_for_uses_is_not_written_twice(accepted):
    write_node(accepted, "a", "definition", body="A.")
    lemma(accepted, "b", proof="Clear.\n\nUses: [[a]].")
    lemma(accepted, "c", proof="Uses: [[a]], [[b]].")
    out = content(accepted)
    assert "\\begin{proof}\n\\uses{a}\nClear.\n\\end{proof}" in out and "Uses:" not in out
    assert out.endswith("\\label{c}\n\\uses{a, b}\nEvery x is y.\n\\end{lemma}\n")  # nothing is left of that proof


def test_solid_only_leaves_out_what_is_not_solid_also_from_uses(written):
    out = content(written, solid_only=True)
    assert "\\label{grid}" in out and "\\label{main}" not in out and "\\uses{main}" not in out


def test_cited_from_the_literature_and_computations_have_no_environment_of_their_own(accepted):
    write_node(accepted, "mordell", "cited", title="Mordell", body="No solutions.", source="L. J. Mordell, Diophantine Equations (1969), ch. 30")
    computation(accepted, "search", title="Search")
    out = content(accepted)
    assert "\\begin{theorem}[Mordell; L. J. Mordell, Diophantine Equations (1969), ch. 30]\n\\label{mordell}" in out
    assert "\\begin{lemma}[Search]\n\\label{search}" in out and "code/search.py}. Bounds: n up to 10\n\\end{lemma}" in out
    assert "\\mathlibok" not in out


def test_cli_paper_leanblueprint(mh, written):
    lean_record(written, "main")
    r = mh("paper", "--leanblueprint")
    assert r.code == 0 and "paper/blueprint/content.tex" in r.out and "7 statements" in r.out
    assert "1 of them checked in Lean here" in r.out
    assert "\\label{main}" in (written.root / "paper" / "blueprint" / "content.tex").read_text(encoding="utf-8")
    assert not (written.root / "paper" / "main.tex").exists()


# --- both ways ------------------------------------------------------------------------------------------------
def test_export_then_import_gives_the_same_ids_kinds_titles_lean_names_and_uses(written, tmp_path):
    lean_node(written, "extra", ["Path.extra"], title="Off the route: 50% & more")
    lean_record(written, "main")
    out, _ = leanblueprint.export(written)
    scaffold.init(tmp_path / "empty", title="A copy", git=False)
    copy = projmod.load(tmp_path / "empty")
    message = leanblueprint.import_tex(copy, out)

    def essentials(project):
        return {n.id: (n.kind, n.title, n.lean, sorted(n.uses), n.source) for n in Blueprint(project)}

    assert essentials(copy) == essentials(written) and len(essentials(copy)) == 8
    assert "0 LaTeX macros" not in message and "left as they are" not in message  # nothing the export writes is unknown
    assert not list(copy.checks_dir.glob("*/*.md"))  # \leanok came along in the file and wrote nothing
    assert Ledger(copy).states["main"].machine is None
    # and written out again it is the same file, except that nothing was checked in Lean there
    again = leanblueprint.content_tex(Ledger(copy))[0].split("\n")[1:]
    assert again == [line for line in out.read_text(encoding="utf-8").split("\n")[1:] if line != "\\leanok"]
    assert not [f for f in check(copy) if f.level == "error" and f.where.startswith("blueprint")]
