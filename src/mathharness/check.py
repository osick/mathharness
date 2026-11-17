"""`mh check`: is the record well-formed? Decidable from the files, no model, a second or less."""

from __future__ import annotations

import re
from dataclasses import dataclass

from . import evidence
from .blueprint import ID, KINDS, KNOWN_KEYS, Blueprint, links
from .project import Project


@dataclass
class Finding:
    level: str  # "error" or "warning"
    where: str
    text: str


def check(project: Project, bp: Blueprint | None = None) -> list[Finding]:
    bp = bp or Blueprint(project)
    out: list[Finding] = []

    def err(where: str, text: str) -> None:
        out.append(Finding("error", where, text))

    def warn(where: str, text: str) -> None:
        out.append(Finding("warning", where, text))

    # The question is frozen.
    if not project.problem_path.is_file():
        err("PROBLEM.md", "the problem is missing: PROBLEM.md holds the question in the mathematician's words")
    elif not project.problem_frozen():
        warn("PROBLEM.md", "the question is not frozen yet: `mh problem accept` records it")
    elif project.problem_hash() != project.problem_frozen():
        err("PROBLEM.md", "the question has changed since it was accepted. Only its author changes the question: "
            "restore it (`git checkout PROBLEM.md`), or, if you are the author and mean it, `mh problem accept --reason \"...\"`")

    for g in project.goals:
        if g not in bp:
            warn("mh.toml", f"the goal `{g}` has no statement yet (blueprint/{g}.md)")

    for node in bp:
        where = project.rel(node.path)
        if node.error:
            err(where, node.error)
            continue
        if not ID.match(node.id):
            err(where, "a statement's file name is its id: lower-case letters, digits and hyphens")
        if node.kind not in KINDS:
            err(where, f"`kind` must be one of {', '.join(KINDS)}" + (f", not '{node.kind}'" if node.kind else ""))
            continue
        if "status" in node.meta:
            err(where, "remove `status`: how far a statement is checked is computed from its checks, never written down")
        for key in node.meta:
            if key not in KNOWN_KEYS and key != "status":
                warn(where, f"unknown header key `{key}`")
        if not node.statement.strip():
            err(where, "the statement is empty: the text before the first `## ` heading is the statement")
        for what, value in (("statement", node.statement), ("source", node.source), ("check", node.check), ("bounds", node.bounds)):
            if value.lstrip().startswith("TODO"):
                err(where, f"its {what} is still the template's placeholder: write it")
        if "title" not in node.meta:
            warn(where, "give it a `title`: one line a mathematician recognises it by")
        for u in node.uses:
            if u not in bp:
                err(where, f"uses `{u}`, which is not in the blueprint")
        if node.kind == "cited" and not node.source:
            err(where, "a cited statement names its `source` in full: author, title, year, and the place in it")
        if node.ref and not (project.root / node.ref).is_file():
            err(where, f"names `{node.ref}` as the copy of its source, and that file is not in the project")
        if node.kind == "computation":
            # an imported computation may come without a command: it can be reviewed, never verified
            if not node.check and not node.meta.get("imported"):
                err(where, "a computation names the command that re-runs it (`check:`)")
            if not node.bounds:
                err(where, "a computation states its `bounds`: exactly what was searched or enumerated, so nobody "
                    "reads it as more")
        if node.kind in ("definition", "cited", "conjecture") and node.proof.strip() and node.kind != "conjecture":
            warn(where, f"a {node.kind} has no proof to check; its `## Proof` section is ignored")
        if node.lean and not project.has_lean:
            warn(where, f"names a Lean declaration, and there is no Lean project in `{project.rel(project.lean_dir)}/`")
        for section in node.sections.values():
            for u in links(section):
                if u not in bp:
                    warn(where, f"links to `{u}`, which is not in the blueprint")

    for first, second in bp.duplicates:
        err(project.rel(second), f"has the same id as {project.rel(first)}: a statement's file name is its id, whatever "
            "folder it is in; this file is not read")

    for cyc in bp.cycles():
        err("blueprint", "a circular argument: " + " → ".join(cyc))

    for node_id, recs in evidence.load(project).items():
        for r in recs:
            where = project.rel(r.path)
            if r.kind not in evidence.KINDS or not r.seal or not r.verdict or not re.match(r"^\d{4}-", r.at):
                err(where, "not a check record `mh` wrote (records under checks/ are written by `mh review`, "
                    "`mh verify` and `mh sign` only)")
            if node_id not in bp:
                warn(where, f"a check of `{node_id}`, which is no longer in the blueprint")
    return out
