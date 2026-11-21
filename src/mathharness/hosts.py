"""The agent programs the harness can start headless: Claude Code, Codex, or any command you configure.

The harness never talks to a model. It starts the program you already use, with a prompt, waits, and reads
what it reports: its answer, and what the run cost.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from dataclasses import dataclass, field
from typing import Any

from .project import Project, now

# {prompt} is replaced by the prompt, {model} / {usd} only where they are given.
BUILTIN: dict[str, dict[str, Any]] = {
    "claude": {
        "cmd": ["claude", "-p", "--output-format", "json"],
        "stdin": True,
        "model": ["--model", "{model}"],
        "usd": ["--max-budget-usd", "{usd}"],
        # A run may edit files in the project and run mh, python, lake and local git, and read the web. Python and
        # lake run any code the agent writes: the list keeps a run in order, it is not a sandbox (see SECURITY.md).
        "work": ["--permission-mode", "acceptEdits", "--allowedTools", "Bash(mh *)", "Bash(python3 *)", "Bash(lake *)",
                 "Bash(git add *)", "Bash(git commit *)", "Bash(git status*)", "Bash(git diff*)", "Bash(git log*)",
                 "Bash(ls *)", "Bash(cat *)", "Bash(mkdir *)", "WebSearch", "WebFetch"],
        "unattended": ["--dangerously-skip-permissions"],
        "readonly": ["--permission-mode", "default", "--allowedTools", "Read", "Glob", "Grep", "Bash(python3 *)", "Bash(mh packet *)", "Bash(mh show *)"],
        "json": True,
    },
    "codex": {
        "cmd": ["codex", "exec", "{prompt}"],
        "model": ["--model", "{model}"],
        "work": ["--sandbox", "workspace-write"],
        "unattended": ["--sandbox", "workspace-write"],
        "readonly": ["--sandbox", "read-only"],
        "json": False,
    },
    "gemini": {"cmd": ["gemini", "-p", "{prompt}"], "model": ["--model", "{model}"], "json": False},
    # An agent of a project on the Open Math OS platform, as a referee: it gets the prompt and no file (openmath.py).
    # `remote` says so: such a program can be asked for a review, and `mh run` is not started on it.
    "openmath": {"cmd": [sys.executable, "-m", "mathharness.openmath"], "stdin": True, "model": ["--model", "{model}"],
                 "json": False, "remote": True},
}


GRACE = 20   # seconds a program that is cut off has to end and to report, once it has been interrupted


@dataclass
class Result:
    text: str = ""
    usd: float = 0.0
    seconds: float = 0.0
    turns: int = 0
    model: str = ""
    error: str = ""
    session: str = ""
    denied: list[str] = field(default_factory=list)  # tool calls the program refused for lack of permission


def spec(project: Project, host: str) -> dict[str, Any]:
    base = dict(BUILTIN.get(host, {}))
    base.update(project.config.get("hosts", {}).get(host, {}))
    if "cmd" not in base:
        raise RuntimeError(f"unknown host '{host}': known are {', '.join(BUILTIN)}, or set [hosts.{host}] cmd in mh.toml")
    return base


def available(project: Project, host: str) -> bool:
    try:
        return shutil.which(str(spec(project, host)["cmd"][0])) is not None
    except RuntimeError:
        return False


def headless(project: Project, host: str, prompt: str, model: str = "", usd: float = 0.0, timeout: int = 3600,
             readonly: bool = False, unattended: bool = False, tell: dict[str, str] | None = None) -> Result:
    """Start the program on the prompt and wait for its report. `tell` is put into its environment.
    A program that runs longer than `timeout` is interrupted as Ctrl-C would, so that it can still report what
    it spent, and killed if it does not end."""
    s = spec(project, host)
    cmd = [str(c) for c in s["cmd"]]
    if not shutil.which(cmd[0]):
        return Result(error=f"`{cmd[0]}` is not installed or not on the PATH")
    if model and s.get("model"):
        cmd += [str(c) for c in s["model"]]
    if usd and s.get("usd"):
        cmd += [str(c) for c in s["usd"]]
    mode = "readonly" if readonly else ("unattended" if unattended else "work")
    cmd += [str(c) for c in s.get(mode, [])]
    fill = {"{prompt}": prompt, "{model}": model, "{usd}": f"{usd:.2f}"}
    cmd = [re.sub(r"\{prompt\}|\{model\}|\{usd\}", lambda m: fill[m.group(0)], c) for c in cmd]
    env = {**os.environ, **(tell or {}), "MH_HEADLESS": "1"}
    started = time.time()
    feed = prompt if s.get("stdin") else None
    proc = subprocess.Popen(cmd, cwd=project.root, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=env,
                            stdin=subprocess.PIPE if feed is not None else subprocess.DEVNULL)
    cut = ""
    try:
        out, err = proc.communicate(feed, timeout=timeout)
    except subprocess.TimeoutExpired:
        cut = f"stopped after {timeout // 60} minutes" if timeout >= 120 else f"stopped after {timeout} seconds"
        try:
            proc.send_signal(signal.SIGINT)
            out, err = proc.communicate(timeout=GRACE)
        except (subprocess.TimeoutExpired, OSError, ValueError):
            proc.kill()
            out, err = proc.communicate()
    res = Result(text=out.strip(), seconds=time.time() - started, model=model)
    if cut:
        res.error = cut
    elif proc.returncode != 0:
        res.error = (err.strip() or f"exit code {proc.returncode}")[-400:]
    if s.get("json") and out.strip().startswith("{"):
        try:
            data = json.loads(out)
        except json.JSONDecodeError:
            return res
        res.text = str(data.get("result") or "")
        res.usd = float(data.get("total_cost_usd") or 0.0)
        res.turns = int(data.get("num_turns") or 0)
        res.session = str(data.get("session_id") or "")
        models = data.get("modelUsage") or {}
        if isinstance(models, dict) and models:
            res.model = max(models, key=lambda m: float((models[m] or {}).get("costUSD") or 0))
        for d in data.get("permission_denials") or []:
            tin = d.get("tool_input") or {}
            what = str(tin.get("command") or tin.get("file_path") or "").split("\n")[0][:120]
            res.denied.append(f"{d.get('tool_name')}: {what}")
        if data.get("is_error") and not res.error:
            res.error = str(data.get("subtype") or data.get("terminal_reason") or "the run reported an error")
    return res


def book(project: Project, res: Result, what: str, host: str, **extra: object) -> None:
    """Every headless run the harness starts is booked with what its program reported: one line in
    journal/runs.jsonl. Costs are measured, never estimated."""
    project.journal_dir.mkdir(exist_ok=True)
    row = {"at": now(), "what": what, "host": host, "model": res.model, "usd": round(res.usd, 4),
           "seconds": int(res.seconds), "turns": res.turns, "error": res.error, **extra}
    if res.denied:
        row["denied"] = res.denied[:20]
    with open(project.journal_dir / "runs.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def booked(project: Project, skip: int = 0) -> tuple[float, int]:
    """Money booked in the ledger after its first `skip` lines, and the number of lines it has now."""
    f = project.journal_dir / "runs.jsonl"
    if not f.is_file():
        return 0.0, 0
    lines = f.read_text(encoding="utf-8").splitlines()
    usd = 0.0
    for line in lines[skip:]:
        try:
            usd += float(json.loads(line).get("usd") or 0)
        except (json.JSONDecodeError, TypeError, ValueError):
            continue
    return usd, len(lines)
