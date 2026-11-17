import re

import pytest

from conftest import computation, lemma, record_review, write_node
from mathharness import mdlite, view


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
