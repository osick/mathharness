"""The whole state of a project as one plain dictionary: what `mh status --json` prints and the page shows."""

from __future__ import annotations

import json
from typing import Any

from . import __version__, journal
from .project import Project, now
from .status import Ledger
from .text import spent, status_word


def snapshot(project: Project, ledger: Ledger | None = None) -> dict:
    ledger = ledger or Ledger(project)
    bp = ledger.bp
    route = ledger.route()
    on_route = set(route)
    nodes: list[dict[str, Any]] = []
    for node_id in bp.order():
        node, st = bp[node_id], ledger.states[node_id]
        checks = [
            {
                "kind": r.kind, "verdict": r.verdict, "by": r.by, "at": r.at, "model": r.get("model"),
                "current": r.seal == st.seal, "file": project.rel(r.path), "body": r.body,
            }
            for r in ledger.records.get(node_id, [])
        ]
        nodes.append({
            "id": node_id, "kind": node.kind, "title": node.title,
            "status": st.status, "status_text": status_word(ledger, node_id), "how": st.how, "solid": st.solid,
            "notes": st.notes, "weak": st.weak,
            "statement": node.statement, "proof": node.proof, "sections": node.sections,
            "uses": [u for u in node.uses if u in bp], "used_by": bp.used_by(node_id),
            "missing_uses": [u for u in node.uses if u not in bp], "error": node.error,
            "source": node.source, "lean": node.lean, "check": node.check, "bounds": node.bounds,
            "on_route": node_id in on_route, "is_goal": node_id in project.goals,
            "file": project.rel(node.path), "checks": checks,
        })
    done, total = ledger.progress()
    usd, runs, hours = spent(project)
    entries = journal.load(project)
    run_rows = []
    f = project.journal_dir / "runs.jsonl"
    if f.is_file():
        for line in f.read_text(encoding="utf-8").splitlines():
            try:
                run_rows.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    counts: dict[str, int] = {}
    for n in nodes:
        counts[n["status"]] = counts.get(n["status"], 0) + 1
    return {
        "name": project.name,
        "title": project.problem_title(),
        "problem": project.problem_text(),
        "problem_frozen": bool(project.problem_frozen()) and project.problem_hash() == project.problem_frozen(),
        "goals": project.goals,
        "goal_reached": ledger.goal_reached(),
        "progress": {"solid": done, "total": total},
        "counts": counts,
        "spent": {"usd": round(usd, 2), "runs": runs, "hours": round(hours, 2)},
        "next": [{"action": a, "node": n, "why": w} for a, n, w in ledger.next_steps()],
        "nodes": nodes,
        "route": route,
        "journal": [_entry(e) for e in entries],
        "generated_at": now(),
        "version": __version__,
        "runs": run_rows,
    }


def _entry(e: journal.Entry) -> dict:
    question, _, answer = e.body.partition("## Answer")
    return {
        "id": e.id, "kind": e.kind, "title": e.title, "at": e.at, "open": e.open,
        "body": question.strip() if e.kind == "question" else e.body,
        "answer": answer.strip(), "answered_at": str(e.meta.get("answered") or ""),
        "answered_by": str(e.meta.get("answered_by") or ""), "blocking": bool(e.meta.get("blocking")),
        "why": str(e.meta.get("why") or ""), "reopen_if": str(e.meta.get("reopen_if") or ""), "nodes": e.nodes,
    }
