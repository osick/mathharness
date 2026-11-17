"""`mh hook pre-tool` and `mh hook session-start`, the guards the agent program calls before it acts."""

import json

import pytest

from conftest import PROBLEM_TEXT, lemma


@pytest.fixture
def pre(mh, project):
    """Call the pre-tool hook with a tool call; returns the decision ('' for no output) and the reason."""

    def call(tool: str, tool_input: dict | None = None, raw: str | None = None, **extra):
        payload = raw if raw is not None else json.dumps({"tool_name": tool, "tool_input": tool_input or {}, **extra})
        r = mh("hook", "pre-tool", stdin=payload)
        assert r.code == 0 and r.err == ""
        if not r.out.strip():
            return "", ""
        out = json.loads(r.out)["hookSpecificOutput"]
        assert out["hookEventName"] == "PreToolUse"
        return out["permissionDecision"], out["permissionDecisionReason"]

    return call


def bash(pre, command):
    return pre("Bash", {"command": command})[0]


# --- edits of PROBLEM.md ------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("tool", ["Edit", "Write", "MultiEdit"])
def test_editing_the_frozen_question_is_denied(pre, accepted, tool):
    decision, reason = pre(tool, {"file_path": str(accepted.root / "PROBLEM.md")})
    assert decision == "deny" and "frozen" in reason and "mh problem accept" in reason


def test_notebook_edit_uses_notebook_path(pre, accepted):
    assert pre("NotebookEdit", {"notebook_path": str(accepted.root / "checks" / "x.ipynb")})[0] == "deny"


def test_editing_the_question_is_allowed_before_it_is_accepted(pre, project):
    assert pre("Write", {"file_path": str(project.root / "PROBLEM.md")}) == ("", "")


def test_a_relative_path_is_taken_from_the_tool_calls_cwd(pre, accepted):
    assert pre("Edit", {"file_path": "PROBLEM.md"}, cwd=str(accepted.root))[0] == "deny"
    assert pre("Edit", {"file_path": "../PROBLEM.md"}, cwd=str(accepted.root / "blueprint"))[0] == "deny"
    assert pre("Edit", {"file_path": "PROBLEM.md"}, cwd=str(accepted.root / "notes"))[0] == ""


def test_a_relative_path_without_cwd_is_taken_from_the_process_folder(pre, accepted):
    assert pre("Edit", {"file_path": "PROBLEM.md"})[0] == "deny"


def test_dotted_paths_that_lead_to_the_question_are_denied(pre, accepted):
    assert pre("Edit", {"file_path": str(accepted.root / "blueprint" / ".." / "PROBLEM.md")})[0] == "deny"
    assert pre("Edit", {"file_path": str(accepted.root / "." / "PROBLEM.md")})[0] == "deny"


def test_a_symlink_to_the_question_is_denied(pre, accepted):
    link = accepted.root / "notes" / "alias.md"
    link.symlink_to(accepted.root / "PROBLEM.md")
    assert pre("Write", {"file_path": str(link)})[0] == "deny"


def test_a_different_file_named_problem_md_is_fine(pre, accepted):
    assert pre("Write", {"file_path": str(accepted.root / "notes" / "PROBLEM.md")}) == ("", "")
    assert pre("Write", {"file_path": str(accepted.root / "PROBLEM.md.bak")}) == ("", "")


# --- checks/ ------------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("rel", ["checks/x/20300101T000000Z-review.md", "checks/new.md", "checks/deep/er/file.txt"])
def test_anything_under_checks_is_denied(pre, project, rel):
    decision, reason = pre("Write", {"file_path": str(project.root / rel)})
    assert decision == "deny" and "mh review" in reason


def test_checks_is_denied_before_the_question_is_accepted_too(pre, project):
    assert pre("Edit", {"file_path": "checks/a/b.md"}, cwd=str(project.root))[0] == "deny"


def test_a_file_that_only_looks_like_checks_is_allowed(pre, project):
    assert pre("Write", {"file_path": str(project.root / "checks.md")}) == ("", "")
    assert pre("Write", {"file_path": str(project.root / "notes" / "checks" / "a.md")}) == ("", "")


# --- other files ----------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("rel", ["blueprint/x.md", "notes/n.md", "code/s.py", "journal/j.md", "mh.toml", "lean/Lattice.lean"])
def test_other_project_files_are_not_commented_on(pre, accepted, rel):
    assert pre("Edit", {"file_path": str(accepted.root / rel)}) == ("", "")


def test_paths_outside_the_project_are_not_commented_on(pre, accepted, tmp_path):
    assert pre("Write", {"file_path": str(tmp_path / "elsewhere" / "PROBLEM.md")}) == ("", "")
    assert pre("Write", {"file_path": "/etc/hosts"}) == ("", "")
    assert pre("Write", {"file_path": "../outside/checks/x.md"}, cwd=str(accepted.root)) == ("", "")


def test_a_write_without_a_path_is_ignored(pre, accepted):
    assert pre("Write", {}) == ("", "")
    assert pre("Write", {"file_path": ""}) == ("", "")
    assert pre("Write") == ("", "")


@pytest.mark.parametrize("tool", ["Read", "Glob", "Grep", "WebFetch"])
def test_other_tools_are_not_commented_on(pre, accepted, tool):
    assert pre(tool, {"file_path": str(accepted.root / "PROBLEM.md"), "command": "mh sign x"}) == ("", "")


# --- Bash: the mathematician's own word -------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("command", [
    "mh sign lemma-one",
    "mh sign lemma-one --yes",
    "mathharness sign x",
    "cd p && mh answer q \"yes\"",
    "cd p; mh answer q yes",
    "true | mh sign x",
    "mh problem accept",
    "mathharness problem accept --reason \"x\"",
    "mh  problem   accept",
    "git status && mh sign x",
    "FOO=1 mh sign x",
    "mh sign x # please",
])
def test_commands_that_record_the_mathematicians_word_ask_first(pre, accepted, command):
    decision, reason = pre("Bash", {"command": command})
    assert decision == "ask" and "mathematician" in reason


@pytest.mark.parametrize("command", [
    "mh status", "mh next", "mh brief", "mh review x --verdict pass --report r.md", "mh check", "mh verify",
    "mh signal", "mh signature x", "mh answers", "mh problem show", "mh problem acceptable", "mh log \"sign here\"",
    "ls", "cat notes/sign.md", "mh-sign x", "echo hello", "",
])
def test_other_commands_pass_without_comment(pre, accepted, command):
    assert bash(pre, command) == ""


def test_echo_of_a_sign_command_asks_as_well_which_is_cautious(pre, accepted):
    """Debatable: a harmless `echo mh sign x` is matched too (the pattern accepts any whitespace before `mh`)."""
    assert bash(pre, "echo mh sign x") == "ask"


@pytest.mark.parametrize("command", ["mh -C . sign x", "mh -C /tmp/p answer q yes", "mathharness -C p problem accept"])
def test_global_options_do_not_get_around_the_question(pre, accepted, command):
    assert bash(pre, command) == "ask"


@pytest.mark.parametrize("command", ["(mh sign x)", "bash -c \"mh sign x\"", "sh -c 'mh answer q yes'", "echo $(mh sign x)"])
def test_wrapping_the_command_does_not_get_around_the_question(pre, accepted, command):
    assert bash(pre, command) == "ask"


def test_a_review_signed_as_a_human_asks_first(pre, accepted):
    assert bash(pre, "mh review x --verdict pass --by human:alice --report r.md") == "ask"


def test_shell_writes_to_the_question_are_not_waved_through(pre, accepted):
    assert bash(pre, "sed -i 's/grid/torus/' PROBLEM.md") in ("ask", "deny")


# --- robustness --------------------------------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("raw", ["", "not json", "{", "[1, 2", '{"tool_name": ', "\x00\x01"])
def test_malformed_input_is_silent_exit_0(pre, accepted, raw):
    assert pre("", raw=raw) == ("", "")


@pytest.mark.parametrize("raw", ['{}', '{"tool_name": null}', '{"tool_name": "Edit", "tool_input": null}'])
def test_well_formed_but_odd_json_is_ignored_or_does_not_crash(mh, accepted, raw):
    r = mh("hook", "pre-tool", stdin=raw)
    assert r.code == 0 and r.out.strip() == ""


@pytest.mark.parametrize("raw", ["[]", "null", "1", '"text"'])
def test_json_that_is_not_an_object_does_not_crash_the_hook(mh, accepted, raw):
    assert mh("hook", "pre-tool", stdin=raw).code == 0


def test_tool_input_with_a_non_string_path_does_not_crash(mh, accepted):
    r = mh("hook", "pre-tool", stdin=json.dumps({"tool_name": "Edit", "tool_input": {"file_path": 12}}))
    assert r.code == 0


def test_outside_a_project_the_hook_is_silent(mh, tmp_path, monkeypatch):
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    for event, stdin in (("pre-tool", json.dumps({"tool_name": "Bash", "tool_input": {"command": "mh sign x"}})), ("session-start", "")):
        r = mh("hook", event, stdin=stdin)
        assert (r.code, r.out, r.err) == (0, "", "")


def test_unknown_hook_event_is_a_usage_error(mh):
    assert mh("hook", "post-tool").code == 2


def test_the_hook_works_from_a_subfolder(mh, accepted, monkeypatch):
    monkeypatch.chdir(accepted.root / "blueprint")
    r = mh("hook", "pre-tool", stdin=json.dumps({"tool_name": "Write", "tool_input": {"file_path": str(accepted.root / "PROBLEM.md")}}))
    assert json.loads(r.out)["hookSpecificOutput"]["permissionDecision"] == "deny"


# --- session start --------------------------------------------------------------------------------------------------------------------------
def test_session_start_gives_the_agent_the_brief_and_the_person_the_banner(mh, accepted):
    lemma(accepted, "main", title="The main claim")
    r = mh("hook", "session-start", stdin=json.dumps({"source": "startup"}))
    out = json.loads(r.out)
    context = out["hookSpecificOutput"]["additionalContext"]
    assert r.code == 0 and out["hookSpecificOutput"]["hookEventName"] == "SessionStart"
    assert context.startswith("mathharness project. This is `mh brief`:") and "how this works" in context and "The main claim" in context
    banner = out["systemMessage"]
    assert "mathharness" in banner and "agents prove · referees check · you decide" in banner
    assert "0 of 1 statements on the route to the goal are solid" in banner and "●" in banner and "■" in banner


@pytest.mark.parametrize("source,shown", [("startup", True), ("resume", True), ("clear", False), ("compact", False)])
def test_the_banner_is_shown_when_a_session_opens_not_when_its_context_is_cleared(mh, accepted, source, shown):
    out = json.loads(mh("hook", "session-start", stdin=json.dumps({"source": source})).out)
    assert ("systemMessage" in out) is shown and "additionalContext" in out["hookSpecificOutput"]


def test_the_banner_of_an_unaccepted_problem_says_how_to_start(mh, project):
    banner = json.loads(mh("hook", "session-start", stdin="{}").out)["systemMessage"]
    assert "The problem is not set up yet." in banner and "set up the problem with me" in banner


def test_the_banner_counts_the_questions_that_wait(mh, accepted):
    mh("ask", "Which way?")
    assert "1 question waits for you" in json.loads(mh("hook", "session-start", stdin="{}").out)["systemMessage"]
    mh("ask", "And then?")
    assert "2 questions wait for you" in json.loads(mh("hook", "session-start", stdin="{}").out)["systemMessage"]


def test_init_shows_the_mark(mh, tmp_path):
    r = mh("init", str(tmp_path / "fresh"), "--title", "T", "--no-git")
    assert "● └───┘ └───┘ ■" in r.out and "mathharness" in r.out


def test_session_start_hints_at_setting_up_the_problem_when_not_accepted(mh, project):
    r = mh("hook", "session-start")
    assert "The problem is not written yet" in r.out and "mh-new" in r.out


def test_session_start_has_no_hint_once_the_problem_is_accepted(mh, accepted):
    assert "not written yet" not in mh("hook", "session-start").out


def test_session_start_survives_a_broken_record(mh, accepted):
    (accepted.root / "mh.toml").write_text(accepted.root.joinpath("mh.toml").read_text())
    (accepted.blueprint_dir / "bad.md").write_text("---\nnot a pair\n---\n")
    assert mh("hook", "session-start").code == 0


def test_session_start_hint_also_shows_for_a_written_but_unaccepted_problem(mh, project):
    """Debatable wording: the hint says 'not written yet' although PROBLEM.md has been written and only awaits `mh problem accept`."""
    project.problem_path.write_text(PROBLEM_TEXT)
    assert "not written yet" in mh("hook", "session-start").out


def test_a_commit_message_that_mentions_a_sign_command_asks_too_which_costs_one_prompt(pre, accepted):
    """Accepted false positive: the wrapped-command pattern also matches text inside quotes."""
    assert bash(pre, "git commit -m 'mh sign'") == "ask"
