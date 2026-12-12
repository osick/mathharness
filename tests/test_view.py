import base64
import http.client
import json
import re
import socket
import threading
from html import unescape

import pytest

from conftest import PROBLEM_TEXT, computation, lean_node, lemma, record_review, write_node
from mathharness import hosts, journal, mdlite, model, view


# --- mdlite -------------------------------------------------------------------------------------------------------------------------------
def test_math_passes_through_untouched_and_is_not_markdown():
    out = mdlite.to_html(r"Let $a_1 *x* _y_ <b>$ and $$\sum_i x_i$$ ok")
    assert "$a_1 *x* _y_" in out and "<b>" not in out
    assert "<em>" not in out and "<strong>" not in out
    assert r'<span class="math display">$$\sum_i x_i$$</span>' in out


def test_inline_math_with_html_special_characters_is_escaped_not_executed():
    out = mdlite.to_html("Then $a < b & c > d$ holds.")
    assert "<b" not in out and "&lt;" in out and "&amp;" in out


def test_dollar_inside_code_is_not_math():
    out = mdlite.to_html("Price `$5 and $6` is fine, and\n\n```\n$x$ $$y$$\n```")
    assert "<code>$5 and $6</code>" in out and 'class="math' not in out


def test_raw_html_is_escaped():
    out = mdlite.to_html("<script>alert(1)</script> & <b>x</b> <img src=x onerror=y>")
    assert "<script" not in out and "<b>" not in out and "<img" not in out
    assert "&lt;script&gt;" in out and "&amp;" in out


def test_javascript_links_are_dropped_and_https_links_kept():
    out = mdlite.to_html("[bad](javascript:alert(1)) [ok](https://e.org/a) [data](data:text/html,x) [vb](JaVaScRiPt:x)")
    assert "javascript:" not in out.lower() and "data:text" not in out
    assert '<a href="https://e.org/a" rel="noopener noreferrer">ok</a>' in out
    assert "bad" in out and "vb" in out  # the text stays


@pytest.mark.parametrize("text,needle", [
    ("# H1", "<h1>H1</h1>"), ("## H2", "<h2>H2</h2>"), ("**b** and *e*", "<strong>b</strong> and <em>e</em>"),
    ("- a\n- b", "<ul>"), ("1. x\n2. y", "<ol><li>x</li><li>y</li></ol>"),
    ("| a | b |\n|---|---|\n| 1 | 2 |", "<th>a</th><th>b</th>"), ("```py\nx<1\n```", '<pre><code class="language-py">x&lt;1</code></pre>'),
])
def test_blocks_and_inline_markup(text, needle):
    assert needle in mdlite.to_html(text)


def test_nested_lists():
    out = mdlite.to_html("- a\n  - inner\n- b")
    assert out.count("<ul>") == 2


def test_level_shift_demotes_headings():
    assert "<h3>T</h3>" in mdlite.to_html("# T", level_shift=2)


def test_empty_text_is_empty():
    assert mdlite.to_html("") == ""


def test_links_without_a_map_show_the_id_and_are_marked_bare():
    out = mdlite.to_html("See [[a]] and [[b|the b]].")
    assert 'data-ref="a" data-bare="1">a</a>' in out and 'data-ref="b">the b</a>' in out and 'href="#s-a"' in out


def test_links_with_a_map_show_titles_and_mark_missing_ones():
    links = {"a": {"kind": "lemma", "title": "Lemma A", "tip": "tip a"}, "d": {"kind": "definition", "title": "Even number", "tip": "t"}}
    out = mdlite.to_html("See [[a]], [[d]] and [[ghost|the ghost]].", links=links)
    assert ">Lemma A</a>" in out and 'class="ref term"' in out and 'class="ref missing"' in out and "not in the blueprint" in out


def test_a_link_in_code_is_not_a_link():
    assert "data-ref" not in mdlite.to_html("Write `[[a]]` like this.")


def test_the_placeholder_marks_in_user_text_cannot_inject_content():
    out = mdlite.to_html("a \x01 b \x00 c $x$")
    assert "\x01" not in out


def test_inline_renders_a_title_without_a_paragraph():
    out = mdlite.inline("A *nice* $x_1$ title")
    assert "<p>" not in out and "<em>nice</em>" in out and "$x_1$" in out


# --- view.build -----------------------------------------------------------------------------------------------------------------------------------
@pytest.fixture
def viewed(accepted):
    write_node(accepted, "d", "definition", title="The square grid", body="A grid $G_{n}$ with `code` & <b>tags</b>.")
    lemma(accepted, "l1", statement="Claim over [[d]].", title="Claim number one")
    write_node(accepted, "main", "theorem", title="The main theorem", body="Main.\n\n## Proof\nBy [[l1]].")
    record_review(accepted, "l1")
    computation(accepted, "c", title="A computation")
    return accepted


def resource_urls(html: str) -> list[str]:
    urls = []
    for tag in re.findall(r"<(?:script|link|img|iframe|source)\b[^>]*>", html, re.I):
        urls += re.findall(r"""\b(?:src|href)\s*=\s*["']([^"']*)["']""", tag, re.I)
    return urls


def test_build_writes_index_html_with_the_statement_titles(viewed):
    out = view.build(viewed)
    assert out == viewed.root / ".mh" / "view" / "index.html" and out.is_file()
    html = out.read_text(encoding="utf-8")
    for title in ("The square grid", "Claim number one", "The main theorem", "A computation", "Eigenvalues of lattices"):
        assert title in html


def test_build_page_has_no_remote_resources(viewed):
    html = view.build(viewed).read_text(encoding="utf-8")
    urls = resource_urls(html)
    assert urls and not [u for u in urls if re.match(r"(?:https?:)?//", u)], urls
    assert not re.search(r"""(?:src|href)\s*=\s*["']https?://""", html)
    assert not re.search(r"url\(\s*['\"]?https?://", html)


def test_only_a_served_page_asks_for_new_versions(viewed):
    # A page built once and put on a web server (GitHub Pages) has no `version` beside it: it must not ask.
    html = view.build(viewed).read_text(encoding="utf-8")
    assert '"live":false' in html
    assert "if (D.live && /^https?:$/.test(location.protocol))" in html


def test_build_copies_the_katex_folder(viewed):
    out = view.build(viewed)
    katex = out.parent / "katex"
    assert (katex / "katex.min.js").is_file() and (katex / "katex.min.css").is_file() and any((katex / "fonts").iterdir())
    assert any("katex" in u for u in resource_urls(out.read_text(encoding="utf-8")))


def test_build_escapes_user_html_in_statements(viewed):
    html = view.build(viewed).read_text(encoding="utf-8")
    assert "<b>tags</b>" not in html


def test_build_to_another_folder_and_twice(viewed, tmp_path):
    a = view.build(viewed, tmp_path / "site")
    b = view.build(viewed, tmp_path / "site")
    assert a == b == tmp_path / "site" / "index.html" and a.is_file()
    assert not (tmp_path / "site" / ".index.html.tmp").exists()


def test_build_of_an_empty_project(project):
    out = view.build(project)
    html = out.read_text(encoding="utf-8")
    assert out.is_file() and "Eigenvalues of lattices" in html
    assert not [u for u in resource_urls(html) if re.match(r"(?:https?:)?//", u)]


def test_build_does_not_change_the_project_record(viewed):
    before = {p: p.read_bytes() for p in viewed.root.rglob("*") if p.is_file() and ".mh" not in p.parts and ".git" not in p.parts}
    view.build(viewed)
    after = {p: p.read_bytes() for p in viewed.root.rglob("*") if p.is_file() and ".mh" not in p.parts and ".git" not in p.parts}
    assert before == after


def test_single_file_page_is_self_contained(viewed, tmp_path):
    out = view.build(viewed, tmp_path / "one", single=True)
    html = out.read_text(encoding="utf-8")
    assert not (tmp_path / "one" / "katex").exists()
    assert "The main theorem" in html and not [u for u in resource_urls(html) if "katex" in u or u.startswith("http")]


def test_cli_view_writes_the_page(mh, viewed):
    r = mh("view")
    assert r.code == 0 and r.out.startswith("The page: ") and r.out.strip().endswith("index.html")


def test_cli_view_single_file(mh, viewed, tmp_path):
    r = mh("view", "--single-file", "--out", str(tmp_path / "s"))
    assert r.code == 0 and (tmp_path / "s" / "index.html").is_file()


# --- what the page says about a project -------------------------------------------------------------------------------------------
def page(project) -> str:
    return view.build(project).read_text(encoding="utf-8")


def section(html: str, name: str) -> str:
    """The section of the page with this id, or "" when the page has none."""
    m = re.search(rf'<section id="{name}".*?</section>', html, re.S)
    return m.group(0) if m else ""


def card(html: str, node_id: str) -> str:
    m = re.search(rf'<article class="[^"]*" id="s-{node_id}".*?</article>', html, re.S)
    assert m, f"no card for {node_id}"
    return m.group(0)


def words(fragment: str) -> str:
    """What a reader sees of a piece of the page: the text without the tags."""
    text = re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()
    return re.sub(r" ([.,;:])", r"\1", text)


def drawing(html: str, which: str = "shown") -> dict:
    """The boxes, arrows and captions of the drawing in a page: the one shown at first, or (`which="all"`) the one with
    every statement that the page keeps for the "Everything" button."""
    start = html.index('<template id="graph-all">' if which == "all" else '<div class="graph" id="graph"')
    svg = html[start:html.index("</svg>", start)]
    boxes = {}
    for classes, node_id, x, y in re.findall(r'<g class="(node[^"]*)" data-id="([^"]*)" transform="translate\(([\d.]+),([\d.]+)\)"', svg):
        title = re.search(rf'data-id="{re.escape(node_id)}".*?<text class="ttl"[^>]*>(.*?)</text>', svg, re.S)
        boxes[node_id] = {"classes": classes.split(), "x": float(x), "y": float(y),
                          "lines": [unescape(t) for t in re.findall(r"<tspan[^>]*>(.*?)</tspan>", title.group(1))]}
    arrows = {(s, t): d for s, t, d in re.findall(r'<path class="e" data-s="([^"]*)" data-t="([^"]*)" d="([^"]*)"', svg)}
    captions = [unescape(t) for t in re.findall(r'<text class="loose-label"[^>]*>(.*?)</text>', svg)]
    return {"boxes": boxes, "arrows": arrows, "captions": captions}


def overlapping(boxes: dict) -> list[tuple[str, str]]:
    ids = sorted(boxes)
    return [(a, b) for i, a in enumerate(ids) for b in ids[i + 1:]
            if abs(boxes[a]["x"] - boxes[b]["x"]) < view.BOX_W and abs(boxes[a]["y"] - boxes[b]["y"]) < view.BOX_H]


@pytest.fixture
def days(monkeypatch):
    """Journal entries written in a test are dated on successive days, from 1 March 2030."""
    day = iter(range(1, 29))
    monkeypatch.setattr(journal, "now", lambda: f"2030-03-{next(day):02d}T09:30:00Z")


def test_an_open_question_is_shown_under_needs_you_with_the_command_that_answers_it(viewed, days):
    assert section(page(viewed), "needs") == ""
    journal.add(viewed, "question", "Which norm is meant?", "The sup norm or the $L^2$ norm?", nodes=["l1"], blocking=True)
    journal.add(viewed, "question", "May the grid be infinite?")
    html = page(viewed)
    needs = section(html, "needs")
    text = words(needs)
    assert text.startswith("Needs you 2") and '<a href="#needs">Needs you <span class="n">2</span></a>' in html
    assert "Question 1 Which norm is meant? asked 1 Mar 2030" in text and "The sup norm or the $L^2$ norm?" in text
    assert 'mh answer 1 "..."' in text and 'mh answer 2 "..."' in text
    assert "Question 2 May the grid be infinite? asked 2 Mar 2030" in text
    assert text.count("An unattended run waits for this") == 1  # only the first question holds a run up
    assert "About: Claim number one" in text and text.count("About:") == 1


def test_an_answered_question_moves_from_needs_you_to_the_journal(viewed, days):
    asked = journal.add(viewed, "question", "Which norm is meant?", "The sup norm or the $L^2$ norm?", nodes=["l1"])
    other = journal.add(viewed, "question", "May the grid be infinite?")
    journal.answer(viewed, asked, "The sup norm.", "human:alice")
    journal.answer(viewed, other, "No, finite grids only.", "agent-b")
    html = page(viewed)
    assert section(html, "needs") == ""
    text = words(section(html, "journal"))
    assert "You answered on 3 Mar 2030: The sup norm." in text and "agent-b answered on 4 Mar 2030: No, finite grids only." in text
    assert "the question's context The sup norm or the $L^2$ norm?" in text and text.count("the question's context") == 1
    assert "About: Claim number one" in text


def test_the_journal_lists_notes_and_decisions_newest_first(viewed, days):
    assert section(page(viewed), "journal") == ""
    journal.add(viewed, "note", "Small cases computed", "Up to $n = 6$ by hand.")
    journal.add(viewed, "decision", "Work with the sup norm", nodes=["l1", "main"])
    journal.add(viewed, "note", "Nothing more to say")
    html = page(viewed)
    text = words(section(html, "journal"))
    assert text.index("Nothing more to say") < text.index("Work with the sup norm") < text.index("Small cases computed")
    assert "3 Mar 2030 · note Nothing more to say" in text and "2 Mar 2030 ! decision Work with the sup norm" in text
    assert "Up to $n = 6$ by hand." in text and "About: Claim number one, The main theorem" in text
    assert '<a href="#journal">Journal</a>' in html


def test_dead_ends_show_why_they_died_and_what_would_reopen_them(viewed, days):
    assert section(page(viewed), "dead-ends") == ""
    journal.add(viewed, "dead-end", "Diagonalise directly", "We wrote the matrix out for $n = 3$.",
                why="the boundary terms do not cancel", reopen_if="a sharper form of [[l1]]", nodes=["main", "ghost"])
    journal.add(viewed, "dead-end", "Guess the eigenvectors")
    html = page(viewed)
    dead = section(html, "dead-ends")
    text = words(dead)
    assert text.startswith("Dead ends 2") and text.index("Guess the eigenvectors") < text.index("Diagonalise directly")
    assert "Why it died the boundary terms do not cancel" in text and text.count("Why it died") == 1
    assert "Would reopen it a sharper form of Claim number one" in text
    assert "We wrote the matrix out for $n = 3$." in text and "About: The main theorem, ghost" in text
    assert 'data-ref="ghost" title="not in the blueprint">ghost</a>' in dead
    assert section(html, "journal") == ""  # dead ends have their own section


def test_a_journal_entry_with_an_unreadable_date_shows_it_as_written(viewed):
    viewed.journal_dir.mkdir(exist_ok=True)
    (viewed.journal_dir / "a.md").write_text("---\nkind: note\ntitle: Dated by hand\nat: early in March\n---\n", encoding="utf-8")
    (viewed.journal_dir / "b.md").write_text("---\nkind: note\ntitle: Not dated at all\n---\n", encoding="utf-8")
    text = words(section(page(viewed), "journal"))
    assert "early in March · note Dated by hand" in text and "· note Not dated at all" in text


def test_the_runs_table_lists_each_unattended_run_and_the_totals(viewed, monkeypatch):
    assert section(page(viewed), "runs") == "" and "Unattended runs" not in page(viewed)
    monkeypatch.setattr(hosts, "now", lambda: "2030-03-01T10:00:00Z")
    hosts.book(viewed, hosts.Result(model="opus", usd=1.25, seconds=2400), what="cycle 1", host="claude", solid=[1, 2],
               route=[4, 4], summary="proved <l1>")
    hosts.book(viewed, hosts.Result(usd=0.5, seconds=1200, error="stopped after 20 minutes"), what="cycle 2", host="claude",
               solid=[2, 2], route=[4, 5])
    with open(viewed.journal_dir / "runs.jsonl", "a", encoding="utf-8") as f:
        f.write("a line that was cut off {\n")
    html = page(viewed)
    runs = section(html, "runs")
    rows = [words(r) for r in re.findall(r"<tr.*?</tr>", runs, re.S)]
    assert rows == ["Date Model Minutes Cost Solid before → after",
                    "1 Mar 2030, 10:00 UTC claude · opus 40 $1.25 1/4 → 2/4",
                    "1 Mar 2030, 10:00 UTC claude stopped after 20 minutes 20 $0.50 2/4 → 2/5",
                    "2 runs 60 $1.75"]
    assert runs.count('class="num moved"') == 1 and 'title="proved &lt;l1&gt;"' in runs  # the run that made a statement solid
    assert "Unattended runs: 2, 1.0 h, $1.75" in words(html)


def test_a_review_run_is_listed_with_its_cost_and_counted_in_the_totals(viewed, monkeypatch):
    monkeypatch.setattr(hosts, "now", lambda: "2030-03-01T10:00:00Z")
    hosts.book(viewed, hosts.Result(model="opus", usd=1.25, seconds=2400), what="cycle 1", host="claude", solid=[1, 2], route=[4, 4])
    hosts.book(viewed, hosts.Result(model="sonnet", usd=0.4, seconds=120), what="review l1", host="claude")  # as `mh review` books it
    runs = section(page(viewed), "runs")
    rows = [words(r) for r in re.findall(r"<tr.*?</tr>", runs, re.S)]
    assert rows[2].startswith("1 Mar 2030, 10:00 UTC claude · sonnet 2 $0.40") and rows[3] == "2 runs 42 $1.65"
    assert runs.count('class="num moved"') == 1  # the review run moved nothing


def test_a_problem_that_is_not_written_yet_is_said_to_be_empty(project):
    project.problem_path.write_text("# Eigenvalues of lattices\n", encoding="utf-8")
    assert "PROBLEM.md is empty: the problem has not been written down yet." in words(section(page(project), "problem"))


def test_the_problem_is_marked_accepted_until_its_text_changes(accepted):
    assert "accepted as written" in words(section(page(accepted), "problem"))
    accepted.problem_path.write_text(PROBLEM_TEXT + "\nAnd of the torus?\n", encoding="utf-8")
    text = words(section(page(accepted), "problem"))
    assert "not accepted yet, or changed since: mh problem accept" in text and "And of the torus?" in text


def test_statements_without_the_goal_are_all_shown_and_the_page_says_the_goal_is_missing(accepted):
    lemma(accepted, "a", title="First step")
    lemma(accepted, "b", statement="By [[a]].", title="Second step")
    html = page(accepted)
    assert "Not written yet: the statement that answers the problem belongs in blueprint/main.md." in words(html)
    assert "No route to the goal yet: no statement on it." in words(html)
    route = section(html, "route")
    assert "The goal is not in the blueprint yet, so there is no route; here is everything that has been written." in words(route)
    assert set(drawing(route)["boxes"]) == {"a", "b"} and "Route to the goal" not in route


def test_a_goal_that_nothing_is_linked_to_is_drawn_with_everything_else(accepted):
    write_node(accepted, "main", "theorem", title="The main theorem", body="Main.")
    lemma(accepted, "a", title="First step")
    lemma(accepted, "b", title="Second step")
    html = page(accepted)
    route = section(html, "route")
    assert "The goal has no route yet: none of the 2 statements below is linked from it" in words(route)
    boxes = drawing(route)["boxes"]
    assert set(boxes) == {"main", "a", "b"} and "goal" in boxes["main"]["classes"] and "goal" not in boxes["a"]["classes"]
    assert "the goal has no route yet, and 2 statement(s) exist beside it" in words(section(html, "next"))


def test_a_solid_goal_is_announced_and_nothing_is_left_to_do(accepted):
    write_node(accepted, "main", "definition", title="The answer", body="It is $4$.")
    html = page(accepted)
    assert "✔ The goal is solid: it and everything it rests on is checked." in words(html)
    assert "1 of 1 statements on the route to the goal are solid." in words(html)
    assert section(html, "next") == "" and '<a href="#next">' not in html


def test_more_than_six_next_steps_are_folded_away(accepted):
    for i in range(1, 9):
        lemma(accepted, f"l{i}", title=f"Step {i}")
    write_node(accepted, "main", "theorem", title="The main theorem",
               body="Main.\n\n## Proof\nBy " + ", ".join(f"[[l{i}]]" for i in range(1, 9)) + ".")
    nxt = section(page(accepted), "next")
    steps = re.findall(r"<li( class=\"more\" hidden)?>", nxt)
    assert len(steps) == 9 and steps.count("") == 6  # eight lemmas and the theorem to review, six of them shown
    assert '<button type="button" class="linkish" id="more-next">and 3 more</button>' in nxt


def test_a_statement_file_that_cannot_be_read_is_shown_as_broken(viewed):
    (viewed.blueprint_dir / "torn.md").write_text("---\nkind: lemma\nkind: lemma\n---\nA claim.\n", encoding="utf-8")
    torn = card(page(viewed), "torn")
    assert 'class="card st-open broken"' in torn
    assert "This file could not be read as a statement. Repair it and run mh check." in words(torn)
    assert "blueprint/torn.md: line 3: 'kind' appears twice" in words(torn)
    assert "No statement written yet." in words(torn)


def test_a_cited_result_shows_its_source_and_other_statements_list_theirs_among_the_facts(viewed):
    write_node(viewed, "weyl", "cited", title="Weyl's inequality", body="Eigenvalues move by at most the norm.",
               source="H. Weyl, *Math. Ann.* 71 (1912)", ref="Satz 1")
    lemma(viewed, "folk", title="A folklore bound", source="Lecture notes, 2029")
    html = page(viewed)
    assert '<p class="source"><span class="k">Source</span> H. Weyl, <em>Math. Ann.</em> 71 (1912)</p>' in card(html, "weyl")
    assert "<dt>Source</dt>" not in card(html, "weyl")
    assert "<dt>Source</dt><dd>Lecture notes, 2029</dd>" in card(html, "folk")


def test_a_statement_with_a_lean_proof_names_its_declarations(viewed):
    lean_node(viewed, "formal", ["Lattice.spectrum", "Lattice.bound"], title="The formal statement")
    assert "<dt>Lean</dt><dd><code>Lattice.spectrum</code> <code>Lattice.bound</code></dd>" in card(page(viewed), "formal")


def test_a_link_to_a_statement_that_is_not_written_is_listed_as_missing(viewed):
    lemma(viewed, "hopeful", statement="Follows from [[ghost]] and [[d]].", title="A hopeful claim")
    facts = card(page(viewed), "hopeful")
    assert "Missing ghost used, but not in the blueprint" in words(facts)
    assert 'title="not in the blueprint: write blueprint/ghost.md">ghost</span>' in facts
    assert re.search(r"Uses \S+ The square grid Missing ghost", words(facts))


def test_a_reviewed_statement_on_unchecked_ground_says_what_is_not_solid(accepted):
    lemma(accepted, "base", title="The base case")
    lemma(accepted, "step", statement="Given [[base]], the next case.", title="The induction step")
    write_node(accepted, "main", "theorem", title="The main theorem", body="Main.\n\n## Proof\nBy [[step]].")
    record_review(accepted, "step")
    step = card(page(accepted), "step")
    assert 'data-status="reviewed"' in step and 'class="solid-word"' not in step
    assert re.search(r"rests on what is not solid yet: \S+ The base case", words(step))


def test_other_sections_of_a_statement_are_shown_and_long_texts_start_closed(accepted):
    long_text = "We compare the two sums term by term. " * 40
    write_node(accepted, "main", "theorem", title="The main theorem", body=(
        "Main.\n\n## Proof\n" + long_text + "\n\n## Plan\nFirst the *base case*, then induct.\n\n## Remarks\n\n## History\n" + long_text))
    main = card(page(accepted), "main")
    assert '<details class="proof" id="p-main">' in main  # longer than a screen: closed until asked for
    assert re.search(r'<details class="section sec-plan" id="x-main-\d" open>', main)
    assert "Plan First the base case, then induct." in words(main) and "<em>base case</em>" in main
    assert re.search(r'<details class="section sec-history" id="x-main-\d">', main)
    assert "sec-remarks" not in main and "Remarks" not in words(main)  # an empty section is left out


def test_a_short_proof_is_open_and_ends_with_the_end_of_proof_mark(accepted):
    write_node(accepted, "main", "theorem", title="The main theorem", body="Main.\n\n## Proof\nClear.")
    lemma(accepted, "cases", proof="Two cases:\n\n- $n$ even\n- $n$ odd")
    html = page(accepted)
    mark = '<span class="qed" aria-label="end of proof">∎</span>'
    assert '<details class="proof" id="p-main" open>' in card(html, "main") and f"Clear.{mark}</p>" in card(html, "main")
    assert f'</ul><p class="qed-line">{mark}</p>' in card(html, "cases")  # after a list the mark gets its own line


def test_a_status_this_version_does_not_know_is_shown_under_its_name(viewed):
    snap = model.snapshot(viewed)
    for n in snap["nodes"]:
        if n["id"] == "c":
            n["status"] = n["status_text"] = "stale"
    html = view.render(snap)
    assert '<span class="chip st-invalid"' in card(html, "c") and "! stale" in words(card(html, "c"))
    assert '<button type="button" class="fchip st-invalid" data-status="stale" aria-pressed="false">stale <span class="n">1</span>' in html
    assert "st-invalid" in drawing(html, "all")["boxes"]["c"]["classes"]


def test_render_dates_the_page_itself_when_the_snapshot_carries_no_time(viewed):
    snap = model.snapshot(viewed)
    assert "Generated 9 Feb 2031, 07:05 UTC" in words(view.render({**snap, "generated_at": "2031-02-09T07:05:00Z"}))
    del snap["generated_at"]
    assert re.search(r"Generated \d{1,2} \w{3} \d{4}, \d\d:\d\d UTC", words(view.render(snap)))


# --- one file, and KaTeX ----------------------------------------------------------------------------------------------------------
def test_single_file_page_carries_katex_and_its_fonts_inside(viewed, tmp_path):
    html = view.build(viewed, tmp_path / "one", single=True).read_text(encoding="utf-8")
    fonts = list((view.KATEX_SRC / "fonts").glob("*.woff2"))
    assert fonts and html.count("data:font/woff2;base64,") == len(fonts) and "url(fonts/" not in html
    assert (view.KATEX_SRC / "katex.min.js").read_text(encoding="utf-8")[:200] in html and "katex/katex.min" not in html
    assert [p.name for p in (tmp_path / "one").iterdir()] == ["index.html"]


@pytest.fixture
def small_katex(tmp_path, monkeypatch):
    """A stand-in for the vendored KaTeX folder: two faces, the font file of the second one missing."""
    src = tmp_path / "katex-src"
    (src / "fonts").mkdir(parents=True)
    (src / "fonts" / "Main.woff2").write_bytes(b"main font")
    face = '@font-face{{font-family:{0};src:url(fonts/{0}.woff2) format("woff2"),url(fonts/{0}.woff) format("woff"),url(fonts/{0}.ttf) format("truetype")}}'
    (src / "katex.min.css").write_text(face.format("Main") + face.format("Lost") + ".katex{font:normal 1.21em Main}", encoding="utf-8")
    (src / "katex.min.js").write_text('var katex={close:"</script>"};', encoding="utf-8")
    monkeypatch.setattr(view, "KATEX_SRC", src)
    return src


def test_single_file_page_embeds_each_font_once_and_keeps_what_it_cannot_find(viewed, tmp_path, small_katex):
    html = view.build(viewed, tmp_path / "one", single=True).read_text(encoding="utf-8")
    embedded = "url(data:font/woff2;base64," + base64.b64encode(b"main font").decode("ascii") + ') format("woff2")}'
    assert "@font-face{font-family:Main;src:" + embedded in html  # the woff and ttf fallbacks are dropped
    assert '@font-face{font-family:Lost;src:url(fonts/Lost.woff2) format("woff2")}' in html
    assert 'var katex={close:"<\\/script>"};' in html  # KaTeX's script cannot end the page's script element early


def test_folder_page_copies_katex_and_brings_a_changed_file_up_to_date(viewed, tmp_path, small_katex):
    out = view.build(viewed, tmp_path / "site")
    copied = out.parent / "katex" / "fonts" / "Main.woff2"
    assert copied.read_bytes() == b"main font"
    (small_katex / "fonts" / "Main.woff2").write_bytes(b"main font, a newer cut")
    view.build(viewed, tmp_path / "site")
    assert copied.read_bytes() == b"main font, a newer cut"


def test_without_the_katex_folder_the_page_is_still_written(viewed, tmp_path, monkeypatch):
    monkeypatch.setattr(view, "KATEX_SRC", tmp_path / "not-there")
    folder = view.build(viewed, tmp_path / "site")
    single = view.build(viewed, tmp_path / "one", single=True)
    assert "The main theorem" in folder.read_text(encoding="utf-8") and not (tmp_path / "site" / "katex").exists()
    assert "The main theorem" in single.read_text(encoding="utf-8") and "<style></style>" in single.read_text(encoding="utf-8")


# --- mh view --serve --------------------------------------------------------------------------------------------------------------
class Served:
    def __init__(self, port: int):
        self.port = port

    def get(self, path: str) -> tuple[int, dict[str, str], str]:
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        try:
            conn.request("GET", path)
            r = conn.getresponse()
            return r.status, dict(r.getheaders()), r.read().decode("utf-8")
        finally:
            conn.close()

    def version(self) -> str:
        status, _, body = self.get("/version")
        assert status == 200, body
        return json.loads(body)["version"]


@pytest.fixture
def serve(monkeypatch):
    """Start `view.serve` for a project in the background, as `mh view --serve` does; it is stopped after the test.
    Call it with the project (and a port; 0 lets the system choose one): it returns where the page is served."""
    servers, threads, results = [], [], []
    up = threading.Event()

    class Server(view.ThreadingHTTPServer):
        def __init__(self, *a, **kw):
            super().__init__(*a, **kw)
            servers.append(self)
            up.set()

        def serve_forever(self, poll_interval=0.5):
            super().serve_forever(poll_interval=0.01)  # so that stopping does not take half a second

    monkeypatch.setattr(view, "ThreadingHTTPServer", Server)

    def start(project, port: int = 0) -> Served:
        t = threading.Thread(target=lambda: results.append(view.serve(project, port=port)), daemon=True)
        t.start()
        threads.append(t)
        assert up.wait(10), "the server did not start"
        return Served(servers[-1].server_address[1])

    yield start
    for s in servers:
        s.shutdown()
    for t in threads:
        t.join(10)
    assert results == [0] * len(threads)  # Ctrl-C or a stop: either way it ends cleanly


def test_serve_shows_the_page_and_marks_it_live(viewed, serve, capsys):
    at = serve(viewed)
    status, headers, html = at.get("/")
    assert status == 200 and headers["Cache-Control"] == "no-store" and headers["Content-type"].startswith("text/html")
    assert "The main theorem" in html and '<span class="live"' in html and '"live":true' in html
    assert at.get("/index.html")[2] == html
    assert f"The page: http://127.0.0.1:{at.port}/\nIt follows the work" in capsys.readouterr().out


def test_serve_follows_the_work_the_version_changes_and_the_page_is_rebuilt(viewed, serve):
    at = serve(viewed)
    before = at.version()
    assert at.version() == before and f'data-version="{before}"' in at.get("/")[2]  # nothing changed: the same page
    lemma(viewed, "l1", statement="Claim over [[d]], now sharper.", title="Claim number one, sharpened")
    after = at.version()
    assert after != before
    html = at.get("/")[2]
    assert "Claim number one, sharpened" in html and f'data-version="{after}"' in html


def test_serve_rebuilds_the_page_when_it_is_asked_for_without_asking_for_the_version_first(viewed, serve):
    at = serve(viewed)
    lemma(viewed, "new", title="A statement written while the page was open")
    assert "A statement written while the page was open" in at.get("/")[2]


def test_serve_gives_out_the_page_and_katex_and_refuses_other_addresses(viewed, serve):
    at = serve(viewed)
    (viewed.state_dir / "view" / "notes.txt").write_text("not for the browser", encoding="utf-8")
    status, headers, css = at.get("/katex/katex.min.css?v=1")
    assert status == 200 and ".katex" in css and headers["Cache-Control"] == "no-store"
    for path in ("/notes.txt", "/../../mh.toml", "/blueprint/main.md", "/favicon.ico"):
        assert at.get(path)[0] == 404, path


def test_serve_says_so_when_the_project_cannot_be_read_and_keeps_the_last_page(viewed, serve, monkeypatch):
    at = serve(viewed)
    good = at.get("/")[2]

    def half_written(project):
        raise ValueError("blueprint/l1.md is being written")

    monkeypatch.setattr(view, "snapshot", half_written)
    status, headers, body = at.get("/version")
    assert status == 500 and headers["Content-Type"] == "application/json"
    assert json.loads(body) == {"error": "blueprint/l1.md is being written"}
    status, _, html = at.get("/")
    assert status == 200 and html == good


def test_serve_moves_to_the_next_port_when_the_first_is_taken(viewed, serve, capsys):
    with socket.socket() as busy:
        busy.bind(("127.0.0.1", 0))
        busy.listen(1)
        taken = busy.getsockname()[1]
        at = serve(viewed, taken)
        assert taken < at.port <= taken + 9 and at.get("/")[0] == 200
    out = capsys.readouterr().out
    assert f"Port {taken} is taken; trying the next one." in out and f"The page: http://127.0.0.1:{at.port}/" in out


def test_serve_gives_up_after_ten_taken_ports(viewed, monkeypatch, capsys):
    def taken(address, handler):
        raise OSError(98, "Address already in use")

    monkeypatch.setattr(view, "ThreadingHTTPServer", taken)
    assert view.serve(viewed, port=8400) == 1
    out = capsys.readouterr().out
    assert "Port 8400 is taken; trying the next one." in out and "Port 8409 is taken." in out
    assert "No free port between 8400 and 8409. Choose another with --port." in out


def test_cli_view_serve_runs_until_ctrl_c(mh, viewed, monkeypatch):
    def ctrl_c(self, poll_interval=0.5):
        raise KeyboardInterrupt

    monkeypatch.setattr(view.ThreadingHTTPServer, "serve_forever", ctrl_c)
    r = mh("view", "--serve", "--port", "0")
    assert r.code == 0 and re.match(r"The page: http://127\.0\.0\.1:\d+/\nIt follows the work", r.out)
    assert r.out.rstrip().endswith("Stopped.")
    assert '<span class="live"' in (viewed.state_dir / "view" / "index.html").read_text(encoding="utf-8")


# --- the drawing ------------------------------------------------------------------------------------------------------------------
def test_the_route_is_drawn_with_what_is_used_above_what_uses_it(viewed):
    html = page(viewed)
    shown, everything = drawing(html), drawing(html, "all")
    assert set(shown["boxes"]) == {"d", "l1", "main"} and set(shown["arrows"]) == {("d", "l1"), ("l1", "main")}
    assert shown["boxes"]["d"]["y"] < shown["boxes"]["l1"]["y"] < shown["boxes"]["main"]["y"]
    assert shown["boxes"]["l1"]["lines"] == ["Claim number one"]
    assert set(everything["boxes"]) == {"d", "l1", "main", "c"} and "off" in everything["boxes"]["c"]["classes"]
    assert everything["captions"] == ["Connected to nothing else shown"]
    assert everything["boxes"]["c"]["y"] > everything["boxes"]["main"]["y"] and not overlapping(everything["boxes"])


def test_an_arrow_past_the_statements_between_runs_straight_through_their_row(accepted):
    write_node(accepted, "d", "definition", title="The square grid", body="A grid.")
    lemma(accepted, "a", statement="First, from [[d]].")
    lemma(accepted, "b", statement="Then, from [[a]].")
    write_node(accepted, "main", "theorem", title="The main theorem", body="Main.\n\n## Proof\nBy [[b]] and the definition [[d]].")
    shown = drawing(page(accepted))
    boxes = shown["boxes"]
    assert boxes["d"]["y"] < boxes["a"]["y"] < boxes["b"]["y"] < boxes["main"]["y"] and not overlapping(boxes)
    assert set(shown["arrows"]) == {("d", "a"), ("a", "b"), ("b", "main"), ("d", "main")}
    long_arrow = shown["arrows"][("d", "main")]
    assert long_arrow.count("L") == 2 and "L" not in shown["arrows"][("a", "b")]  # one straight piece per row it passes
    for x, y in re.findall(r"L([\d.]+),([\d.]+)", long_arrow):  # and it passes beside the boxes of those rows, not through
        row = [b for b in ("a", "b") if boxes[b]["y"] <= float(y) <= boxes[b]["y"] + view.BOX_H]
        assert row and all(not boxes[b]["x"] <= float(x) <= boxes[b]["x"] + view.BOX_W for b in row)


def test_a_circular_argument_is_still_drawn_with_both_arrows(accepted):
    lemma(accepted, "a", statement="Holds by [[b]].")
    lemma(accepted, "b", statement="Holds by [[a]].")
    write_node(accepted, "main", "theorem", title="The main theorem", body="Main.\n\n## Proof\nBy [[a]].")
    shown = drawing(page(accepted))
    assert set(shown["boxes"]) == {"a", "b", "main"} and not overlapping(shown["boxes"])
    assert {("a", "b"), ("b", "a"), ("a", "main")} == set(shown["arrows"])


def test_a_definition_used_throughout_sits_on_top_and_its_arrows_are_left_out(accepted):
    write_node(accepted, "grid", "definition", title="The square grid", body="A grid.")
    for i in range(1, 10):
        lemma(accepted, f"l{i}", statement=f"Case {i} of [[grid]].", title=f"Case {i}")
    write_node(accepted, "main", "theorem", title="The main theorem",
               body="Main.\n\n## Proof\nBy " + ", ".join(f"[[l{i}]]" for i in range(1, 10)) + ".")
    shown = drawing(page(accepted))
    boxes = shown["boxes"]
    assert len(boxes) == 11 and "hub" in boxes["grid"]["classes"] and "hub" not in boxes["l1"]["classes"]
    assert shown["captions"] == ["Definitions used throughout - their arrows are left out; point at one to see"]
    assert not [a for a in shown["arrows"] if "grid" in a] and len(shown["arrows"]) == 9
    assert all(boxes["grid"]["y"] + view.BOX_H < boxes[n]["y"] for n in boxes if n != "grid") and not overlapping(boxes)
    centre = (min(b["x"] for b in boxes.values()) + max(b["x"] for b in boxes.values())) / 2
    assert abs(boxes["grid"]["x"] - centre) < 1  # centred above the rest


def test_a_definition_used_by_a_few_statements_keeps_its_arrows(accepted):
    write_node(accepted, "grid", "definition", title="The square grid", body="A grid.")
    for i in range(1, 4):
        lemma(accepted, f"l{i}", statement=f"Case {i} of [[grid]].", title=f"Case {i}")
    write_node(accepted, "main", "theorem", title="The main theorem", body="Main.\n\n## Proof\nBy [[l1]], [[l2]], [[l3]].")
    shown = drawing(page(accepted))
    assert shown["captions"] == [] and {("grid", f"l{i}") for i in range(1, 4)} <= set(shown["arrows"])
    assert "hub" not in shown["boxes"]["grid"]["classes"] and not overlapping(shown["boxes"])


def test_many_separate_groups_of_statements_are_packed_in_rows(accepted):
    for i in range(1, 8):
        lemma(accepted, f"a{i}", title=f"Base {i}")
        lemma(accepted, f"b{i}", statement=f"From [[a{i}]].", title=f"Consequence {i}")
    lemma(accepted, "alone", title="On its own")
    shown = drawing(page(accepted))  # no goal yet: everything is drawn
    boxes = shown["boxes"]
    assert len(boxes) == 15 and not overlapping(boxes) and len(shown["arrows"]) == 7
    assert all(boxes[f"a{i}"]["y"] < boxes[f"b{i}"]["y"] and boxes[f"a{i}"]["x"] == boxes[f"b{i}"]["x"] for i in range(1, 8))
    assert len({boxes[f"a{i}"]["y"] for i in range(1, 8)}) == 2  # seven groups do not fit side by side: a second row
    assert shown["captions"] == ["Connected to nothing else shown"]
    assert boxes["alone"]["y"] > max(boxes[f"b{i}"]["y"] for i in range(1, 8))


def test_a_long_title_is_cut_to_two_lines_in_its_box_and_kept_whole_in_the_card(accepted):
    title = "On the pseudopseudohypoparathyroidism-like behaviour of the eigenvalues of every sufficiently large square grid graph"
    write_node(accepted, "main", "theorem", title=title, body="Main.")
    html = page(accepted)
    lines = drawing(html)["boxes"]["main"]["lines"]
    assert len(lines) == 2 and all(len(line) <= 29 for line in lines)
    assert lines[0] == "On the" and lines[1].endswith("…") and lines[1].startswith("pseudopseudohypoparathyroidi")
    assert title in words(card(html, "main"))


def test_a_title_of_one_very_long_word_is_broken_with_a_hyphen(accepted):
    write_node(accepted, "main", "theorem", title="Eigenwertverteilungsabschaetzungssatz for grids", body="Main.")
    lines = drawing(page(accepted))["boxes"]["main"]["lines"]
    assert lines == ["Eigenwertverteilungsabschaet-", "zungssatz for grids"]


def test_layout_untangles_arrows_that_would_cross_in_the_given_order():
    lay = view.layout(["x", "y", "a", "b"], {"x": ["b"], "y": ["a"]})  # as given: a left of b, x left of y - the arrows cross
    at = lay["nodes"]
    assert at["a"][1] == at["b"][1] < at["x"][1] == at["y"][1]
    assert (at["a"][0] < at["b"][0]) == (at["y"][0] < at["x"][0])
    assert abs(at["a"][0] - at["b"][0]) >= view.BOX_W + view.GAP_X and abs(at["x"][0] - at["y"][0]) >= view.BOX_W + view.GAP_X
    assert at["a"][0] == pytest.approx(at["y"][0]) and at["b"][0] == pytest.approx(at["x"][0])  # each straight below what it uses


def test_layout_puts_a_statement_connected_to_nothing_in_a_row_below():
    lay = view.layout(["goal", "lemma", "definition", "alone", "apart"], {"goal": ["lemma"], "lemma": ["definition", "elsewhere"]})
    at = lay["nodes"]
    assert at["definition"][1] < at["lemma"][1] < at["goal"][1] < at["alone"][1] == at["apart"][1]
    assert [(d, u) for d, u, _ in lay["edges"]] == [("lemma", "goal"), ("definition", "lemma")]  # what is not shown has no arrow
    assert at["apart"][0] - at["alone"][0] == view.BOX_W + view.GAP_X
    assert lay["w"] >= at["apart"][0] + view.BOX_W / 2 and lay["h"] >= at["alone"][1] + view.BOX_H


# --- small faults the tests above brought to light -----------------------------------------------------------------------------
def test_the_runs_table_says_what_a_run_was_when_it_was_not_a_cycle(viewed, monkeypatch):
    monkeypatch.setattr(hosts, "now", lambda: "2030-03-01T10:00:00Z")
    hosts.book(viewed, hosts.Result(model="opus", usd=0.2, seconds=120), what="review l1", host="claude")
    runs = section(page(viewed), "runs")
    rows = [words(r) for r in re.findall(r"<tr.*?</tr>", runs, re.S)]
    assert rows == ["Date Model Minutes Cost Solid before → after",
                    "1 Mar 2030, 10:00 UTC claude · opus 2 $0.20 review l1",
                    "1 run 2 $0.20"]
    assert "every run the harness started" in words(runs).lower()


def test_a_section_title_of_two_words_is_one_class(accepted):
    write_node(accepted, "main", "theorem", title="The main theorem", body="Main.\n\n## Proof\nClear.\n\n## Open questions\nWhy?")
    assert re.search(r'<details class="section sec-open-questions" id="x-main-\d"', card(page(accepted), "main"))


def test_serve_cannot_be_walked_around_to_other_files(viewed, serve):
    at = serve(viewed)
    (viewed.state_dir / "view" / "notes.txt").write_text("not for the browser", encoding="utf-8")

    def ask(method: str, path: str) -> int:
        conn = http.client.HTTPConnection("127.0.0.1", at.port, timeout=10)
        try:
            conn.request(method, path)
            r = conn.getresponse()
            r.read()
            return r.status
        finally:
            conn.close()

    for path in ("/katex/../notes.txt", "/index.html/../notes.txt", "/katex/%2e%2e/notes.txt", "/katex/", "/katex"):
        assert ask("GET", path) == 404, path
    assert ask("HEAD", "/notes.txt") == 404 and ask("HEAD", "/katex/../notes.txt") == 404
    assert ask("HEAD", "/") == 200 and ask("HEAD", "/katex/katex.min.css") == 200


def test_serve_with_a_port_that_does_not_exist_says_so(viewed, capsys):
    assert view.serve(viewed, port=70000) == 2
    assert "between 1 and 65535" in capsys.readouterr().out


def test_serve_starts_without_asking_the_network_for_the_name_of_this_machine(viewed, serve, monkeypatch):
    # seen in CI on macOS: Python's HTTP server looks up the host's name when it starts, which there can take
    # longer than ten seconds; the page is served on 127.0.0.1 and needs no name
    def lookup(*args, **kwargs):
        raise AssertionError("the name of the machine was looked up")

    monkeypatch.setattr(socket, "getfqdn", lookup)
    at = serve(viewed)
    assert at.get("/")[0] == 200
