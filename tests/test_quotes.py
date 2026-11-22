"""A referee's quotes from a source are looked up in the copy of it that the project holds."""

import json
import os
import stat
import sys

import pytest

from conftest import add_fake_host, good_report, ledger, lemma, write_node
from mathharness import evidence, review

SOURCE = "A. Author, Graphs and their spectra (1999), Theorem 3, p. 12"
COPY = """\
12                                 GRAPHS AND THEIR SPECTRA

Theorem 3. Let G be a ﬁnite connected graph with n vertices. Then the small-
est eigenvalue of the Laplacian of G is zero, and it is a simple eigenvalue; the
corresponding eigenvectors are exactly the constant functions on the vertices.

Proof. The Laplacian is positive semi-deﬁnite, and a function in its kernel is con-
stant on every edge, hence on G. Kőnig's well-
known remark applies.
"""
REAL = "Then the smallest eigenvalue of the Laplacian of G is zero, and it is a simple eigenvalue"
INVENTED = "The second smallest eigenvalue of every regular graph is at least one half of its degree"


def cited(project, ref: str | None = "refs/book.txt", copy: str | bytes | None = COPY, node_id: str = "c"):
    """A cited statement and, if a copy is given, the copy of its source under refs/."""
    if ref and copy is not None:
        path = project.root / ref
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(copy if isinstance(copy, bytes) else copy.encode())
    write_node(project, node_id, "cited", body="The Laplacian of a connected graph has the simple eigenvalue zero.",
               source=SOURCE, ref=ref)
    return project


def quoting(*passages: str, heading: str = "## The source says") -> str:
    """A report that shows its work and quotes these passages, one block quote each."""
    quotes = "\n\nand further:\n\n".join("\n".join("> " + line for line in p.splitlines()) for p in passages)
    return good_report() + f"\n{heading}\nTheorem 3 on page 12 reads:\n\n{quotes}\n"


def look_up(project, report: str, verdict: str = "pass", node_id: str = "c") -> tuple[str, str]:
    led = ledger(project)
    return review.quotes(project, led.bp[node_id], verdict, report)


@pytest.fixture
def review_c(mh, project):
    """`mh review c` with this report; returns what it printed."""
    def call(report: str, verdict: str = "pass", by: str = "referee"):
        path = project.root / "notes" / "report.md"
        path.write_text(report, encoding="utf-8")
        from mathharness.blueprint import Blueprint

        return mh("review", "c", "--verdict", verdict, "--by", by, "--report", str(path), "--read", Blueprint(project).seal("c"))

    return call


def body(project, node_id: str = "c") -> str:
    return evidence.load(project)[node_id][-1].body


# --- which passages are found ------------------------------------------------------------------------------------------------
def test_a_quote_is_found_across_a_line_break_and_a_hyphenated_word(project):
    line, refusal = look_up(cited(project), quoting(REAL))
    assert refusal == "" and "quoted passages found in `refs/book.txt`: 1 of 1." in line


def test_a_quote_wrapped_at_other_places_than_the_copy_is_found(project):
    wrapped = "Then the smallest\neigenvalue of the Laplacian\nof G is zero, and it is a simple eigen-\nvalue"
    assert "1 of 1" in look_up(cited(project), quoting(wrapped))[0]


def test_punctuation_case_spacing_ligatures_and_latex_markup_do_not_matter(project):
    quote = (r"**Theorem 3.**  Let $G$ be a \emph{finite} connected graph with $n$ vertices.   THEN: the smallest "
             r"eigenvalue of the Laplacian of $G$ is zero")
    assert "1 of 1" in look_up(cited(project), quoting(quote))[0]


def test_accents_do_not_matter(project):
    assert "1 of 1" in look_up(cited(project), quoting("Konig's well-known remark applies"))[0]


def test_a_word_with_a_real_hyphen_at_a_line_end_of_the_copy_is_found_either_way(project):
    cited(project, copy="It is a well-\nknown fact that every tree with at least two vertices has a leaf.\n")
    for quote in ("It is a well-known fact that every tree with at least two vertices",
                  "It is a wellknown fact that every tree with at least two vertices"):
        assert "1 of 1" in look_up(project, quoting(quote))[0]


def test_eight_consecutive_words_are_enough_and_seven_are_not(project):
    cited(project)
    assert review.QUOTE_WORDS == 8
    eight = "the Laplacian of G is zero, and it"
    assert "1 of 1" in look_up(project, quoting(f"We recall that {eight} follows from something else entirely"))[0]
    seven = "Laplacian of G is zero, and it"
    assert look_up(project, quoting(f"We recall that {seven} follows from something else entirely"))[1]


def test_words_from_different_places_of_the_copy_are_not_a_passage(project):
    scattered = "Theorem 3. The Laplacian is a simple function on every edge of the vertices"
    assert look_up(cited(project), quoting(scattered))[1]


def test_a_short_passage_is_found_only_as_a_whole(project):
    cited(project)
    assert "1 of 1" in look_up(project, quoting("it is a simple eigenvalue"))[0]
    assert look_up(project, quoting("it is a double eigenvalue"))[1]
    assert look_up(project, quoting("simple eigenvalue"))[1]  # two words say nothing


def test_only_block_quotes_under_the_source_says_count(project):
    cited(project)
    elsewhere = good_report(f"\n## Remarks\n> {REAL}\n")
    assert "quotes no passage" in look_up(project, elsewhere)[1]
    after = quoting(INVENTED) + f"\n## Remarks\n> {REAL}\n"
    assert "is not in `refs/book.txt`" in look_up(project, after)[1]


def test_the_heading_may_carry_the_place_and_any_case(project):
    assert "1 of 1" in look_up(cited(project), quoting(REAL, heading="## The Source Says (Theorem 3, p. 12)"))[0]


def test_an_html_copy_is_read_without_its_tags(project):
    cited(project, ref="refs/book.html", copy="<p>Then the <em>smallest</em> eigenvalue of the Laplacian of&nbsp;G "
                                              "is zero, and it is a simple eigenvalue.</p>")
    assert "1 of 1" in look_up(project, quoting(REAL))[0]


# --- what `mh review` does with it -----------------------------------------------------------------------------------------
def test_a_pass_with_a_found_quote_is_recorded_and_the_record_says_so(project, review_c):
    cited(project)
    r = review_c(quoting(REAL))
    assert r.code == 0 and "Recorded: pass by referee" in r.out and "is now: cited" in r.out
    assert "Quoted passages found in `refs/book.txt`: 1 of 1." in r.out
    assert body(project).rstrip().endswith("> mathharness: quoted passages found in `refs/book.txt`: 1 of 1.")
    assert ledger(project).states["c"].solid


def test_an_invented_quote_is_refused_and_named(project, review_c):
    cited(project)
    r = review_c(quoting(INVENTED))
    assert r.code == 2 and "The report is not taken" in r.err
    assert 'the quoted passage "The second smallest eigenvalue of every regular graph' in r.err
    assert 'degree" is not in `refs/book.txt`.' in r.err
    assert "word for word from `refs/book.txt`" in r.err and "verdict `gap` if the source does not say it" in r.err
    assert evidence.load(project) == {} and not ledger(project).states["c"].solid


def test_a_long_invented_quote_is_named_by_its_beginning(project):
    refusal = look_up(cited(project), quoting(INVENTED + " and so on" * 40))[1]
    assert "The second smallest eigenvalue" in refusal and "…" in refusal and len(refusal) < 400


def test_a_pass_without_any_block_quote_is_refused(project, review_c):
    cited(project)
    r = review_c(good_report(f"\n## The source says\nTheorem 3 says: {REAL}.\n"))
    assert r.code == 2 and "quotes no passage" in r.err and "lines starting with `>`" in r.err
    assert "word for word from `refs/book.txt`" in r.err and evidence.load(project) == {}
    assert review_c(good_report()).code == 2  # no such section at all


def test_several_invented_quotes_are_refused_and_the_first_is_named(project):
    refusal = look_up(cited(project), quoting(INVENTED, "Every tree with at least two vertices has at least two leaves"))[1]
    assert "is not in `refs/book.txt`, nor is any other of the 2 quoted." in refusal
    assert "The second smallest eigenvalue" in refusal and "Every tree" not in refusal


def test_one_of_two_found_is_recorded_with_the_count(project, review_c):
    cited(project)
    r = review_c(quoting(INVENTED, REAL))
    assert r.code == 0 and "quoted passages found in `refs/book.txt`: 1 of 2." in body(project)


def test_a_report_that_shows_no_work_is_refused_for_both_reasons(project, review_c):
    cited(project)
    r = review_c(f"## The source says\n> {INVENTED}\n")
    assert r.code == 2 and "too short to show any work" in r.err and "is not in `refs/book.txt`" in r.err


@pytest.mark.parametrize("verdict", ["gap", "false"])
def test_a_gap_or_false_verdict_is_not_checked(project, review_c, verdict):
    cited(project)
    assert look_up(project, quoting(INVENTED), verdict) == ("", "")
    assert review_c(quoting(INVENTED), verdict).code == 0 and "mathharness" not in body(project)


def test_a_cited_statement_without_a_copy_is_not_checked(project, review_c):
    cited(project, ref=None)
    r = review_c(quoting(INVENTED))
    assert r.code == 0 and "mathharness" not in body(project) and "uoted passages" not in r.out


def test_a_statement_that_is_not_cited_is_not_checked(project, review_c):
    lemma(project, "c")
    assert review_c(quoting(INVENTED)).code == 0 and "mathharness" not in body(project)


def test_the_mathematicians_own_review_is_taken_and_the_record_says_what_was_found(project, review_c):
    cited(project)
    r = review_c(quoting(INVENTED), by="human:alice")
    assert r.code == 0 and "quoted passages found in `refs/book.txt`: 0 of 1." in body(project)


def test_the_packet_says_how_to_quote(project):
    led = ledger(cited(project))
    p = review.packet(project, led, led.bp["c"])
    assert "word for word" in p and "block quote" in p and "lines starting with `>`" in p
    assert "`mh` looks the quoted passages up in the project's copy" in p


# --- copies that are not text ----------------------------------------------------------------------------------------------
FAKE_PDFTOTEXT = r'''#!{python}
import json, os, sys
with open(os.environ["FAKE_PDFTOTEXT_LOG"], "a") as f:
    f.write(json.dumps(sys.argv[1:]) + "\n")
if os.environ.get("FAKE_PDFTOTEXT") == "fail":
    sys.exit(1)
sys.stdout.write(os.environ.get("FAKE_PDFTOTEXT_PRINTS", ""))
'''


@pytest.fixture
def fake_pdftotext(tmp_path, monkeypatch):
    """A `pdftotext` first on PATH that prints FAKE_PDFTOTEXT_PRINTS; returns the file that logs how it was called."""
    bindir = tmp_path / "fakebin"
    bindir.mkdir()
    prog = bindir / "pdftotext"
    prog.write_text(FAKE_PDFTOTEXT.replace("{python}", sys.executable), encoding="utf-8")
    prog.chmod(prog.stat().st_mode | stat.S_IEXEC)
    monkeypatch.setenv("PATH", f"{bindir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("FAKE_PDFTOTEXT_LOG", str(tmp_path / "pdftotext.log"))
    monkeypatch.setenv("FAKE_PDFTOTEXT_PRINTS", COPY + "\f")
    return tmp_path / "pdftotext.log"


@pytest.fixture
def no_pdftotext(monkeypatch):
    monkeypatch.setattr(review.shutil, "which", lambda name: None)


PDF = b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n1 0 obj\n<<>>\nendobj\n"


def test_a_pdf_copy_is_read_through_pdftotext(project, review_c, fake_pdftotext):
    cited(project, ref="refs/book.pdf", copy=PDF)
    r = review_c(quoting(REAL, INVENTED))
    assert r.code == 0 and "quoted passages found in `refs/book.pdf`: 1 of 2." in body(project)
    assert json.loads(fake_pdftotext.read_text().splitlines()[0]) == ["-q", str(project.root / "refs/book.pdf"), "-"]


def test_an_invented_quote_from_a_pdf_copy_is_refused(project, review_c, fake_pdftotext):
    cited(project, ref="refs/book.pdf", copy=PDF)
    r = review_c(quoting(INVENTED))
    assert r.code == 2 and "is not in `refs/book.pdf`" in r.err and evidence.load(project) == {}
    assert "word for word from `refs/book.pdf` (as `pdftotext` prints it), or give the verdict `gap`" in r.err


def test_a_pdf_copy_without_pdftotext_is_recorded_and_the_record_says_the_quotes_were_not_looked_up(project, review_c, no_pdftotext):
    cited(project, ref="refs/book.pdf", copy=PDF)
    r = review_c(quoting(INVENTED))
    line = "The quoted passages were not looked up in `refs/book.pdf`: the program `pdftotext` is not installed here."
    assert r.code == 0 and line in r.out
    assert "> mathharness: the quoted passages were not looked up in `refs/book.pdf`: the program `pdftotext`" in body(project)


def test_a_pdf_that_pdftotext_cannot_read_is_not_looked_up(project, fake_pdftotext, monkeypatch):
    cited(project, ref="refs/book.pdf", copy=PDF)
    monkeypatch.setenv("FAKE_PDFTOTEXT", "fail")
    line, refusal = look_up(project, quoting(INVENTED))
    assert refusal == "" and "not looked up in `refs/book.pdf`: `pdftotext` could not read it" in line


def test_a_pdf_that_takes_pdftotext_too_long_is_not_looked_up(project, fake_pdftotext, monkeypatch):
    import subprocess

    def too_long(cmd, **kwargs):
        raise subprocess.TimeoutExpired(cmd, kwargs["timeout"])

    cited(project, ref="refs/book.pdf", copy=PDF)
    monkeypatch.setattr(review.subprocess, "run", too_long)
    line, refusal = look_up(project, quoting(INVENTED))
    assert refusal == "" and "not looked up in `refs/book.pdf`: it could not be read (" in line and "timed out" in line


def test_a_scan_without_text_is_not_looked_up(project, fake_pdftotext, monkeypatch):
    cited(project, ref="refs/book.pdf", copy=PDF)
    monkeypatch.setenv("FAKE_PDFTOTEXT_PRINTS", "\f\f")
    line, refusal = look_up(project, quoting(REAL))
    assert refusal == "" and "not looked up in `refs/book.pdf`: there is no text in it" in line


def test_an_image_is_not_looked_up(project):
    cited(project, ref="refs/page-12.png", copy=b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR")
    line, refusal = look_up(project, quoting(INVENTED))
    assert refusal == "" and "not looked up in `refs/page-12.png`: it is neither a text file (.txt, .md, .tex, .html) nor a PDF" in line


def test_a_copy_that_is_not_there_is_not_looked_up(project):
    cited(project, copy=None)
    line, refusal = look_up(project, quoting(INVENTED))
    assert refusal == "" and "not looked up in `refs/book.txt`: the file is not in the project" in line


# --- a referee started by the harness ----------------------------------------------------------------------------------------
def test_a_headless_referee_with_an_invented_quote_is_refused_and_its_report_is_shown(mh, project, fake_agent, monkeypatch):
    add_fake_host(cited(project), fake_agent)
    monkeypatch.setenv("FAKE_RESULT", quoting(INVENTED) + "\nVERDICT: pass\n")
    r = mh("review", "c", "--via", "fake")
    assert r.code == 2 and "is not in `refs/book.txt`" in r.err and evidence.load(project) == {}
    assert "The second smallest eigenvalue" in r.out  # what it wrote is not lost


def test_a_headless_referee_with_a_found_quote_is_recorded(mh, project, fake_agent, monkeypatch):
    add_fake_host(cited(project), fake_agent)
    monkeypatch.setenv("FAKE_RESULT", quoting(REAL) + "\nVERDICT: pass\n")
    r = mh("review", "c", "--via", "fake")
    assert r.code == 0 and "quoted passages found in `refs/book.txt`: 1 of 1." in body(project)
