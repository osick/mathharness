"""How far each statement is checked. Computed from the record, never written down by anyone.

    open        stated; no proof yet (a conjecture is always open)
    claimed     a proof is written; nobody else has checked it
    gap         a check of the present text found a hole, or its Lean build / computation fails
    reviewed    an independent review of the present text passed
    verified    reviewed, and machine-checked: a Lean proof whose statement the reviewer compared, or a
                computation that re-runs
    refuted     shown to be false
    cited       taken from the literature, with its source
    definition  a definition

A statement is *solid* when it is reviewed, verified, cited or a definition, and everything it uses is solid.
A statement that names a Lean proof or a computation is solid only when that check has passed for the present
text and the present sources: a review alone does not carry it.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from . import evidence
from .blueprint import PROVABLE, Blueprint
from .evidence import Record
from .project import Project

STATUSES = ("open", "claimed", "gap", "reviewed", "verified", "refuted", "cited", "definition")
GOOD = ("reviewed", "verified", "cited", "definition")
GLYPH = {
    "open": "○", "claimed": "◐", "gap": "✗", "reviewed": "●", "verified": "✔", "refuted": "✗", "cited": "❝",
    "definition": "≝", "invalid": "!",
}


@dataclass
class State:
    status: str
    solid: bool = False
    how: str = ""  # for verified: "Lean" or "re-run"
    notes: list[str] = field(default_factory=list)
    weak: list[str] = field(default_factory=list)  # what it rests on that is not solid
    review: Record | None = None  # the check that decides the review status of the present text
    machine: Record | None = None  # the machine check of the present text
    signed: Record | None = None
    seal: str = ""


class Ledger:
    """The blueprint together with its checks: every statement's state."""

    def __init__(self, project: Project, blueprint: Blueprint | None = None):
        self.project = project
        self.bp = blueprint or Blueprint(project)
        self.records = evidence.load(project)
        self.states: dict[str, State] = {}
        self._machine_now: dict[str, str] = {}
        self._tree_cache: dict = {}  # the Lean tree is hashed once per ledger, never across edits
        for node_id in self.bp.order():
            self.states[node_id] = self._state(node_id)
        for cyc in self.bp.cycles():  # nothing in a circular argument stands
            for node_id in cyc:
                st = self.states[node_id]
                st.solid = False
                if "it is part of a circular argument" not in st.notes:
                    st.notes.append("it is part of a circular argument")

    # ------------------------------------------------------------------------------------------------
    def machine_basis(self, node_id: str) -> str:
        """What a machine check of this statement depends on besides its text: the Lean sources, the scripts."""
        if node_id not in self._machine_now:
            from .verify import machine_basis

            self._machine_now[node_id] = machine_basis(self.project, self.bp[node_id], self._tree_cache)
        return self._machine_now[node_id]

    def _state(self, node_id: str) -> State:
        node = self.bp[node_id]
        seal = self.bp.seal(node_id)
        recs = self.records.get(node_id, [])
        deps = self.bp.deps(node_id)
        weak = [d for d in deps if not self.states.get(d, State("open")).solid]
        missing = [u for u in node.uses if u not in self.bp]

        def done(status: str, **kw) -> State:
            st = State(status=status, seal=seal, weak=weak, **kw)
            st.solid = status in GOOD and not weak and not missing
            return st

        if node.error or node.kind == "":
            return done("open", notes=[node.error or "its header has no `kind`"])
        if node.kind == "definition":
            return done("definition")
        if node.kind == "cited":
            if not node.source or node.source.startswith("TODO") or node.statement.lstrip().startswith("TODO"):
                return done("open", notes=["a cited statement needs its statement and its `source`"])
            # A citation is a claim about a text. It holds once someone compared it with that text: a referee
            # who read the source, or the mathematician. Until then it is on record and carries nothing.
            src = [r for r in recs if r.kind in ("review", "sign") and r.seal == seal]
            human = [r for r in src if r.human]
            last = human[-1] if human else (src[-1] if src else None)
            if last is None:
                st = done("cited", notes=["nobody has compared it with its source yet"])
                st.solid = False
                return st
            if last.verdict != "pass":
                return done("gap", notes=["compared with its source: " + _first_line(last)], review=last)
            who = "signed by " + last.by.replace("human:", "") if last.human else "compared with its source by " + (last.by or "a referee")
            return done("cited", notes=[who], review=last, signed=last if last.human else None)

        notes: list[str] = []
        # Shown false: that is about the statement, so rewriting the proof does not lift it.
        for r in reversed(recs):
            if r.kind not in ("review", "sign") or r.get("statement") != node.statement_hash:
                continue
            if r.human and r.verdict != "false":
                break  # the mathematician looked at this very statement afterwards and did not call it false
            if r.verdict == "false":
                return done("refuted", review=r, notes=["shown false by " + (r.by or "a reviewer")])
        if node.kind == "conjecture":
            if node.has_proof:
                notes.append("it has a proof: make it a lemma or a theorem to have the proof checked")
            return done("open", notes=notes)
        if node.kind not in PROVABLE:
            return done("open", notes=[f"unknown kind '{node.kind}'"])
        if not node.has_proof:
            return done("open")

        present = [r for r in recs if r.seal == seal]
        reviews = [r for r in present if r.kind in ("review", "sign")]
        human = [r for r in reviews if r.human]
        signed = human[-1] if human else None
        if human:
            review: Record | None = human[-1]  # the mathematician's word stands above an agent's
        else:
            gaps = [r for r in reviews if r.verdict == "gap"]
            review = gaps[-1] if gaps else (reviews[-1] if reviews else None)
        if not reviews and any(r.kind in ("review", "sign") for r in recs):
            notes.append("changed since its last review")

        # Every machine check the statement names must hold: its Lean proof and its computation, each by its
        # latest record for the present text and the present sources.
        machine: Record | None = None
        failing: Record | None = None
        missing_machine = False
        for kind, wanted in (("lean", bool(node.lean)), ("run", bool(node.check))):
            if not wanted:
                continue
            runs = [r for r in present if r.kind == kind]
            what = "Lean proof" if kind == "lean" else "computation"
            if not runs:
                missing_machine = True
                notes.append(f"its {what} is not machine-checked yet: run `mh verify {node_id}`")
            elif runs[-1].get("basis") != self.machine_basis(node_id):
                missing_machine = True
                if runs[-1].meta.get("imported"):
                    notes.append(f"the check of its {what} was carried over by an import and not run here: "
                                 f"run `mh verify {node_id}`")
                else:
                    notes.append(f"the sources of its {what} changed since it was last checked: run `mh verify {node_id}`")
            elif runs[-1].verdict != "pass":
                failing = runs[-1]
            else:
                machine = machine or runs[-1]
        if failing is not None:
            machine = failing
        elif missing_machine:
            machine = None

        if machine is not None and machine.verdict != "pass":
            what = "Lean build" if machine.kind == "lean" else "computation"
            return done("gap", notes=[*notes, f"its {what} fails"], review=review, machine=machine, signed=signed)
        if review is None:
            if machine is not None:
                notes.append("machine check passes; no independent review yet")
            return done("claimed", notes=notes, machine=machine)
        if review.verdict == "gap":
            return done("gap", notes=[*notes, "a review found a hole: " + _first_line(review)], review=review,
                        machine=machine, signed=signed)
        if machine is not None and machine.verdict == "pass":
            if machine.kind == "lean" and not review.human and review.get("signature") != machine.get("signature"):
                notes.append("Lean checks a statement the reviewer has not compared with the words")
                return done("reviewed", notes=notes, review=review, machine=machine, signed=signed)
            return done("verified", how="Lean" if machine.kind == "lean" else "re-run", notes=notes, review=review,
                        machine=machine, signed=signed)
        st = done("reviewed", notes=notes, review=review, machine=machine, signed=signed)
        if missing_machine:  # it names a Lean proof or a computation: a reading does not stand in for running it
            st.solid = False
        return st

    # ------------------------------------------------------------------------------------------------
    def route(self) -> list[str]:
        return self.bp.route()

    def goal_reached(self) -> bool:
        goals = [g for g in self.project.goals if g in self.bp]
        return any(self.states[g].solid for g in goals)

    def progress(self) -> tuple[int, int]:
        route = self.route()
        return sum(1 for n in route if self.states[n].solid), len(route)

    def next_steps(self) -> list[tuple[str, str, str]]:
        """What is worth doing, in order: (action, statement, why). Only the goal's route is ever listed."""
        route = self.route()
        goals = [g for g in self.project.goals if g in self.bp]
        if not goals:
            return [("plan", "", "the blueprint has no goal yet: write `blueprint/" +
                     (self.project.goals[0] if self.project.goals else "main") + ".md`, the statement that answers the problem")]
        steps: list[tuple[int, int, tuple[str, str, str]]] = []
        for i, n in enumerate(route):
            st, node = self.states[n], self.bp[n]
            if st.status == "refuted":
                users = [u for u in self.bp.used_by(n) if u in route]
                if users:
                    steps.append((0, i, ("reroute", n, "it is false, and " + ", ".join(users) + " still uses it")))
                elif n in goals:
                    steps.append((0, i, ("reroute", n, "the goal as stated is false: if that answers the problem, state "
                                         "the answer as a new goal (mh.toml: goal); otherwise restate the goal")))
            elif st.status == "gap":
                steps.append((1, i, ("fix", n, st.notes[-1] if st.notes else "a check found a hole")))
            elif st.status == "claimed":
                if (node.lean or node.check) and st.machine is None:
                    steps.append((2, i, ("verify", n, "run its " + ("Lean build" if node.lean else "computation"))))
                else:
                    steps.append((3, i, ("review", n, "its proof is written and unchecked")))
            elif st.status == "reviewed" and (node.lean or node.check) and st.machine is None:
                steps.append((2, i, ("verify", n, "run its " + ("Lean build" if node.lean else "computation"))))
            elif st.status == "reviewed" and st.machine is not None and st.machine.kind == "lean":
                steps.append((3, i, ("review", n, "compare the Lean statement with the words")))
            elif st.status == "cited" and st.review is None:
                steps.append((3, i, ("review", n, "compare it with its source" + (f" ({node.ref})" if node.ref else ""))))
            elif st.status == "open" and node.kind != "conjecture":
                ready = not st.weak
                why = "open, and everything it uses is solid" if ready and node.uses else "open"
                if not node.uses and n in goals and len(route) == 1:
                    off = len(self.bp.nodes) - len(route)
                    why = "the goal has no route yet: split it into statements that can be proved"
                    if off:
                        why = (f"the goal has no route yet, and {off} statement(s) exist beside it: decide which of them the "
                               "goal rests on, state what is missing, and link them in the goal's plan")
                    steps.append((4, i, ("plan", n, why)))
                else:
                    if not ready:
                        why = f"open; its plan rests on {len(st.weak)} statement(s) that are not solid yet"
                    steps.append((4 if ready else 5, i, ("prove", n, why)))
            elif st.status == "open" and node.kind == "conjecture":
                steps.append((4 if not st.weak else 5, i, ("prove", n, "a conjecture the goal rests on: prove it, refute it, or route around it")))
        steps.sort(key=lambda s: (s[0], s[1]))
        return [s[2] for s in steps]

    def off_route(self) -> list[str]:
        route = set(self.route())
        return [n for n in self.bp.order() if n not in route]


def _first_line(rec: Record) -> str:
    """One line that says what a review found: the start of its verdict section, else its first sentence."""
    body = rec.body
    m = re.search(r"(?im)^##\s+verdict\s*$", body)
    text = body[m.end():] if m else body
    for line in text.split("\n"):
        line = re.sub(r"(?i)^\**\s*(verdict\s*:?\s*)?\**\s*(gap|pass|false)\b\**[\s.:;,—-]*", "", line.strip()).strip()
        if line.startswith("#"):
            if m:
                break
            continue
        if len(line) > 3:
            return line[:140]
    return "see " + rec.path.name
