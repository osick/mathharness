import pytest

from mathharness import frontmatter as fm
from mathharness.frontmatter import FrontmatterError


def roundtrip(meta):
    return fm.parse(fm.dump(meta))[0]


@pytest.mark.parametrize("value", [
    "plain", "two words", "path/to/file.py", "a-b_c.d", "user@host", "",
    "with: colon", 'with "double" quotes', "it's", "back\\slash", "ends with backslash\\", '\\"', "# not a comment",
    "[not, a list]", "{not: a map}", "true", "false", "123", "-5", "1.5", "  padded  ", "ünïcode é ∑", "- dash first",
    "a # b", "x,y",
])
def test_string_scalar_roundtrips(value):
    assert roundtrip({"k": value}) == {"k": value}


@pytest.mark.parametrize("value", [0, 7, -3, 600, True, False])
def test_int_and_bool_roundtrip_with_their_type(value):
    out = roundtrip({"k": value})["k"]
    assert out == value and type(out) is type(value)


@pytest.mark.parametrize("items", [
    [], ["a"], ["a", "b", "c"], ["with space", "x,y", "q: r"], [1, 2], [True, "x"], ["it's", "plain"],
    ["Foo.bar", "Foo.baz'"], ["ünï"], ["back\\"],
])
def test_inline_list_roundtrips(items):
    assert roundtrip({"k": items}) == {"k": items}


def test_long_list_is_written_as_block_and_roundtrips():
    items = [f"Lattice.some_long_declaration_name_{i}" for i in range(8)]
    text = fm.dump({"lean": items})
    assert "lean:\n  - Lattice.some_long_declaration_name_0" in text
    assert fm.parse(text)[0] == {"lean": items}


def test_dump_skips_none_and_keeps_key_order():
    text = fm.dump({"b": 1, "a": None, "c": "x"})
    assert text == "---\nb: 1\nc: x\n---\n"


def test_dump_plain_strings_are_not_quoted():
    assert "title: Eigenvalues of the path" in fm.dump({"title": "Eigenvalues of the path"})


def test_dump_quotes_what_would_parse_as_something_else():
    text = fm.dump({"a": "true", "b": "42", "c": "x: y"})
    assert 'a: "true"' in text and 'b: "42"' in text and 'c: "x: y"' in text


def test_parse_without_header_returns_empty_meta_and_whole_text():
    assert fm.parse("just text\n") == ({}, "just text\n")


def test_parse_splits_header_and_body_and_drops_leading_blank_lines():
    meta, body = fm.parse("---\nkind: lemma\n---\n\n\nThe body.\n")
    assert meta == {"kind": "lemma"} and body == "The body.\n"


def test_block_list_items_are_collected_and_scalars_decoded():
    meta, _ = fm.parse("---\nuses:\n  - a\n  - \"b c\"\n  - 3\n  - true\n---\nx")
    assert meta["uses"] == ["a", "b c", 3, True]


def test_inline_list_with_quoted_comma_and_single_quotes():
    meta, _ = fm.parse("---\nk: [\"a, b\", 'c, d', e]\n---\n")
    assert meta["k"] == ["a, b", "c, d", "e"]


def test_inline_list_tolerates_empty_slots_and_whitespace():
    meta, _ = fm.parse("---\nk: [ a ,  , b , ]\n---\n")
    assert meta["k"] == ["a", "b"]


def test_empty_value_is_an_empty_list():
    meta, _ = fm.parse("---\nk:\nj: x\n---\n")
    assert meta == {"k": [], "j": "x"}


def test_comments_and_blank_lines_in_header_are_ignored():
    meta, _ = fm.parse("---\n# a comment\n\nk: v\n---\n")
    assert meta == {"k": "v"}


def test_single_and_double_quoted_scalars():
    meta, _ = fm.parse("---\na: 'x y'\nb: \"p\\\"q\"\n---\n")
    assert meta == {"a": "x y", "b": 'p"q'}


def test_colon_inside_quoted_value_is_part_of_the_value():
    meta, _ = fm.parse('---\ntitle: "Theorem 1: the main one"\n---\n')
    assert meta["title"] == "Theorem 1: the main one"


def test_unquoted_value_may_contain_a_colon_after_the_first():
    meta, _ = fm.parse("---\ntitle: a: b\n---\n")
    assert meta["title"] == "a: b"


def test_keys_may_contain_hyphens_and_underscores():
    meta, _ = fm.parse("---\nlean_module: Foo\nmy-key: 1\n---\n")
    assert meta == {"lean_module": "Foo", "my-key": 1}


def test_unclosed_header_is_an_error():
    with pytest.raises(FrontmatterError, match="never closes"):
        fm.parse("---\nkind: lemma\nno end\n")


def test_nested_map_is_an_error_naming_the_line():
    with pytest.raises(FrontmatterError, match=r"line 3.*nested"):
        fm.parse("---\nkind: x\nk: {a: 1}\n---\n")


@pytest.mark.parametrize("marker", ["|", ">", "|-", ">-"])
def test_multiline_scalars_are_an_error(marker):
    with pytest.raises(FrontmatterError, match="multi-line"):
        fm.parse(f"---\nk: {marker}\n  text\n---\n")


def test_duplicate_key_is_an_error_naming_the_line():
    with pytest.raises(FrontmatterError, match=r"line 4.*'a' appears twice"):
        fm.parse("---\na: 1\nb: 2\na: 3\n---\n")


def test_bad_line_is_an_error_naming_the_line():
    with pytest.raises(FrontmatterError, match=r"line 3.*expected 'key: value'"):
        fm.parse("---\na: 1\nthis is not a pair\n---\n")


def test_inline_list_must_close_on_its_line():
    with pytest.raises(FrontmatterError, match=r"line 2.*close"):
        fm.parse("---\nk: [a, b\n---\n")


def test_inline_list_unclosed_quote_is_an_error():
    with pytest.raises(FrontmatterError, match="quote"):
        fm.parse('---\nk: ["a, b]\n---\n')


def test_item_line_without_a_list_key_is_an_error():
    with pytest.raises(FrontmatterError):
        fm.parse("---\n- orphan\n---\n")


def test_header_line_after_the_closing_marker_is_body_not_header():
    meta, body = fm.parse("---\na: 1\n---\nb: 2\n")
    assert meta == {"a": 1} and body == "b: 2\n"


def test_first_line_not_exactly_the_marker_means_no_header():
    assert fm.parse("---x\na: 1\n---\n")[0] == {}


def test_windows_line_endings_in_header():
    meta, body = fm.parse("---\r\nkind: lemma\r\ntitle: T\r\n---\r\nbody\r\n")
    assert meta == {"kind": "lemma", "title": "T"} and body.strip() == "body"


@pytest.mark.parametrize("value,expected", [
    (None, []), ("", []), ([], []), ("x", ["x"]), (5, ["5"]), (["a", 2], ["a", "2"]), (True, ["True"]),
])
def test_as_list(value, expected):
    assert fm.as_list(value) == expected


# --- found by testing ---------------------------------------------------------------------------------------
def test_list_item_containing_a_double_quote_roundtrips():
    assert roundtrip({"k": ['5" pipe']}) == {"k": ['5" pipe']}


def test_string_with_newline_is_written_on_one_line_and_the_header_stays_readable():
    text = fm.dump({"k": "line one\nline two", "j": "after"})
    assert fm.parse(text)[0] == {"k": "line one line two", "j": "after"}


def test_hand_written_inline_list_with_lean_prime_names():
    meta, _ = fm.parse("---\nlean: [Foo.bar', Foo.baz]\n---\n")
    assert meta["lean"] == ["Foo.bar'", "Foo.baz"]


def test_scalar_with_a_trailing_prime_is_fine_as_a_plain_value():
    meta, _ = fm.parse("---\nlean: Foo.bar'\n---\n")
    assert meta["lean"] == "Foo.bar'"
