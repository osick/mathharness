"""Shared helpers: a fresh project, statement files, reports, records, a CLI runner, a fake agent and a fake lake."""

from __future__ import annotations

import io
import json
import os
import shutil
import stat
import subprocess
import sys
import textwrap
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from mathharness import cli, evidence, frontmatter, review, scaffold
from mathharness import project as projmod
from mathharness.blueprint import Blueprint
from mathharness.project import Project
from mathharness.status import Ledger

PROBLEM_TEXT = "# Eigenvalues of lattices\n\n## The question\n\nWhat are the eigenvalues of the grid graph?\n"


@pytest.fixture(autouse=True)
def _isolated_environment(tmp_path, monkeypatch):
    """No real home (git config, ~/.elan), no leftover switches from the developer's shell."""
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    for var in ("MH_HEADLESS", "NO_COLOR", "CLAUDE_PROJECT_DIR", "GIT_DIR", "GIT_WORK_TREE"):
        monkeypatch.delenv(var, raising=False)
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    """Check records are stamped to the second; a fake clock that ticks once per record keeps their order deterministic."""
    state = {"t": 0}

    def tick() -> datetime:
        state["t"] += 1
        return datetime(2030, 1, 1, tzinfo=UTC) + timedelta(seconds=state["t"])

    monkeypatch.setattr(evidence, "now", lambda: tick().strftime("%Y-%m-%dT%H:%M:%SZ"))
    monkeypatch.setattr(evidence, "stamp", lambda: tick().strftime("%Y%m%dT%H%M%SZ"))


def git_identity(root: Path) -> None:
    for k, v in (("user.name", "Test Person"), ("user.email", "test@example.org")):
        subprocess.run(["git", "config", k, v], cwd=root, check=True, capture_output=True)


@pytest.fixture(scope="session")
def _template_project(tmp_path_factory) -> Path:
    base = tmp_path_factory.mktemp("template")
    root = base / "p"
    scaffold.init(root, title="Eigenvalues of lattices", git=True)
    git_identity(root)
    return root


@pytest.fixture
def project(tmp_path, _template_project) -> Project:
    """A fresh project from `scaffold.init` (made once, copied for each test)."""
    root = tmp_path / "p"
    shutil.copytree(_template_project, root, symlinks=True)
    return projmod.load(root)


@pytest.fixture
def accepted(project) -> Project:
    """A project whose question is written and accepted (frozen)."""
    project.problem_path.write_text(PROBLEM_TEXT, encoding="utf-8")
    project.freeze_problem()
    return project


def commit_all(project: Project, message: str = "test") -> None:
    project.git("add", "-A", check=True)
    project.git("commit", "-q", "--no-verify", "-m", message, check=True)


def write_node(project: Project, node_id: str, kind: str = "lemma", title: str | None = "(default)", body: str = "A statement.",
               **header: object) -> Path:
    """blueprint/<id>.md with the given header keys and body (statement, then sections)."""
    meta: dict[str, object] = {"kind": kind, "title": node_id.replace("-", " ").capitalize() if title == "(default)" else title}
    meta.update(header)
    meta = {k: v for k, v in meta.items() if v is not None}
    path = project.blueprint_dir / f"{node_id}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(frontmatter.dump(meta) + "\n" + body.strip() + "\n", encoding="utf-8")
    return path


def lemma(project: Project, node_id: str, statement: str = "Every x is y.", proof: str = "Obvious, by induction.",
          **header: object) -> Path:
    body = statement + (f"\n\n## Proof\n{proof}" if proof else "")
    return write_node(project, node_id, "lemma", body=body, **header)


def good_report(extra: str = "") -> str:
    return textwrap.dedent(
        """\
        ## Statement in my words
        For every natural number n the claim holds, with no hypothesis beyond n >= 1.

        ## Attempts to break it
        - Tried n = 0, 1, 2 by hand: the statement holds in each case, and the degenerate case is excluded.
        - Tried a quick exact computation for n up to 12 with fractions: no counterexample appeared.
        - Tried to find a step that silently uses n >= 2: none does.

        ## The proof, step by step
        Step 1 follows from the definition. Step 2 is the induction step and uses only the hypothesis.
        Step 3 concludes, and the base case is checked explicitly in the first line of the proof.

        ## Verdict
        pass
        """
    ) + extra


def ledger(project: Project) -> Ledger:
    return Ledger(project)


def blueprint(project: Project) -> Blueprint:
    return Blueprint(project)


def record_review(project: Project, node_id: str, verdict: str = "pass", by: str = "agent-a", report: str | None = None):
    led = Ledger(project)
    return review.record(project, led, led.bp[node_id], verdict, by, report if report is not None else good_report())


def sign(project: Project, node_id: str, verdict: str = "pass", who: str = "human:alice"):
    bp = Blueprint(project)
    return evidence.write(project, node_id, "sign", verdict, bp.seal(node_id), who, f"Signed by {who}.",
                          statement=bp[node_id].statement_hash)


def status_of(project: Project, node_id: str) -> str:
    return Ledger(project).states[node_id].status


def write_script(project: Project, name: str, code: str) -> str:
    """code/<name> as a script; returns the command that runs it."""
    path = project.root / "code" / name
    path.parent.mkdir(exist_ok=True)
    path.write_text(textwrap.dedent(code), encoding="utf-8")
    return f"{sys.executable} code/{name}"


def computation(project: Project, node_id: str, code: str = "print('ok')\n", **header: object) -> Path:
    cmd = write_script(project, f"{node_id}.py", code)
    header.setdefault("check", cmd)
    header.setdefault("bounds", "n up to 10")
    return write_node(project, node_id, "computation", body="The identity holds for all n up to 10.", **header)


def lean_node(project: Project, node_id: str, decls: list[str] | None = None, **header: object) -> Path:
    header["lean"] = decls or ["Lattice.thm"]
    return write_node(project, node_id, "theorem", body="The statement, in words.", **header)


def write_toml_section(project: Project, text: str) -> Project:
    path = project.root / "mh.toml"
    path.write_text(path.read_text(encoding="utf-8").rstrip("\n") + "\n\n" + text + "\n", encoding="utf-8")
    return projmod.load(project.root)


def edit_toml(project: Project, old: str, new: str) -> Project:
    path = project.root / "mh.toml"
    text = path.read_text(encoding="utf-8")
    assert old in text, old
    path.write_text(text.replace(old, new, 1), encoding="utf-8")
    return projmod.load(project.root)


# --- the command line ----------------------------------------------------------------------------------------
@dataclass
class Out:
    code: int
    out: str
    err: str


@pytest.fixture
def mh(capsys, monkeypatch, project):
    """Run `mh ...` in the project's folder; returns Out(code, out, err)."""
    monkeypatch.chdir(project.root)

    def call(*argv: str, stdin: str | None = None) -> Out:
        if stdin is not None:
            monkeypatch.setattr(sys, "stdin", io.StringIO(stdin))
        capsys.readouterr()
        try:
            code = cli.main(list(argv))
        except SystemExit as e:
            code = e.code if isinstance(e.code, int) else (1 if e.code else 0)
            if not isinstance(e.code, int) and e.code:
                print(e.code, file=sys.stderr)
        o = capsys.readouterr()
        return Out(code, o.out, o.err)

    return call


# --- a fake agent program -----------------------------------------------------------------------------------
FAKE_AGENT = r'''
import json, os, sys, time
from pathlib import Path

mode = os.environ.get("FAKE_MODE", "nothing")
args = sys.argv[1:]
prompt = sys.stdin.read() if os.environ.get("FAKE_STDIN") else (args[0] if args else "")
log = os.environ.get("FAKE_LOG")
if log:
    with open(log, "a", encoding="utf-8") as f:
        f.write(json.dumps({"argv": args, "prompt": prompt, "env_headless": os.environ.get("MH_HEADLESS"),
                            "env_cycle_ends": os.environ.get("MH_CYCLE_ENDS"), "cwd": os.getcwd()}) + "\n")
bp = Path("blueprint")
if mode == "commit":    # work that is committed before the program is cut off
    import subprocess
    (bp / "early.md").write_text("---\nkind: definition\ntitle: Early\n---\nAn early definition.\n")
    subprocess.run(["git", "add", "-A"], check=True)
    subprocess.run(["git", "commit", "-q", "--no-verify", "-m", "early: a definition written before the cut"], check=True)
if os.environ.get("FAKE_ON_INTERRUPT"):     # what the program does when it is interrupted: "report" or "ignore"
    import signal
    def interrupted(*_):
        if os.environ["FAKE_ON_INTERRUPT"] == "report":
            print(json.dumps({"total_cost_usd": 0.75, "num_turns": 9, "is_error": True, "subtype": "error_during_execution"}))
            sys.stdout.flush()
            os._exit(130)
    signal.signal(signal.SIGINT, interrupted)
if os.environ.get("FAKE_SLEEP"):
    end = time.time() + float(os.environ["FAKE_SLEEP"])
    while time.time() < end:
        time.sleep(0.05)

if mode == "edit":      # a new, definition-only statement each cycle, left uncommitted
    n = len(list(bp.glob("aux-*.md")))
    (bp / f"aux-{n}.md").write_text(f"---\nkind: definition\ntitle: Aux {n}\n---\nA definition number {n}.\n")
elif mode == "solve":   # the goal becomes a definition: solid at once
    (bp / "main.md").write_text("---\nkind: definition\ntitle: Done\n---\nSolved.\n")
elif mode == "stop":    # what `mh run --stop` does, from another terminal
    Path(".mh").mkdir(exist_ok=True)
    Path(".mh/STOP").write_text("stop\n")
if os.environ.get("FAKE_RAW"):
    print(os.environ["FAKE_RAW"])
else:
    print(json.dumps({"result": os.environ.get("FAKE_RESULT", "did a piece of work\nit changed things\nnext: more"),
                      "total_cost_usd": float(os.environ.get("FAKE_COST", "0.5")), "num_turns": 3,
                      "session_id": "s1"}))
if mode == "fail":
    sys.stderr.write("the agent crashed\n")
    sys.exit(3)
'''


@pytest.fixture
def fake_agent(tmp_path) -> Path:
    path = tmp_path / "fake_agent.py"
    path.write_text(FAKE_AGENT, encoding="utf-8")
    return path


def add_fake_host(project: Project, script: Path, name: str = "fake", stdin: bool = False, extra: str = "") -> Project:
    cmd = [sys.executable, str(script)] + ([] if stdin else ["{prompt}"])
    lines = [f"[hosts.{name}]", f"cmd = {json.dumps(cmd)}", "json = true"]
    if stdin:
        lines.append("stdin = true")
    if extra:
        lines.append(extra)
    return write_toml_section(project, "\n".join(lines))


# --- a fake `lake` --------------------------------------------------------------------------------------------
FAKE_LAKE = r'''#!{python}
import json, os, re, sys
from pathlib import Path

args = sys.argv[1:]
log = os.environ.get("FAKE_LAKE_LOG")
if log:
    with open(log, "a") as f:
        f.write(json.dumps({"args": args, "cwd": os.getcwd()}) + "\n")
if args[:1] == ["build"]:
    if os.environ.get("FAKE_LAKE_SLEEP"):
        import time
        time.sleep(float(os.environ["FAKE_LAKE_SLEEP"]))
    if os.environ.get("FAKE_LAKE_BUILD") == "fail":
        sys.stderr.write("error: Lattice.lean:3:4: type mismatch\n")
        sys.exit(1)
    if not Path("lake-manifest.json").exists():  # the first build of a project writes its manifest
        print("info: lat: no previous manifest, creating one from scratch")
        Path("lake-manifest.json").write_text('{"version": "1.1.0", "packages": [], "name": "lat"}\n')
    sys.exit(0)
if args[:2] == ["env", "lean"]:
    probe = Path(args[2])
    text = probe.read_text()
    if log:
        with open(log, "a") as f:
            f.write(json.dumps({"probe": probe.name, "text": text}) + "\n")
    if os.environ.get("FAKE_LAKE_LEAN") == "fail":  # Lean reports errors on standard output, with the place
        print(probe.name + ":2:14: error(lean.unknownIdentifier): Unknown constant `Nowhere.thm`")
        sys.exit(1)
    axioms = json.loads(os.environ.get("FAKE_LAKE_AXIOMS", "{}"))
    types = json.loads(os.environ.get("FAKE_LAKE_TYPES", "{}"))
    printed = json.loads(os.environ.get("FAKE_LAKE_PRINTED", "{}"))  # an alias: Lean prints the name it stands for
    defs = json.loads(os.environ.get("FAKE_LAKE_DEFS", "{}"))  # what `#print equations` and `#print` say of a definition
    default = json.loads(os.environ.get("FAKE_LAKE_DEFAULT", '["propext", "Classical.choice"]'))
    for line in text.splitlines():
        m = re.match(r"#print axioms (.+)", line)
        if m:
            d = m.group(1)
            ax = axioms.get(d, default)
            if ax == "skip":
                continue
            if ax == []:
                print(f"'{printed.get(d, d)}' does not depend on any axioms")
            else:
                print(f"'{printed.get(d, d)}' depends on axioms: [" + ", ".join(ax) + "]")
        m = re.match(r"#print equations (.+)", line)
        if m:  # a definition's equations, as Lean 4.12 to 4.35 print them; a theorem or a structure has none
            d = m.group(1)
            eqs = (defs.get(d) or {}).get("equations")
            if eqs:
                print("equations:")
                for i, eq in enumerate(eqs, 1):
                    print(f"@[backward_defeq] theorem {d}.eq_{i} : {eq}")
            else:
                print(f"'{d}' does not have equations")
            continue
        m = re.match(r"#print (?!axioms )(.+)", line)
        if m:
            d = m.group(1)
            print((defs.get(d) or {}).get("print") or f"def {d} : Nat → Prop :=\nfun n => True")
            continue
        m = re.match(r'#eval IO.println "(.*)"', line)
        if m:
            print(m.group(1))
        m = re.match(r"#check @(.+)", line)
        if m:  # as Lean prints it: no `@` unless the declaration has implicit arguments
            d = m.group(1)
            print(f"{printed.get(d, d)} : " + types.get(d, "∀ (n : Nat), n + 0 = n"))
    sys.exit(0)
sys.stderr.write("fake lake: unexpected " + " ".join(args) + "\n")
sys.exit(9)
'''


@pytest.fixture
def fake_lake(tmp_path, monkeypatch) -> Path:
    """A `lake` first on PATH that prints what Lean 4.12 to 4.35 really print. Behaviour by env: FAKE_LAKE_BUILD=fail,
    FAKE_LAKE_AXIOMS (json), FAKE_LAKE_TYPES (json), FAKE_LAKE_PRINTED (json: the name Lean prints for an alias),
    FAKE_LAKE_DEFS (json: for a definition, its "equations" as a list or what `#print` says as "print")."""
    bindir = tmp_path / "fakebin"
    bindir.mkdir()
    lake = bindir / "lake"
    lake.write_text(FAKE_LAKE.replace("{python}", sys.executable), encoding="utf-8")
    lake.chmod(lake.stat().st_mode | stat.S_IEXEC)
    monkeypatch.setenv("PATH", f"{bindir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("FAKE_LAKE_LOG", str(tmp_path / "lake.log"))
    return lake


def make_lean_project(project: Project, modules: tuple[str, ...] = ("Lattice",)) -> Path:
    d = project.lean_dir
    d.mkdir(exist_ok=True)
    (d / "lakefile.toml").write_text('name = "lat"\n', encoding="utf-8")
    (d / "lean-toolchain").write_text("leanprover/lean4:v4.9.0\n", encoding="utf-8")
    for m in modules:
        p = d / Path(*m.split("."))
        p = p.with_suffix(".lean")
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f"theorem placeholder_{m.replace('.', '_')} : True := trivial\n", encoding="utf-8")
    return d


def lean_record(project: Project, node_id: str, verdict: str = "pass", signature: str = "sig-1"):
    """A Lean machine check of the present text, as `mh verify` would leave it (without needing Lean)."""
    from mathharness.verify import machine_basis

    bp = Blueprint(project)
    return evidence.write(project, node_id, "lean", verdict, bp.seal(node_id), "mh verify", "Declarations.",
                          basis=machine_basis(project, bp[node_id]), signature=signature)


def run_record(project: Project, node_id: str, verdict: str = "pass"):
    from mathharness.verify import machine_basis

    bp = Blueprint(project)
    return evidence.write(project, node_id, "run", verdict, bp.seal(node_id), "mh verify", "Ran.",
                          basis=machine_basis(project, bp[node_id]))


def review_with_signature(project: Project, node_id: str, signature: str, verdict: str = "pass", by: str = "agent-a"):
    bp = Blueprint(project)
    return evidence.write(project, node_id, "review", verdict, bp.seal(node_id), by, good_report(), statement=bp[node_id].statement_hash,
                          signature=signature)

