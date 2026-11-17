from conftest import blueprint, lemma, write_node
from mathharness.blueprint import Blueprint, parse_node


def raw(project, node_id, text):
    path = project.blueprint_dir / f"{node_id}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


# --- parsing ---------------------------------------------------------------------------------------------------
def test_statement_proof_and_other_sections_are_split(project):
    p = raw(project, "x", "---\nkind: lemma\n---\nThe statement.\n\n## Proof\nBy magic.\n\n## Notes\nA note.\n\n## Plan\nA plan.\n")
    n = parse_node(p)
    assert n.statement == "The statement."
    assert n.proof == "By magic."
    assert n.sections == {"Notes": "A note.", "Plan": "A plan."}
    assert n.plan == "A plan."


def test_proof_heading_is_case_insensitive_and_trailing_hashes_are_ignored(project):
    n = parse_node(raw(project, "x", "---\nkind: lemma\n---\nS.\n\n## proof ##\nP.\n"))
    assert n.proof == "P."


def test_heading_inside_fenced_code_block_is_not_a_heading(project):
    text = "---\nkind: lemma\n---\nS.\n\n```\n## Proof\nnot a heading\n```\n\n## Proof\nreal\n"
    n = parse_node(raw(project, "x", text))
    assert "## Proof" in n.statement and n.proof == "real"


def test_heading_inside_code_block_in_the_proof_stays_in_the_proof(project):
    text = "---\nkind: lemma\n---\nS.\n\n## Proof\nstart\n```python\n## Notes\n```\nend\n"
    n = parse_node(raw(project, "x", text))
    assert "## Notes" in n.proof and "Notes" not in n.sections and n.proof.endswith("end")


def test_deeper_headings_do_not_split_sections(project):
    n = parse_node(raw(project, "x", "---\nkind: lemma\n---\nS.\n\n## Proof\n### Step 1\ntext\n"))
    assert "### Step 1" in n.proof


def test_leading_title_line_becomes_title_and_is_not_statement(project):
    n = parse_node(raw(project, "x", "---\nkind: lemma\n---\n# Path eigenvalues\n\nThe statement.\n"))
    assert n.title == "Path eigenvalues" and n.statement == "The statement."


def test_header_title_wins_over_leading_title_line(project):
    n = parse_node(raw(project, "x", "---\nkind: lemma\ntitle: From header\n---\n# From body\n\nS.\n"))
    assert n.title == "From header" and n.statement == "S."


def test_title_defaults_to_id(project):
    n = parse_node(raw(project, "my-id", "---\nkind: lemma\n---\nS.\n"))
    assert n.title == "my-id" and n.label() == "my-id"


def test_label_shows_title_and_id(project):
    n = parse_node(raw(project, "my-id", "---\nkind: lemma\ntitle: Nice\n---\nS.\n"))
    assert n.label() == "Nice [my-id]"


def test_file_without_header_has_no_kind(project):
    n = parse_node(raw(project, "x", "Just text.\n"))
    assert n.kind == "" and n.statement == "Just text."


def test_broken_header_sets_error_and_nothing_else(project):
    n = parse_node(raw(project, "x", "---\nkind: lemma\nbad line\n---\nS\n"))
    assert "line 3" in n.error and n.statement == ""


def test_has_proof_by_text_lean_or_check(project):
    assert not parse_node(raw(project, "a", "---\nkind: lemma\n---\nS\n")).has_proof
    assert not parse_node(raw(project, "b", "---\nkind: lemma\n---\nS\n\n## Plan\nonly a plan\n")).has_proof
    assert parse_node(raw(project, "c", "---\nkind: lemma\n---\nS\n\n## Proof\nP\n")).has_proof
    assert parse_node(raw(project, "d", "---\nkind: lemma\nlean: A.b\n---\nS\n")).has_proof
    assert parse_node(raw(project, "e", "---\nkind: computation\ncheck: python x.py\n---\nS\n")).has_proof


def test_blueprint_skips_readme_and_underscore_and_dot_files(project):
    for name in ("README.md", "_draft.md", ".hidden.md", "real.md"):
        raw(project, name[:-3], "---\nkind: lemma\n---\nS\n") if name == "real.md" else (project.blueprint_dir / name).write_text("x")
    assert list(Blueprint(project).nodes) == ["real"]


def test_blueprint_reads_nested_folders(project):
    raw(project, "sub/deep", "---\nkind: lemma\n---\nS\n")
    assert "deep" in Blueprint(project)


def test_empty_project_has_empty_blueprint(project):
    bp = Blueprint(project)
    assert len(bp) == 0 and bp.order() == [] and bp.route() == [] and bp.cycles() == []


# --- links -------------------------------------------------------------------------------------------------------
def uses_of(project, text, node_id="x", **header):
    meta = "".join(f"{k}: {v}\n" for k, v in header.items())
    return parse_node(raw(project, node_id, f"---\nkind: lemma\n{meta}---\n{text}")).uses


def test_links_in_statement_and_proof_count_as_uses(project):
    assert uses_of(project, "By [[a]].\n\n## Proof\nUsing [[b]] and [[c|the c lemma]].") == ["a", "b", "c"]


def test_link_with_display_text_counts(project):
    assert uses_of(project, "See [[other-id|the other one]].") == ["other-id"]


def test_header_uses_and_links_are_merged_without_duplicates(project):
    assert sorted(uses_of(project, "See [[a]] and [[b]].", uses="[a, c]")) == ["a", "b", "c"]


def test_self_link_is_ignored(project):
    assert uses_of(project, "I am [[x]] and use [[y]].") == ["y"]


def test_self_in_header_uses_is_ignored(project):
    assert uses_of(project, "S.", uses="[x]") == []


def test_plan_links_count_only_while_there_is_no_proof(project):
    assert uses_of(project, "S.\n\n## Plan\nUse [[a]].") == ["a"]
    assert uses_of(project, "S.\n\n## Plan\nUse [[a]].\n\n## Proof\nBy [[b]].") == ["b"]


def test_links_in_notes_never_count(project):
    assert uses_of(project, "S.\n\n## Notes\nSee [[a]].") == []
    assert uses_of(project, "S.\n\n## Proof\nP.\n\n## Notes\nSee [[a]].") == []


def test_plan_heading_is_case_insensitive(project):
    assert uses_of(project, "S.\n\n## PLAN\nUse [[a]].") == ["a"]


def test_malformed_links_are_not_uses(project):
    assert uses_of(project, "[[Upper]] [[ spaced ]] [single] [[a b]] [[]]") == []


def test_deps_only_lists_existing_statements(project):
    lemma(project, "a")
    write_node(project, "b", body="Uses [[a]] and [[ghost]].")
    bp = blueprint(project)
    assert bp["b"].uses == ["a", "ghost"] and bp.deps("b") == ["a"]


def test_used_by_is_the_inverse_of_deps(project):
    lemma(project, "a")
    write_node(project, "b", body="[[a]]")
    write_node(project, "c", body="[[a]] [[b]]")
    bp = blueprint(project)
    assert sorted(bp.used_by("a")) == ["b", "c"] and bp.used_by("c") == []


# --- order, ancestors, route, cycles -----------------------------------------------------------------------------
def chain(project):
    """main -> mid -> base, plus an unrelated 'aside'."""
    write_node(project, "base", "definition", body="A thing.")
    write_node(project, "mid", body="Uses [[base]].")
    write_node(project, "main", "theorem", body="Uses [[mid]].")
    write_node(project, "aside", body="Alone.")


def test_order_puts_dependencies_first(project):
    chain(project)
    order = blueprint(project).order()
    assert order.index("base") < order.index("mid") < order.index("main")
    assert sorted(order) == ["aside", "base", "main", "mid"]


def test_order_is_alphabetical_among_independent_statements(project):
    for n in ("c", "a", "b"):
        write_node(project, n)
    assert blueprint(project).order() == ["a", "b", "c"]


def test_ancestors_include_the_statement_and_everything_below_it(project):
    chain(project)
    bp = blueprint(project)
    assert bp.ancestors(["mid"]) == ["base", "mid"]
    assert bp.ancestors(["aside"]) == ["aside"]
    assert bp.ancestors(["nope"]) == []


def test_ancestors_of_several_statements_have_no_duplicates(project):
    chain(project)
    out = blueprint(project).ancestors(["main", "mid", "base"])
    assert out == ["base", "mid", "main"]


def test_route_is_the_goals_ancestors(project):
    chain(project)
    assert blueprint(project).route() == ["base", "mid", "main"]


def test_route_with_missing_goal_is_empty(project):
    write_node(project, "other")
    assert blueprint(project).route() == []


def test_route_with_several_goals_is_the_union(project):
    from conftest import write_toml_section

    chain(project)
    project = write_toml_section(project, "")
    project.config["goal"] = ["main", "aside", "ghost"]
    assert blueprint(project).route() == ["base", "mid", "main", "aside"]


def test_cycles_are_found_once(project):
    write_node(project, "a", body="[[b]]")
    write_node(project, "b", body="[[c]]")
    write_node(project, "c", body="[[a]]")
    cycles = blueprint(project).cycles()
    assert len(cycles) == 1 and set(cycles[0]) == {"a", "b", "c"} and cycles[0][0] == cycles[0][-1]


def test_two_disjoint_cycles(project):
    write_node(project, "a", body="[[b]]")
    write_node(project, "b", body="[[a]]")
    write_node(project, "c", body="[[d]]")
    write_node(project, "d", body="[[c]]")
    assert len(blueprint(project).cycles()) == 2


def test_self_link_is_not_a_cycle(project):
    write_node(project, "a", body="I am [[a]].")
    assert blueprint(project).cycles() == []


def test_order_survives_a_cycle_and_contains_everything_once(project):
    write_node(project, "a", body="[[b]]")
    write_node(project, "b", body="[[a]]")
    write_node(project, "c", body="[[a]]")
    assert sorted(blueprint(project).order()) == ["a", "b", "c"]


def test_missing_dependency_does_not_break_order(project):
    write_node(project, "a", body="[[ghost]]")
    assert blueprint(project).order() == ["a"]
