"""A project: one folder, found by its `mh.toml`."""

from __future__ import annotations

import copy
import hashlib
import os
import re
import subprocess
import tomllib
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path

CONFIG = "mh.toml"
PROBLEM = "PROBLEM.md"
STANDARD_AXIOMS = ["propext", "Classical.choice", "Quot.sound"]

DEFAULTS: dict[str, object] = {
    "name": "",
    "goal": ["main"],
    "problem": {"sha256": ""},
    "lean": {"dir": "lean", "allowed_axioms": STANDARD_AXIOMS, "build_timeout": 3600},
    "run": {"host": "claude", "hours": 2.0, "usd": 10.0, "cycle_minutes": 45, "model": ""},
    "review": {"min_attempts": 2, "usd": 5.0},
    "hosts": {},
}


class NotAProject(Exception):
    pass


def find_root(start: Path | None = None) -> Path | None:
    p = (start or Path.cwd()).resolve()
    for d in [p, *p.parents]:
        if (d / CONFIG).is_file():
            return d
    return None


def _merge(base: dict, over: dict) -> dict:
    out = dict(base)
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = v
    return out


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def norm(text: str) -> str:
    """Text as it is compared: line ends, trailing blanks and runs of blank lines do not count."""
    lines = [ln.rstrip() for ln in text.replace("\r\n", "\n").split("\n")]
    out: list[str] = []
    for ln in lines:
        if ln == "" and out and out[-1] == "":
            continue
        out.append(ln)
    return "\n".join(out).strip()


def now() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def stamp() -> str:
    return datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")


@dataclass
class Project:
    root: Path
    config: dict = field(default_factory=dict)

    @property
    def name(self) -> str:
        return str(self.config.get("name") or self.root.name)

    @property
    def goals(self) -> list[str]:
        g = self.config.get("goal") or []
        return [g] if isinstance(g, str) else [str(x) for x in g]

    @property
    def blueprint_dir(self) -> Path:
        return self.root / "blueprint"

    @property
    def checks_dir(self) -> Path:
        return self.root / "checks"

    @property
    def journal_dir(self) -> Path:
        return self.root / "journal"

    @property
    def state_dir(self) -> Path:
        d = self.root / ".mh"
        d.mkdir(exist_ok=True)
        return d

    @property
    def lean_dir(self) -> Path:
        return self.root / str(self.config["lean"]["dir"])

    @property
    def has_lean(self) -> bool:
        d = self.lean_dir
        return d.is_dir() and any((d / f).exists() for f in ("lakefile.toml", "lakefile.lean"))

    # --- the question ---------------------------------------------------------------------------------
    @property
    def problem_path(self) -> Path:
        return self.root / PROBLEM

    def problem_text(self) -> str:
        return self.problem_path.read_text(encoding="utf-8") if self.problem_path.is_file() else ""

    def problem_title(self) -> str:
        for line in self.problem_text().split("\n"):
            if line.startswith("# "):
                return line[2:].strip()
        return self.name

    def problem_hash(self) -> str:
        return sha256_text(norm(self.problem_text()))

    def problem_frozen(self) -> str:
        return str(self.config["problem"].get("sha256") or "")

    def freeze_problem(self) -> str:
        """Write the question's hash into mh.toml, keeping the rest of the file as it is."""
        h = self.problem_hash()
        path = self.root / CONFIG
        text = path.read_text(encoding="utf-8")
        if re.search(r"(?m)^sha256\s*=", text):
            text = re.sub(r'(?m)^sha256\s*=.*$', f'sha256 = "{h}"', text, count=1)
        elif re.search(r"(?m)^\[problem\]", text):
            text = re.sub(r"(?m)^\[problem\]\s*$", f'[problem]\nsha256 = "{h}"', text, count=1)
        else:
            text = text.rstrip("\n") + f'\n\n[problem]\nsha256 = "{h}"\n'
        path.write_text(text, encoding="utf-8")
        self.config["problem"]["sha256"] = h
        return h

    # --- helpers --------------------------------------------------------------------------------------
    def rel(self, path: Path) -> str:
        try:
            return path.resolve().relative_to(self.root).as_posix()
        except ValueError:
            return str(path)

    def git(self, *args: str, check: bool = False) -> subprocess.CompletedProcess[str]:
        return subprocess.run(["git", *args], cwd=self.root, capture_output=True, text=True, check=check)

    def is_git(self) -> bool:
        return (self.root / ".git").exists()

    def git_user(self) -> str:
        if not self.is_git():
            return os.environ.get("USER", "someone")
        out = self.git("config", "user.name").stdout.strip()
        return out or os.environ.get("USER", "someone")


def load(start: Path | None = None) -> Project:
    root = find_root(start)
    if root is None:
        where = (start or Path.cwd()).resolve()
        raise NotAProject(
            f"{where} is not inside a mathharness project (no {CONFIG} here or above).\n"
            f"Start one with:  mh init <folder>"
        )
    try:
        with open(root / CONFIG, "rb") as f:
            raw = tomllib.load(f)
    except tomllib.TOMLDecodeError as e:
        raise NotAProject(f"{root / CONFIG} cannot be read: {e}") from e
    return Project(root=root, config=_merge(copy.deepcopy(DEFAULTS), raw))
