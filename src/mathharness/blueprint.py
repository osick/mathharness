"""The blueprint: one Markdown file per statement, and the graph of what uses what.

    ---
    kind: lemma
    title: Eigenvalues of the path
    uses: [adjacency-matrix]
    ---
    The path $P_n$ has the eigenvalues $2\\cos(\\pi j/(n+1))$, $j = 1, \\dots, n$.

    ## Proof
    ...

    ## Notes
    Free text. Not part of what a review covers.

The file's name is the statement's id. Everything before the first `## ` heading is the statement; the section
`## Proof` is the proof. `[[other-id]]` in either links to another statement and counts as using it. A statement
without a proof may have a `## Plan`: its links say what the proof is expected to use.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

from . import frontmatter
from .project import Project, norm

KINDS = ("definition", "lemma", "proposition", "theorem", "corollary", "conjecture", "computation", "cited")
PROVABLE = ("lemma", "proposition", "theorem", "corollary", "computation")
ID = re.compile(r"^[a-z0-9][a-z0-9-]*$")
LINK = re.compile(r"\[\[([a-z0-9][a-z0-9-]*)(?:\|[^\]]*)?\]\]")
KNOWN_KEYS = {
    "kind", "title", "uses", "lean", "lean_module", "check", "bounds", "expect", "timeout", "source", "ref", "author",
    "tags", "imported",
}


_CODE = re.compile(r"```.*?```|`[^`\n]*`", re.S)


def links(text: str) -> list[str]:
    """The ids a text links to with [[id]]. A link inside code is an example, not a link."""
    return LINK.findall(_CODE.sub("", text))


def _h(*parts: object) -> str:
    blob = json.dumps(parts, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:16]


@dataclass
class Node:
    id: str
    path: Path
    meta: dict[str, object] = field(default_factory=dict)
    statement: str = ""
    proof: str = ""
    sections: dict[str, str] = field(default_factory=dict)  # the other `## ` sections, by title
    error: str = ""  # why the file could not be read as a statement

    @property
    def kind(self) -> str:
        return str(self.meta.get("kind") or "")

    @property
    def title(self) -> str:
        return str(self.meta.get("title") or self.id)

    @property
    def lean(self) -> list[str]:
        return frontmatter.as_list(self.meta.get("lean"))

    @property
    def check(self) -> str:
        return str(self.meta.get("check") or "")

    @property
    def bounds(self) -> str:
        return str(self.meta.get("bounds") or "")

    @property
    def source(self) -> str:
        return str(self.meta.get("source") or "")

    @property
    def uses(self) -> list[str]:
        """What this statement rests on: the header's `uses` and every [[link]] in statement and proof."""
        seen: list[str] = []
        plan = "" if self.proof.strip() else self.plan  # a plan says what the proof is expected to use
        for u in [*frontmatter.as_list(self.meta.get("uses")), *links(self.statement), *links(self.proof), *links(plan)]:
            if u != self.id and u not in seen:
                seen.append(u)
        return seen

    @property
    def plan(self) -> str:
        return next((text for title, text in self.sections.items() if title.lower() == "plan"), "")

    @property
    def has_proof(self) -> bool:
        return bool(self.proof.strip() or self.lean or self.check)

    @property
    def ref(self) -> str:
        """The copy of the source in the project (a file under refs/), if the header names one."""
        return str(self.meta.get("ref") or "")

    @property
    def statement_hash(self) -> str:
        parts: list[object] = [self.kind, norm(self.statement), self.source, self.bounds]
        if self.ref:  # the stored copy belongs to what was compared: replace the file and the comparison is void
            f = self.path.parent.parent / self.ref
            digest = hashlib.sha256(f.read_bytes()).hexdigest()[:16] if f.is_file() else "missing"
            parts += [self.ref, digest]
        return _h(*parts)

    def label(self) -> str:
        return f"{self.title} [{self.id}]" if self.title != self.id else self.id


def parse_node(path: Path) -> Node:
    node = Node(id=path.stem, path=path)
    try:
        meta, body = frontmatter.parse(path.read_text(encoding="utf-8"))
    except (frontmatter.FrontmatterError, UnicodeDecodeError) as e:
        node.error = str(e)
        return node
    node.meta = meta
    statement: list[str] = []
    current: str | None = None
    buf: list[str] = []
    in_code = False

    def flush() -> None:
        if current is None:
            return
        text = "\n".join(buf).strip()
        if current.lower() == "proof":
            node.proof = text
        else:
            node.sections[current] = text

    for line in body.split("\n"):
        if line.lstrip().startswith("```"):
            in_code = not in_code
        m = None if in_code else re.match(r"^##\s+(.+?)\s*#*\s*$", line)
        if m:
            flush()
            current, buf = m.group(1).strip(), []
        elif current is None:
            statement.append(line)
        else:
            buf.append(line)
    flush()
    text = "\n".join(statement).strip()
    # A leading `# Title` line is a title, not part of the statement.
    m = re.match(r"^#\s+(.+)\n*", text)
    if m:
        node.meta.setdefault("title", m.group(1).strip())
        text = text[m.end():].strip()
    node.statement = text
    return node


class Blueprint:
    def __init__(self, project: Project):
        self.project = project
        self.nodes: dict[str, Node] = {}
        self.duplicates: list[tuple[Path, Path]] = []  # two files with one id: the second is not read
        d = project.blueprint_dir
        if d.is_dir():
            for path in sorted(d.rglob("*.md")):
                if path.name.startswith(("_", ".")) or path.name == "README.md":
                    continue
                if path.stem in self.nodes:
                    self.duplicates.append((self.nodes[path.stem].path, path))
                    continue
                self.nodes[path.stem] = parse_node(path)
        self._used_by: dict[str, list[str]] | None = None

    def __contains__(self, node_id: str) -> bool:
        return node_id in self.nodes

    def __getitem__(self, node_id: str) -> Node:
        return self.nodes[node_id]

    def __iter__(self):
        return iter(self.nodes.values())

    def __len__(self) -> int:
        return len(self.nodes)

    def deps(self, node_id: str) -> list[str]:
        """The statements `node_id` uses that exist."""
        return [u for u in self.nodes[node_id].uses if u in self.nodes]

    def used_by(self, node_id: str) -> list[str]:
        if self._used_by is None:
            self._used_by = {n: [] for n in self.nodes}
            for n in self.nodes:
                for d in self.deps(n):
                    self._used_by[d].append(n)
        return self._used_by.get(node_id, [])

    def ancestors(self, node_ids: list[str]) -> list[str]:
        """Everything the given statements rest on, themselves included, dependencies first."""
        seen: set[str] = set()
        order: list[str] = []

        def visit(n: str, stack: tuple[str, ...]) -> None:
            if n in seen or n not in self.nodes or n in stack:
                return
            for d in self.deps(n):
                visit(d, (*stack, n))
            seen.add(n)
            order.append(n)

        for n in node_ids:
            visit(n, ())
        return order

    def order(self) -> list[str]:
        """All statements, dependencies first, otherwise by id."""
        return self.ancestors(sorted(self.nodes))

    def cycles(self) -> list[list[str]]:
        found: list[list[str]] = []
        state: dict[str, int] = {}

        def visit(n: str, stack: list[str]) -> None:
            state[n] = 1
            stack.append(n)
            for d in self.deps(n):
                if state.get(d) == 1:
                    cyc = stack[stack.index(d):] + [d]
                    if not any(set(cyc) == set(c) for c in found):
                        found.append(cyc)
                elif state.get(d) is None:
                    visit(d, stack)
            stack.pop()
            state[n] = 2

        for n in sorted(self.nodes):
            if state.get(n) is None:
                visit(n, [])
        return found

    def seal(self, node_id: str) -> str:
        """The fingerprint of exactly what a check of this statement covers: its statement, its proof, what it
        points at (Lean, a computation), and the statements - not the proofs - of what it uses."""
        n = self.nodes[node_id]
        deps = sorted((d, self.nodes[d].statement_hash) for d in self.deps(node_id))
        parts: list[object] = [n.statement_hash, norm(n.proof), sorted(n.lean), n.check, str(n.meta.get("expect") or ""), deps]
        if n.meta.get("lean_module"):
            parts.append(str(n.meta["lean_module"]))
        # Changing what goes into the seal voids every check of every project. Add only what is absent by default.
        return _h(*parts)

    def route(self) -> list[str]:
        """The statements the goal rests on (the goal included), dependencies first."""
        return self.ancestors([g for g in self.project.goals if g in self.nodes])
