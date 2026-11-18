"""`mh init`: a new project, and the instructions every agent program reads in it."""

from __future__ import annotations

import json
import re
import subprocess
from importlib import resources
from pathlib import Path

from . import __version__

# What a project's session hook installs when `mh` is missing: this release, not whatever is newest.
SOURCE = f"git+https://github.com/osick/mathharness@v{__version__}"
HOOK = 'sh "$CLAUDE_PROJECT_DIR/.claude/mh-hook.sh"'
ALLOW = ["Bash(mh *)", "Bash(git status*)", "Bash(git diff*)", "Bash(git log*)"]


def _data(*parts: str) -> str:
    return resources.files("mathharness.data").joinpath(*parts).read_text(encoding="utf-8")


def _fill(text: str, **values: str) -> str:
    for k, v in values.items():
        text = text.replace("{" + k + "}", v)
    return text.replace("{{", "{").replace("}}", "}")


def _write(path: Path, text: str, made: list[str], root: Path, overwrite: bool = True) -> None:
    if path.exists() and not overwrite:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    old = path.read_text(encoding="utf-8") if path.exists() else None
    if old == text:
        return
    path.write_text(text, encoding="utf-8")
    made.append(("updated " if old is not None else "wrote   ") + path.relative_to(root).as_posix())


def _merge_settings(path: Path) -> str | None:
    """Add our hooks and the permission for `mh` to the project's Claude Code settings, keeping what is there."""
    try:
        data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    except json.JSONDecodeError:
        return None  # the user's file, in a form we cannot merge into: leave it alone
    if not isinstance(data, dict):
        return None
    allow = data.setdefault("permissions", {}).setdefault("allow", [])
    for rule in ALLOW:
        if rule not in allow:
            allow.append(rule)
    hooks = data.setdefault("hooks", {})
    wanted = {
        "SessionStart": {"matcher": "startup|clear|compact", "hooks": [{"type": "command", "command": f"{HOOK} session-start"}]},
        "PreToolUse": {"matcher": "Edit|Write|NotebookEdit|Bash", "hooks": [{"type": "command", "command": f"{HOOK} pre-tool"}]},
    }
    for event, entry in wanted.items():
        rows = [r for r in hooks.get(event, []) if "mh-hook.sh" not in json.dumps(r)]
        hooks[event] = [*rows, entry]
    return json.dumps(data, indent=2) + "\n"


def lean_tools(root: Path) -> str:
    """Register the Lean language-server tools for agents (`lean-lsp-mcp`) for Claude Code, in the project's
    `.mcp.json`, keeping what is there. They help an agent write a Lean proof; they decide nothing."""
    path = root / ".mcp.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    except json.JSONDecodeError:
        data = None
    if not isinstance(data, dict) or not isinstance(data.get("mcpServers", {}), dict):
        return ('kept    .mcp.json as it is (it is not plain JSON): add by hand, under "mcpServers",  '
                '"lean-lsp": {"command": "uvx", "args": ["lean-lsp-mcp"]}')
    servers = data.setdefault("mcpServers", {})
    if "lean-lsp" in servers:
        return "kept    .mcp.json: the Lean language-server tools are registered already"
    servers["lean-lsp"] = {"command": "uvx", "args": ["lean-lsp-mcp"]}
    existed = path.exists()
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return (("updated " if existed else "wrote   ") + ".mcp.json: the Lean language-server tools (lean-lsp-mcp, started "
            "with `uvx`). Claude Code asks once whether to use them.")


def write_agent_files(root: Path, name: str, title: str) -> list[str]:
    """Everything an agent program needs in the project: instructions, skills, subagents, hooks."""
    made: list[str] = []
    values = {"name": name, "title": title or name, "source": SOURCE}
    _write(root / "AGENTS.md", _fill(_data("templates", "AGENTS.md"), **values), made, root)
    _write(root / "CLAUDE.md", "@AGENTS.md\n", made, root, overwrite=False)
    data_root = resources.files("mathharness.data")
    for skill in sorted(p.name for p in data_root.joinpath("skills").iterdir() if p.is_dir()):
        _write(root / ".claude/skills" / skill / "SKILL.md", _data("skills", skill, "SKILL.md"), made, root)
    for agent in sorted(p.name for p in data_root.joinpath("agents").iterdir() if p.name.endswith(".md")):
        _write(root / ".claude/agents" / agent, _data("agents", agent), made, root)
    hook = root / ".claude/mh-hook.sh"
    _write(hook, _fill(_data("templates", "mh-hook.sh"), **values), made, root)
    hook.chmod(0o755)
    settings = root / ".claude/settings.json"
    merged = _merge_settings(settings)
    if merged is None:
        made.append("kept    .claude/settings.json as it is (it is not plain JSON): add the two hooks that call "
                    ".claude/mh-hook.sh by hand - docs/concepts.md shows them")
    else:
        _write(settings, merged, made, root)
    if (root / ".git").is_dir():
        pre = root / ".git/hooks/pre-commit"
        if not pre.exists() or "mathharness" in pre.read_text(encoding="utf-8", errors="replace"):
            pre.parent.mkdir(parents=True, exist_ok=True)
            pre.write_text(_data("templates", "pre-commit"), encoding="utf-8")
            pre.chmod(0o755)
    return made


def init(root: Path, title: str = "", git: bool = True) -> list[str]:
    root.mkdir(parents=True, exist_ok=True)
    if (root / "mh.toml").exists():
        raise ValueError(f"{root} is already a mathharness project. `mh upgrade` refreshes the agents' instructions.")
    name = re.sub(r"[^a-z0-9]+", "-", root.name.lower()).strip("-") or "problem"
    title = title or name.replace("-", " ").capitalize()
    made: list[str] = []
    values = {"name": name, "title": title, "source": SOURCE}
    _write(root / "mh.toml", _fill(_data("templates", "mh.toml"), **values), made, root)
    _write(root / "PROBLEM.md", _fill(_data("templates", "PROBLEM.md"), **values), made, root, overwrite=False)
    _write(root / ".gitignore", _data("templates", "gitignore"), made, root, overwrite=False)
    _write(root / ".gitattributes", _data("templates", "gitattributes"), made, root, overwrite=False)
    for d in ("blueprint", "journal", "refs", "code", "notes"):
        (root / d).mkdir(exist_ok=True)
        keep = root / d / ".gitkeep"
        if not any((root / d).iterdir()):
            keep.write_text("", encoding="utf-8")
    if git and not (root / ".git").exists():
        try:
            subprocess.run(["git", "init", "-q"], cwd=root, check=True, capture_output=True)
            made.append("created a git repository")
        except (OSError, subprocess.CalledProcessError):
            made.append("(git is not installed: no repository created)")
    made += write_agent_files(root, name, title)
    return made
