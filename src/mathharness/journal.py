"""The journal: what was tried, what died and why, what was decided, what is asked of the mathematician.

One short Markdown file per entry under `journal/`. Dead ends are the entries that matter most: every fresh
agent reads them before it starts, so nobody pays for the same failure twice.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from . import frontmatter
from .project import Project, now

KINDS = ("note", "dead-end", "decision", "question")


@dataclass
class Entry:
    path: Path
    id: str
    kind: str
    title: str
    at: str
    meta: dict[str, object] = field(default_factory=dict)
    body: str = ""

    @property
    def open(self) -> bool:
        return self.kind == "question" and not self.meta.get("answered")

    @property
    def nodes(self) -> list[str]:
        return frontmatter.as_list(self.meta.get("nodes"))


def slug(text: str, limit: int = 48) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:limit].rstrip("-") or "entry"


def load(project: Project) -> list[Entry]:
    out: list[Entry] = []
    d = project.journal_dir
    if not d.is_dir():
        return out
    for path in sorted(d.glob("*.md")):
        try:
            meta, body = frontmatter.parse(path.read_text(encoding="utf-8"))
        except (frontmatter.FrontmatterError, UnicodeDecodeError):
            continue
        out.append(Entry(path=path, id=path.stem, kind=str(meta.get("kind") or "note"),
                         title=str(meta.get("title") or path.stem), at=str(meta.get("at") or ""), meta=meta, body=body))
    out.sort(key=lambda e: (e.at, e.id))
    return out


def add(project: Project, kind: str, title: str, body: str = "", **extra: object) -> Entry:
    d = project.journal_dir
    d.mkdir(parents=True, exist_ok=True)
    at = now()
    base = f"{at[:10]}-{slug(title)}"
    path = d / f"{base}.md"
    i = 2
    while path.exists():
        path = d / f"{base}-{i}.md"
        i += 1
    meta: dict[str, object] = {"kind": kind, "title": title, "at": at}
    meta.update({k: v for k, v in extra.items() if v not in (None, "", [])})
    path.write_text(frontmatter.dump(meta) + ("\n" + body.strip() + "\n" if body.strip() else ""), encoding="utf-8")
    return Entry(path=path, id=path.stem, kind=kind, title=title, at=at, meta=meta, body=body)


def answer(project: Project, entry: Entry, text: str, by: str) -> None:
    meta = dict(entry.meta)
    meta["answered"] = now()
    meta["answered_by"] = by
    body = entry.body.rstrip() + f"\n\n## Answer\n{text.strip()}\n"
    entry.path.write_text(frontmatter.dump(meta) + "\n" + body.lstrip("\n"), encoding="utf-8")


def find(project: Project, key: str) -> Entry | None:
    entries = load(project)
    for e in entries:
        if e.id == key:
            return e
    hits = [e for e in entries if key in e.id]
    return hits[0] if len(hits) == 1 else None
