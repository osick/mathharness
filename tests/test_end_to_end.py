"""One readable test that tells the product's story."""

import json
import subprocess

from conftest import good_report, write_node
from mathharness import project as projmod
from mathharness.status import Ledger

QUESTION = "# Eigenvalues of the path\n\n## The question\n\nWhat are the eigenvalues of the adjacency matrix of the path on n vertices?\n"


def test_the_story_of_a_problem_from_question_to_proved_goal_and_back(mh, tmp_path, monkeypatch):
    root = tmp_path / "path-spectrum"

    def at_root(*argv, **kw):
        return mh("-C", str(root), *argv, **kw)

    def states():
        return {n["id"]: n for n in json.loads(at_root("status", "--json").out)["nodes"]}

    readings = iter(range(1, 100))

    def review(node_id, verdict="pass"):
        report = tmp_path / f"{node_id}-report.md"
        report.write_text(good_report(f"\nReading number {next(readings)}."))  # every review is a new reading
        r = at_root("review", node_id, "--verdict", verdict, "--by", "reviewer-1", "--report", str(report))
        assert r.code == 0, r.err
        return r

    # 1. A project is born; its question is empty, so the record is consistent but not frozen.
    assert mh("init", str(root), "--title", "Eigenvalues of the path").code == 0
    monkeypatch.chdir(root)
    for k, v in (("user.name", "Alice"), ("user.email", "alice@example.org")):
        subprocess.run(["git", "config", k, v], cwd=root, check=True)
    project = projmod.load(root)
    assert at_root("check").code == 0 and "not frozen" in at_root("check").out

    # 2. The mathematician writes the question and accepts it. From then on it cannot change silently.
    project.problem_path.write_text(QUESTION)
    assert at_root("problem", "accept").code == 0
    assert at_root("check").code == 0
    project.problem_path.write_text(QUESTION + "Actually, let us ask something else.\n")
    assert at_root("check").code == 1 and "changed since it was accepted" in at_root("check").out
    project.problem_path.write_text(QUESTION)
    assert at_root("check").code == 0

    # 3. The route: a definition, two lemmas, and the goal with a plan that links them.
    write_node(project, "path-graph", "definition", title="The path graph", body="The path $P_n$ has vertices $1,\\dots,n$ and edges $\\{i,i+1\\}$.")
    write_node(project, "recurrence", title="Chebyshev recurrence", body="The characteristic polynomials of [[path-graph]] satisfy $p_{n+1} = x p_n - p_{n-1}$.")
    write_node(project, "roots", title="The roots", body="The roots of $U_n(x/2)$ are $2\\cos(\\pi j/(n+1))$, $j = 1..n$.")
    write_node(project, "main", "theorem", title="Eigenvalues of the path",
               body="The adjacency matrix of [[path-graph]] has eigenvalues $2\\cos(\\pi j/(n+1))$.\n\n## Plan\nBy [[recurrence]] and [[roots]].")
    assert at_root("check").code == 0

    # 4. Status shows the route; nothing is proved, so nothing is solid but the definition.
    out = at_root("status").out
    assert "goal   Eigenvalues of the path [main]  open" in out
    assert "route  1 of 4 statements solid" in out
    for n in ("path-graph", "recurrence", "roots", "main"):
        assert n in out
    assert [s["action"] for s in json.loads(at_root("next", "--json").out)] == ["prove", "prove", "prove"]

    # 5. The proofs are written: claimed, and the next steps turn into reviews.
    write_node(project, "recurrence", title="Chebyshev recurrence",
               body="The characteristic polynomials of [[path-graph]] satisfy $p_{n+1} = x p_n - p_{n-1}$.\n\n## Proof\nExpand the determinant along the last row.")
    write_node(project, "roots", title="The roots",
               body="The roots of $U_n(x/2)$ are $2\\cos(\\pi j/(n+1))$, $j = 1..n$.\n\n## Proof\n$U_n(\\cos t) = \\sin((n+1)t)/\\sin t$ vanishes exactly at those points.")
    write_node(project, "main", "theorem", title="Eigenvalues of the path",
               body="The adjacency matrix of [[path-graph]] has eigenvalues $2\\cos(\\pi j/(n+1))$.\n\n## Proof\nBy [[recurrence]] the polynomial is $U_n(x/2)$; by [[roots]] these are its roots.")
    assert {n: s["status"] for n, s in states().items()} == {"path-graph": "definition", "recurrence": "claimed", "roots": "claimed", "main": "claimed"}
    assert [s["action"] for s in json.loads(at_root("next", "--json").out)] == ["review", "review", "review"]

    # 6. A reviewer must show their work: a bare verdict is refused and nothing is written.
    bare = tmp_path / "bare.md"
    bare.write_text("LGTM")
    assert at_root("review", "main", "--verdict", "pass", "--report", str(bare)).code == 2
    assert not project.checks_dir.exists()

    # 7. Reviews are recorded. The goal is reviewed first but is not solid while its lemmas are unchecked.
    review("main")
    assert states()["main"]["status"] == "reviewed" and not states()["main"]["solid"]
    assert "rests on unchecked" in at_root("show", "main").out
    review("recurrence")
    assert not json.loads(at_root("status", "--json").out)["goal_reached"]
    review("roots")

    # 8. The goal is reached: it and everything it rests on is checked.
    data = json.loads(at_root("status", "--json").out)
    assert data["goal_reached"] and data["progress"] == {"solid": 4, "total": 4}
    assert "The goal is solid" in at_root("status").out and "The goal is solid" in at_root("next").out
    assert Ledger(projmod.load(root)).goal_reached()

    # 9. Changing only a lemma's PROOF voids that lemma's review, and the goal is no longer solid,
    #    but the goal's own review stands: it was a review of its statement and proof, not of the lemma's proof.
    write_node(project, "roots", title="The roots",
               body="The roots of $U_n(x/2)$ are $2\\cos(\\pi j/(n+1))$, $j = 1..n$.\n\n## Proof\nA different, longer argument by induction.")
    s = states()
    assert s["roots"]["status"] == "claimed" and s["main"]["status"] == "reviewed" and not s["main"]["solid"]
    assert not json.loads(at_root("status", "--json").out)["goal_reached"]
    review("roots")
    assert json.loads(at_root("status", "--json").out)["goal_reached"]

    # 10. Changing a lemma's STATEMENT: it and everything above it lose their standing at once.
    write_node(project, "recurrence", title="Chebyshev recurrence",
               body="The characteristic polynomials of [[path-graph]] satisfy $p_{n+1} = x p_n - p_{n-1}$ for $n \\ge 2$.\n\n## Proof\nExpand the determinant along the last row.")
    s = states()
    assert s["recurrence"]["status"] == "claimed"
    assert s["main"]["status"] == "claimed" and "changed since its last review" in s["main"]["notes"]
    assert s["roots"]["status"] == "reviewed"  # does not use the recurrence
    data = json.loads(at_root("status", "--json").out)
    assert not data["goal_reached"] and data["progress"] == {"solid": 2, "total": 4}
    assert [(a["action"], a["node"]) for a in data["next"]] == [("review", "recurrence"), ("review", "main")]
    assert "(of an older text)" in at_root("show", "recurrence").out

    # 11. A new review of the new text restores the chain.
    review("recurrence")
    review("main")
    assert json.loads(at_root("status", "--json").out)["goal_reached"]
    assert at_root("check").code == 0

    # 12. Every check is on disk, one file each (voided ones stay as history), and the record stays consistent.
    assert len(list(project.checks_dir.glob("*/*.md"))) == 6
