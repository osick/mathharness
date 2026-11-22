"""Machine checks: a Lean proof is built and its axioms printed; a computation is run again.

Both are deterministic and need no model. Each run leaves a record under `checks/`, bound to the statement's
seal and to the files it ran (`basis`), so `mh verify --all` on a fresh clone reproduces every machine check.
"""

from __future__ import annotations

import hashlib
import os
import re
import shlex
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any

from . import evidence
from .blueprint import Blueprint, Node
from .project import STANDARD_AXIOMS, Project


def _hash_files(root: Path, files: list[Path]) -> str:
    h = hashlib.sha256()
    for f in sorted(files):
        try:
            h.update(f.relative_to(root).as_posix().encode())
            h.update(b"\0")
            h.update(f.read_bytes())
            h.update(b"\0")
        except OSError:
            continue
    return h.hexdigest()[:16]


def lean_tree(project: Project, cache: dict | None = None) -> str:
    """The fingerprint of the Lean project: every source file, the toolchain, the pinned dependencies."""
    d = project.lean_dir
    if cache is not None and d in cache:
        return cache[d]
    value = ""
    if d.is_dir():
        files = [p for p in d.rglob("*.lean") if ".lake" not in p.parts and not p.name.startswith(".mh-")]
        files += [d / n for n in ("lean-toolchain", "lake-manifest.json", "lakefile.toml", "lakefile.lean") if (d / n).is_file()]
        value = _hash_files(d, files)
    if cache is not None:
        cache[d] = value
    return value


def command_inputs(project: Project, command: str) -> list[Path]:
    """The files of the project a command names: they are what the computation is."""
    try:
        words = shlex.split(command)
    except ValueError:
        words = command.split()
    out: list[Path] = []
    for w in words:
        p = (project.root / w).resolve()
        if p.is_file() and project.root in p.parents:
            out.append(p)
    return out


def allowed_axioms(project: Project) -> list[str]:
    return sorted({str(a) for a in project.config["lean"]["allowed_axioms"]})


def machine_basis(project: Project, node: Node, cache: dict | None = None) -> str:
    parts: list[str] = []
    if node.lean:
        parts.append("lean:" + lean_tree(project, cache))
        allowed = allowed_axioms(project)
        if set(allowed) != set(STANDARD_AXIOMS):  # another list is another check; the standard one adds nothing
            parts.append("axioms:" + ",".join(allowed))
    if node.check:
        parts.append("run:" + _hash_files(project.root, command_inputs(project, node.check)))
    return "|".join(parts)


def _tail(text: str, lines: int = 40) -> str:
    rows = text.rstrip().split("\n")
    return "\n".join(rows[-lines:]) if len(rows) > lines else text.rstrip()


def _env() -> dict[str, str]:
    env = dict(os.environ)
    elan = Path.home() / ".elan" / "bin"
    if elan.is_dir():
        env["PATH"] = f"{elan}{os.pathsep}{env.get('PATH', '')}"
    return env


class CouldNotRun(Exception):
    """The check could not be run at all - a missing program, script or Lean project. That says nothing about
    the statement, so nothing is recorded."""


_MISSING = re.compile(r"No such file or directory|can't cd to|can't open file|command not found|: not found\b|"
                      r"is not recognized as an internal or external command")


# --- a computation ---------------------------------------------------------------------------------------
def run_check(project: Project, bp: Blueprint, node: Node) -> Path:
    try:
        given: Any = node.meta.get("timeout") or 600
        timeout = max(1, int(given))
    except (TypeError, ValueError):
        timeout = 600
    expect = str(node.meta.get("expect") or "")
    started = time.time()
    try:
        proc = subprocess.run(node.check, shell=True, cwd=project.root, capture_output=True, text=True,
                              timeout=timeout, env=_env(), stdin=subprocess.DEVNULL)
        code, out, err = proc.returncode, proc.stdout, proc.stderr
        problem = "" if code == 0 else f"the command ended with exit code {code}"
        if code in (126, 127) or (code != 0 and _MISSING.search(err)):
            why = next((ln.strip() for ln in err.splitlines() if _MISSING.search(ln)), f"exit code {code}")
            raise CouldNotRun(f"the command could not be run here: {why[:600]}")
    except subprocess.TimeoutExpired as e:
        code, out, err = -1, (e.stdout or b"").decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (e.stdout or ""), ""
        problem = f"the command did not finish within {timeout} s (set `timeout:` in the header to allow more)"
    if not problem and expect and expect not in out:
        problem = f"the output does not contain the expected text {expect!r}"
    seconds = time.time() - started
    body = [
        f"`{node.check}`",
        "",
        ("**Passed**" if not problem else f"**Failed**: {problem}") + f" in {seconds:.1f} s.",
        "",
        f"Bounds: {node.bounds or '(none stated)'}",
        "",
        "## Output",
        "```",
        _tail(out) or "(none)",
        "```",
    ]
    if err.strip():
        body += ["", "## Errors", "```", _tail(err, 20), "```"]
    return evidence.write(
        project, node.id, "run", "pass" if not problem else "fail", bp.seal(node.id), "mh verify", "\n".join(body),
        basis=machine_basis(project, node), seconds=int(seconds), output=hashlib.sha256(out.encode()).hexdigest()[:16],
    )


# --- Lean --------------------------------------------------------------------------------------------------
def lean_module(project: Project, decl: str, hint: str = "") -> str | None:
    """The module that should hold a declaration: the longest prefix of its name that is a file."""
    if hint:
        return hint
    parts = decl.split(".")
    for k in range(len(parts) - 1, 0, -1):
        if (project.lean_dir / Path(*parts[:k])).with_suffix(".lean").is_file():
            return ".".join(parts[:k])
    return None


# The probe prints a marker line before each question, and Lean's answer is read from below its marker. The
# name Lean prints is not used: it is quoted (`'thm'' depends ...`) and, for an alias, a different name.
_AXIOMS = re.compile(r"depends on axioms:\s*\[(.*?)\]", re.S)
_NO_AXIOMS = "does not depend on any axioms"
_MARK = "-- mh:"
_ANSWER = re.compile(r"(?m)^" + re.escape(_MARK) + r"(axioms|signature|equations|definition) (.*)$")
_ATTRIBUTES = re.compile(r"(?m)^(@\[[^\]]*\]\s*)+")


def lean_check(project: Project, bp: Blueprint, node: Node) -> Path:
    seal = bp.seal(node.id)
    allowed = allowed_axioms(project)
    standard = set(allowed) == set(STANDARD_AXIOMS)
    only = "only the standard axioms" if standard else \
        "only the axioms this project allows, which are not the standard list: " + (", ".join(f"`{a}`" for a in allowed) or "none")

    def record(problem: str, log: str, axioms: dict[str, list[str]] | None = None, signature: str = "") -> Path:
        body = ["Declarations: " + ", ".join(f"`{d}`" for d in node.lean), ""]
        body.append(f"**Passed**: builds, no `sorry`, {only}." if not problem else f"**Failed**: {problem}")
        if axioms:
            body += ["", "## Axioms"] + [f"- `{d}`: {', '.join(a) or 'none'}" for d, a in axioms.items()]
        if signature:
            body += ["", "## What Lean checked", "```lean", signature.strip(), "```"]
        if log.strip() and problem:
            body += ["", "## Log", "```", _tail(log), "```"]
        sig = hashlib.sha256(signature.strip().encode()).hexdigest()[:16] if signature.strip() else ""
        # the basis is read now, after the build: the first `lake build` of a project writes its manifest
        return evidence.write(project, node.id, "lean", "pass" if not problem else "fail", seal, "mh verify",
                              "\n".join(body), basis=machine_basis(project, node), signature=sig,
                              toolchain=_toolchain(project))

    if not project.has_lean:
        raise CouldNotRun(f"there is no Lean project in `{project.rel(project.lean_dir)}/`")
    env = _env()
    if not shutil.which("lake", path=env["PATH"]):
        raise CouldNotRun("`lake` is not installed (https://lean-lang.org/install/)")
    modules: list[str] = []
    for decl in node.lean:
        mod = lean_module(project, decl, str(node.meta.get("lean_module") or ""))
        if mod is None:
            raise CouldNotRun(f"no module of the Lean project holds `{decl}`: put its file under "
                              f"`{project.rel(project.lean_dir)}/` where its name says, or name it with `lean_module:`")
        if mod not in modules:
            modules.append(mod)
    # A Lean statement says no more than the definitions in it. Those the statement uses are read with it, so
    # that the referee sees them and a changed definition is a changed statement.
    defs = [(u, d) for u in node.uses if u in bp and bp[u].kind == "definition" for d in bp[u].lean]
    homeless: list[tuple[str, str]] = []
    for u, decl in defs:
        mod = lean_module(project, decl, str(bp[u].meta.get("lean_module") or ""))
        if mod is None:
            homeless.append((u, decl))
        elif mod not in modules:
            modules.append(mod)
    defs = [x for x in defs if x not in homeless]
    timeout = int(project.config["lean"].get("build_timeout") or 3600)
    try:
        build = _stream(["lake", "build", *modules], project.lean_dir, env, timeout)
    except subprocess.TimeoutExpired:
        raise CouldNotRun(f"`lake build` did not finish within {timeout} s (mh.toml: [lean] build_timeout). With Mathlib, "
                          "fetch the prebuilt files first: `lake exe cache get` in the Lean folder") from None
    if build.returncode != 0:
        return record("`lake build " + " ".join(modules) + "` fails", build.stdout + build.stderr)

    probe = project.lean_dir / f".mh-probe-{node.id}.lean"
    lines = [f"import {m}" for m in modules]
    for decl in node.lean:
        lines += [f'#eval IO.println "{_MARK}axioms {decl}"', f"#print axioms {decl}",
                  f'#eval IO.println "{_MARK}signature {decl}"', f"#check @{decl}"]
    # what a definition says: its equations, or (a structure, an inductive type) what `#print` shows. Never asked
    # of a theorem: `#print` would write out its proof term.
    definitions = [*(node.lean if node.kind == "definition" else []), *(d for _, d in defs)]
    for decl in definitions:
        if decl not in node.lean:
            lines += [f'#eval IO.println "{_MARK}signature {decl}"', f"#check @{decl}"]
        lines += [f'#eval IO.println "{_MARK}equations {decl}"', f"#print equations {decl}",
                  f'#eval IO.println "{_MARK}definition {decl}"', f"#print {decl}"]
    probe.write_text("\n".join(lines) + "\n", encoding="utf-8")
    try:
        run = subprocess.run(["lake", "env", "lean", probe.name], cwd=project.lean_dir, capture_output=True, text=True,
                             timeout=timeout, env=env)
    except subprocess.TimeoutExpired:
        return record("reading the axioms did not finish", "")
    finally:
        probe.unlink(missing_ok=True)
    out = run.stdout + "\n" + run.stderr
    if run.returncode != 0:
        return record("Lean cannot find or elaborate the declarations", out)
    answers = _answers(run.stdout)
    axioms: dict[str, list[str]] = {}
    for decl in node.lean:
        said = answers.get(("axioms", decl), "")
        m = _AXIOMS.search(said)
        if m:
            axioms[decl] = [a.strip() for a in m.group(1).replace("\n", " ").split(",") if a.strip()]
        elif _NO_AXIOMS in said:
            axioms[decl] = []
    signature = "\n\n".join(_said(answers, d, node.kind == "definition") for d in node.lean if ("signature", d) in answers)
    if defs or homeless:
        signature += "\n\n-- the definitions it uses\n" + "\n\n".join(
            [_said(answers, d, True) for _, d in defs] +
            [f"-- `{d}` (the definition `{u}`): no module of the Lean project holds it" for u, d in homeless])
    missing = [d for d in node.lean if d not in axioms]
    if missing:
        return record("Lean printed no axioms for " + ", ".join(missing), out, axioms, signature)
    for decl, used in axioms.items():
        if "sorryAx" in used:
            return record(f"`{decl}` contains `sorry`", "", axioms, signature)
        extra = [a for a in used if a not in allowed]
        if extra:
            return record(f"`{decl}` uses axioms beyond the {'standard' if standard else 'allowed'} ones: {', '.join(extra)}", "", axioms, signature)
    return record("", "", axioms, signature)


def _said(answers: dict[tuple[str, str], str], decl: str, definition: bool) -> str:
    """What Lean checked for a declaration: its statement, and for a definition also what it says."""
    text = answers.get(("signature", decl), "")
    if definition:
        equations = answers.get(("equations", decl), "")
        if equations.startswith("equations:"):  # without the attributes Lean puts before each
            text += "\n" + _ATTRIBUTES.sub("", equations.partition("\n")[2])
        else:
            text += "\n" + answers.get(("definition", decl), "")
    return text.strip()


def _answers(stdout: str) -> dict[tuple[str, str], str]:
    """What Lean printed below each marker of the probe: (question, declaration) -> its answer."""
    parts = _ANSWER.split(stdout)
    return {(parts[i], parts[i + 1].strip()): parts[i + 2].strip() for i in range(1, len(parts) - 2, 3)}


def _toolchain(project: Project) -> str:
    f = project.lean_dir / "lean-toolchain"
    return f.read_text(encoding="utf-8").strip() if f.is_file() else ""


def _stream(cmd: list[str], cwd: Path, env: dict[str, str], timeout: int) -> subprocess.CompletedProcess[str]:
    """Run a long build, showing its latest line on a terminal so that it is seen to be alive."""
    import sys
    import threading

    proc = subprocess.Popen(cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                            stdin=subprocess.DEVNULL)
    timer = threading.Timer(timeout, proc.kill)
    timer.start()
    lines: list[str] = []
    live = sys.stderr.isatty()
    try:
        assert proc.stdout is not None
        for line in proc.stdout:
            lines.append(line)
            if live and line.strip():
                sys.stderr.write("\r\033[K    " + line.strip()[:110])
                sys.stderr.flush()
        code = proc.wait()
    finally:
        fired = not timer.is_alive()
        timer.cancel()
        if live:
            sys.stderr.write("\r\033[K")
    if fired and code != 0:
        raise subprocess.TimeoutExpired(cmd, timeout)
    return subprocess.CompletedProcess(cmd, code, "".join(lines), "")


def verify(project: Project, bp: Blueprint, node: Node) -> list[tuple[str, Path | None, str]]:
    """Run the statement's machine checks. One (kind, record, message) each; the record is None when the check
    could not be run at all, and the message then says why."""
    out: list[tuple[str, Path | None, str]] = []
    for kind, wanted, run in (("lean", bool(node.lean), lean_check), ("run", bool(node.check), run_check)):
        if not wanted:
            continue
        try:
            out.append((kind, run(project, bp, node), ""))
        except CouldNotRun as e:
            out.append((kind, None, str(e)))
    return out
