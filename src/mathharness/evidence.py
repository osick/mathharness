"""The record of every check: a review, a Lean build, a re-run computation, a human's signature.

One Markdown file per check under `checks/<statement>/`, written by `mh` and by nothing else. Each carries the
seal of the text it covered, so a check of an older text never counts for a newer one.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from . import frontmatter
from .project import Project, now, stamp

REVIEW_VERDICTS = ("pass", "gap", "false")
KINDS = ("review", "lean", "run", "sign")


@dataclass
class Record:
    path: Path
    node: str
    kind: str
    verdict: str
    seal: str
    at: str
    by: str = ""
    meta: dict[str, object] = field(default_factory=dict)
    body: str = ""

    @property
    def human(self) -> bool:
        return self.kind == "sign" or self.by.startswith("human:")

    def get(self, key: str) -> str:
        return str(self.meta.get(key) or "")


def load(project: Project) -> dict[str, list[Record]]:
    out: dict[str, list[Record]] = {}
    d = project.checks_dir
    if not d.is_dir():
        return out
    for path in sorted(d.glob("*/*.md")):
        try:
            meta, body = frontmatter.parse(path.read_text(encoding="utf-8"))
        except (frontmatter.FrontmatterError, UnicodeDecodeError):
            meta, body = {}, ""
        rec = Record(
            path=path,
            node=str(meta.get("node") or path.parent.name),
            kind=str(meta.get("kind") or ""),
            verdict=str(meta.get("verdict") or ""),
            seal=str(meta.get("seal") or ""),
            at=str(meta.get("at") or ""),
            by=str(meta.get("by") or ""),
            meta=meta,
            body=body,
        )
        out.setdefault(rec.node, []).append(rec)
    def written(r: Record) -> tuple[str, int]:
        # two records of the same second: `…-review.md` was written before `…-review-2.md`
        m = re.search(r"-(\d+)$", r.path.stem)
        return r.at, int(m.group(1)) if m else 1

    for recs in out.values():
        recs.sort(key=written)
    return out


def write(project: Project, node: str, kind: str, verdict: str, seal: str, by: str, body: str, at: str | None = None,
          **extra: object) -> Path:
    d = project.checks_dir / node
    d.mkdir(parents=True, exist_ok=True)
    meta: dict[str, object] = {"node": node, "kind": kind, "verdict": verdict, "seal": seal, "at": at or now(), "by": by}
    meta.update({k: v for k, v in extra.items() if v not in (None, "", [])})
    base = f"{re.sub(r'[-:]', '', at) if at else stamp()}-{kind}"
    path = d / f"{base}.md"
    i = 2
    while path.exists():
        path = d / f"{base}-{i}.md"
        i += 1
    path.write_text(frontmatter.dump(meta) + "\n" + body.strip() + "\n", encoding="utf-8")
    return path
