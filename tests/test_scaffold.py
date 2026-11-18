import json
import os
import stat
import subprocess

import pytest

from mathharness import project as projmod
from mathharness import scaffold


@pytest.fixture
def fresh(tmp_path):
    root = tmp_path / "my-grid-problem"
    scaffold.init(root, title="Grids", git=True)
    return root


def test_init_creates_the_expected_files_and_folders(fresh):
    for name in ("mh.toml", "PROBLEM.md", ".gitignore", "AGENTS.md", "CLAUDE.md", ".claude/settings.json", ".claude/mh-hook.sh"):
        assert (fresh / name).is_file(), name
    for d in ("blueprint", "journal", "refs", "code", "notes", ".git"):
        assert (fresh / d).is_dir(), d
    for d in ("blueprint", "journal", "refs", "code", "notes"):
        assert (fresh / d / ".gitkeep").exists()


def test_init_installs_all_skills_and_agents(fresh):
    skills = sorted(p.parent.name for p in (fresh / ".claude/skills").glob("*/SKILL.md"))
    assert {"mh", "mh-work", "mh-review", "mh-lean", "mh-new", "mh-paper"} <= set(skills)
    assert (fresh / ".claude/agents/mh-referee.md").is_file() and (fresh / ".claude/agents/mh-prover.md").is_file()


def test_init_fills_in_name_and_title(fresh):
    assert 'name = "my-grid-problem"' in (fresh / "mh.toml").read_text()
    assert "# Grids" in (fresh / "PROBLEM.md").read_text()
    assert "**Grids**" in (fresh / "AGENTS.md").read_text()


def test_init_title_defaults_to_the_folder_name(tmp_path):
    scaffold.init(tmp_path / "path-eigenvalues", git=False)
    assert "# Path eigenvalues" in (tmp_path / "path-eigenvalues" / "PROBLEM.md").read_text()


def test_init_writes_a_loadable_config_with_defaults(fresh):
    p = projmod.load(fresh)
    assert p.name == "my-grid-problem" and p.goals == ["main"] and p.problem_frozen() == ""
    assert p.config["run"]["host"] == "claude" and p.config["lean"]["allowed_axioms"] == ["propext", "Classical.choice", "Quot.sound"]


def test_template_leaves_no_unfilled_placeholders(fresh):
    for name in ("mh.toml", "PROBLEM.md", "AGENTS.md", ".claude/mh-hook.sh"):
        text = (fresh / name).read_text()
        assert "{name}" not in text and "{title}" not in text and "{source}" not in text, name
    assert '{prompt}' in (fresh / "mh.toml").read_text() and "{{" not in (fresh / "mh.toml").read_text()


def test_init_twice_refuses_and_leaves_the_files_alone(fresh):
    (fresh / "AGENTS.md").write_text("changed by hand")
    with pytest.raises(ValueError, match="already a mathharness project"):
        scaffold.init(fresh)
    assert (fresh / "AGENTS.md").read_text() == "changed by hand"


def test_init_creates_a_git_repository_or_not(tmp_path):
    scaffold.init(tmp_path / "a", git=True)
    scaffold.init(tmp_path / "b", git=False)
    assert (tmp_path / "a/.git").is_dir() and not (tmp_path / "b/.git").exists()
    assert not (tmp_path / "b/.git/hooks/pre-commit").exists()


def test_init_in_an_existing_git_repository_keeps_it(tmp_path):
    d = tmp_path / "already"
    d.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=d, check=True)
    made = scaffold.init(d, git=True)
    assert "created a git repository" not in made and (d / ".git/hooks/pre-commit").exists()


def test_gitignore_ignores_the_state_folder(fresh):
    assert ".mh/" in (fresh / ".gitignore").read_text().splitlines()


def test_two_branches_that_both_booked_runs_merge_without_a_conflict(fresh):
    assert "journal/runs.jsonl merge=union" in (fresh / ".gitattributes").read_text().splitlines()

    def git(*args):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *args], cwd=fresh,
                              capture_output=True, text=True)

    ledger = fresh / "journal/runs.jsonl"
    ledger.write_text('{"what": "cycle 1"}\n')
    git("add", "-A"), git("commit", "-q", "--no-verify", "-m", "start")
    first = git("branch", "--show-current").stdout.strip()
    git("switch", "-q", "-c", "other")
    ledger.write_text('{"what": "cycle 1"}\n{"what": "theirs"}\n')
    git("commit", "-q", "--no-verify", "-am", "theirs")
    git("switch", "-q", first)
    ledger.write_text('{"what": "cycle 1"}\n{"what": "ours"}\n')
    git("commit", "-q", "--no-verify", "-am", "ours")
    merged = git("merge", "-q", "--no-edit", "other")
    assert merged.returncode == 0, merged.stdout + merged.stderr
    assert sorted(ledger.read_text().splitlines()) == ['{"what": "cycle 1"}', '{"what": "ours"}', '{"what": "theirs"}']


def test_pre_commit_hook_is_installed_and_executable(fresh):
    hook = fresh / ".git/hooks/pre-commit"
    assert hook.is_file() and hook.stat().st_mode & stat.S_IXUSR
    assert "mh check --quiet" in hook.read_text()


def test_hook_script_is_executable_and_hands_over_to_mh(fresh):
    script = fresh / ".claude/mh-hook.sh"
    assert script.stat().st_mode & stat.S_IXUSR and "exec mh hook" in script.read_text()


def test_hook_script_without_mh_installed_steps_aside(fresh, tmp_path):
    """Run the real script with a PATH that has no `mh`: it must exit 0 and say how to install, never block."""
    empty = tmp_path / "emptybin"
    empty.mkdir()
    env = {"PATH": f"{empty}:/usr/bin:/bin", "HOME": str(tmp_path / "nohome")}
    r = subprocess.run(["/bin/sh", str(fresh / ".claude/mh-hook.sh"), "session-start"], capture_output=True, text=True, env=env)
    assert r.returncode == 0 and "not installed" in r.stdout
    r = subprocess.run(["/bin/sh", str(fresh / ".claude/mh-hook.sh"), "pre-tool"], capture_output=True, text=True, env=env, input="{}")
    assert r.returncode == 0 and r.stdout == ""


def test_claude_md_imports_agents_md(fresh):
    assert (fresh / "CLAUDE.md").read_text() == "@AGENTS.md\n"


def test_claude_md_is_never_overwritten(fresh):
    (fresh / "CLAUDE.md").write_text("# My own instructions\n")
    scaffold.write_agent_files(fresh, "x", "X")
    assert (fresh / "CLAUDE.md").read_text() == "# My own instructions\n"


def test_problem_md_is_never_overwritten_by_upgrade(fresh):
    (fresh / "PROBLEM.md").write_text("# The real question\n")
    scaffold.write_agent_files(fresh, "x", "X")
    assert (fresh / "PROBLEM.md").read_text() == "# The real question\n"


def test_write_agent_files_is_idempotent(fresh):
    assert scaffold.write_agent_files(fresh, "my-grid-problem", "Grids") == []


def test_write_agent_files_reports_only_what_it_changed(fresh):
    (fresh / "AGENTS.md").write_text("stale")
    (fresh / ".claude/skills/mh-work/SKILL.md").unlink()
    made = scaffold.write_agent_files(fresh, "my-grid-problem", "Grids")
    assert sorted(made) == ["updated AGENTS.md", "wrote   .claude/skills/mh-work/SKILL.md"]


def test_upgrade_restores_edited_skill_and_agent_files(fresh):
    (fresh / ".claude/agents/mh-referee.md").write_text("my edit")
    assert "updated .claude/agents/mh-referee.md" in scaffold.write_agent_files(fresh, "x", "X")


# --- .claude/settings.json ----------------------------------------------------------------------------------------------------------------
def settings(root):
    return json.loads((root / ".claude/settings.json").read_text())


def mh_hook_rows(data, event):
    return [r for r in data["hooks"][event] if "mh-hook.sh" in json.dumps(r)]


def test_settings_have_our_hooks_and_permissions(fresh):
    s = settings(fresh)
    assert "Bash(mh *)" in s["permissions"]["allow"]
    (start,) = mh_hook_rows(s, "SessionStart")
    (pre,) = mh_hook_rows(s, "PreToolUse")
    assert start["hooks"][0]["command"].endswith("mh-hook.sh\" session-start") and "Bash" in pre["matcher"] and "Write" in pre["matcher"]
    assert pre["hooks"][0]["command"].endswith("pre-tool")


def test_existing_settings_are_merged_not_replaced(tmp_path):
    root = tmp_path / "p"
    (root / ".claude").mkdir(parents=True)
    own = {
        "model": "opus",
        "permissions": {"allow": ["Bash(npm test)"], "deny": ["Bash(rm -rf *)"]},
        "hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "echo mine"}]}],
                  "Stop": [{"hooks": [{"type": "command", "command": "say done"}]}]},
    }
    (root / ".claude/settings.json").write_text(json.dumps(own))
    scaffold.init(root, git=False)
    s = settings(root)
    assert s["model"] == "opus" and s["permissions"]["deny"] == ["Bash(rm -rf *)"]
    assert s["permissions"]["allow"][0] == "Bash(npm test)" and "Bash(mh *)" in s["permissions"]["allow"]
    assert s["hooks"]["Stop"] == own["hooks"]["Stop"]
    assert any("echo mine" in json.dumps(r) for r in s["hooks"]["PreToolUse"]) and len(mh_hook_rows(s, "PreToolUse")) == 1


def test_repeated_writes_do_not_duplicate_hooks_or_permissions(fresh):
    for _ in range(3):
        scaffold.write_agent_files(fresh, "x", "X")
    s = settings(fresh)
    assert len(mh_hook_rows(s, "SessionStart")) == 1 and len(mh_hook_rows(s, "PreToolUse")) == 1
    assert s["permissions"]["allow"].count("Bash(mh *)") == 1
    assert len(s["permissions"]["allow"]) == len(set(s["permissions"]["allow"]))


def test_a_stale_mh_hook_entry_is_replaced_by_the_current_one(fresh):
    s = settings(fresh)
    s["hooks"]["PreToolUse"] = [{"matcher": "Edit", "hooks": [{"type": "command", "command": "sh old/mh-hook.sh pre-tool"}]}]
    (fresh / ".claude/settings.json").write_text(json.dumps(s))
    scaffold.write_agent_files(fresh, "x", "X")
    (row,) = mh_hook_rows(settings(fresh), "PreToolUse")
    assert row["matcher"].startswith("Edit|Write")


def test_settings_file_ends_with_a_newline_and_is_indented(fresh):
    text = (fresh / ".claude/settings.json").read_text()
    assert text.endswith("}\n") and text.startswith("{\n  ")


# --- the pre-commit hook -------------------------------------------------------------------------------------------------------------------
def test_a_foreign_pre_commit_hook_is_left_alone(tmp_path):
    root = tmp_path / "p"
    root.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    hook = root / ".git/hooks/pre-commit"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text("#!/bin/sh\necho my own hook\n")
    scaffold.init(root, git=False)
    assert hook.read_text() == "#!/bin/sh\necho my own hook\n"
    assert scaffold.write_agent_files(root, "p", "P") == []


def test_our_own_pre_commit_hook_is_refreshed(fresh):
    hook = fresh / ".git/hooks/pre-commit"
    hook.write_text("#!/bin/sh\n# installed by mathharness, but an old version\nexit 0\n")
    scaffold.write_agent_files(fresh, "x", "X")
    assert "mh check --quiet" in hook.read_text()


def test_pre_commit_hook_blocks_a_commit_with_an_error_when_mh_is_on_the_path(fresh, tmp_path):
    """End to end through git: the installed hook runs `mh check --quiet`."""
    import sys
    from pathlib import Path

    bindir = tmp_path / "bin"
    bindir.mkdir()
    mh = bindir / "mh"
    mh.write_text(f"#!{sys.executable}\nimport sys\nsys.path.insert(0, {str(Path(scaffold.__file__).parents[1])!r})\n"
                  "from mathharness.cli import main\nraise SystemExit(main())\n")
    mh.chmod(0o755)
    env = {**os.environ, "PATH": f"{bindir}:{os.environ['PATH']}"}
    for k, v in (("user.name", "T"), ("user.email", "t@e.org")):
        subprocess.run(["git", "config", k, v], cwd=fresh, check=True)
    subprocess.run(["git", "add", "-A"], cwd=fresh, check=True)
    ok = subprocess.run(["git", "commit", "-q", "-m", "first"], cwd=fresh, env=env, capture_output=True, text=True)
    assert ok.returncode == 0, ok.stdout + ok.stderr
    (fresh / "blueprint" / "bad.md").write_text("---\nkind: lemma\nstatus: reviewed\n---\nS\n")
    subprocess.run(["git", "add", "-A"], cwd=fresh, check=True)
    bad = subprocess.run(["git", "commit", "-q", "-m", "second"], cwd=fresh, env=env, capture_output=True, text=True)
    assert bad.returncode != 0 and "remove `status`" in bad.stdout + bad.stderr


def test_an_unparsable_settings_file_is_not_destroyed(tmp_path):
    root = tmp_path / "p"
    (root / ".claude").mkdir(parents=True)
    original = '{\n  // my own comment\n  "model": "opus-special-marker",\n}\n'
    (root / ".claude/settings.json").write_text(original)
    scaffold.init(root, git=False)
    kept = [p for p in (root / ".claude").iterdir() if p.is_file() and "opus-special-marker" in p.read_text()]
    assert kept


# --- mh upgrade --lean-tools: the Lean language-server tools for agents, registered for Claude Code -------------------------
def test_lean_tools_are_registered_only_when_asked_for(fresh):
    scaffold.write_agent_files(fresh, "p", "P")
    assert not (fresh / ".mcp.json").exists()
    said = scaffold.lean_tools(fresh)
    servers = json.loads((fresh / ".mcp.json").read_text())["mcpServers"]
    assert servers["lean-lsp"] == {"command": "uvx", "args": ["lean-lsp-mcp"]}
    assert "wrote" in said and ".mcp.json" in said


def test_lean_tools_keep_the_servers_that_are_registered_already(fresh):
    (fresh / ".mcp.json").write_text(json.dumps({"mcpServers": {"mine": {"command": "x"}}, "other": 1}))
    scaffold.lean_tools(fresh)
    data = json.loads((fresh / ".mcp.json").read_text())
    assert data["mcpServers"]["mine"] == {"command": "x"} and "lean-lsp" in data["mcpServers"] and data["other"] == 1
    before = (fresh / ".mcp.json").read_text()
    assert "already" in scaffold.lean_tools(fresh) and (fresh / ".mcp.json").read_text() == before


def test_lean_tools_leave_a_file_alone_that_is_not_plain_json(fresh):
    (fresh / ".mcp.json").write_text("{ not json")
    said = scaffold.lean_tools(fresh)
    assert (fresh / ".mcp.json").read_text() == "{ not json" and "by hand" in said
