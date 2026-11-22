import json
import sys

import pytest

from conftest import (
    add_fake_host,
    commit_all,
    edit_toml,
    lemma,
    write_node,
    write_toml_section,
)
from mathharness import hosts, journal
from mathharness import project as projmod
from mathharness import run as runmod
from mathharness.text import spent

# --- hosts.headless ---------------------------------------------------------------------------------------------------------------------


@pytest.fixture
def agent(project, fake_agent, tmp_path, monkeypatch):
    """A project with [hosts.fake]; the agent logs its calls to tmp_path/agent.log."""
    log = tmp_path / "agent.log"
    monkeypatch.setenv("FAKE_LOG", str(log))
    p = add_fake_host(project, fake_agent)
    p.agent_log = log  # type: ignore[attr-defined]
    return p


def calls(project):
    log = project.agent_log
    return [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []


def test_headless_passes_the_prompt_as_an_argument_and_parses_the_json_report(agent):
    r = hosts.headless(agent, "fake", "Think about {grids}\nand \"quotes\" and $HOME")
    assert r.error == "" and r.text.startswith("did a piece of work")
    assert (r.usd, r.turns, r.session) == (0.5, 3, "s1")
    (call,) = calls(agent)
    assert call["argv"] == ["Think about {grids}\nand \"quotes\" and $HOME"]


def test_headless_runs_in_the_project_folder_with_the_headless_marker(agent):
    hosts.headless(agent, "fake", "x")
    (call,) = calls(agent)
    assert call["cwd"] == str(agent.root.resolve()) and call["env_headless"] == "1"


def test_headless_can_deliver_the_prompt_on_stdin(project, fake_agent, tmp_path, monkeypatch):
    monkeypatch.setenv("FAKE_LOG", str(tmp_path / "log"))
    monkeypatch.setenv("FAKE_STDIN", "1")
    p = add_fake_host(project, fake_agent, stdin=True)
    hosts.headless(p, "fake", "A very long prompt\nwith lines")
    (call,) = [json.loads(line) for line in (tmp_path / "log").read_text().splitlines()]
    assert call["prompt"] == "A very long prompt\nwith lines" and call["argv"] == []


def test_headless_inserts_model_and_usd_flags_only_when_given(project, fake_agent, tmp_path, monkeypatch):
    monkeypatch.setenv("FAKE_LOG", str(tmp_path / "log"))
    p = add_fake_host(project, fake_agent, extra='model = ["--model", "{model}"]\nusd = ["--max-usd", "{usd}"]')
    hosts.headless(p, "fake", "P", model="big-1", usd=2.5)
    hosts.headless(p, "fake", "P")
    first, second = [json.loads(line) for line in (tmp_path / "log").read_text().splitlines()]
    assert first["argv"] == ["P", "--model", "big-1", "--max-usd", "2.50"]
    assert second["argv"] == ["P"]


def test_headless_ignores_model_when_the_host_has_no_model_flag(agent):
    hosts.headless(agent, "fake", "P", model="big-1", usd=3)
    assert calls(agent)[0]["argv"] == ["P"]


def test_headless_mode_flags(project, fake_agent, tmp_path, monkeypatch):
    monkeypatch.setenv("FAKE_LOG", str(tmp_path / "log"))
    p = add_fake_host(project, fake_agent, extra='work = ["--W"]\nreadonly = ["--R"]\nunattended = ["--U"]')
    hosts.headless(p, "fake", "P")
    hosts.headless(p, "fake", "P", readonly=True)
    hosts.headless(p, "fake", "P", unattended=True)
    hosts.headless(p, "fake", "P", readonly=True, unattended=True)
    argvs = [json.loads(line)["argv"] for line in (tmp_path / "log").read_text().splitlines()]
    assert argvs == [["P", "--W"], ["P", "--R"], ["P", "--U"], ["P", "--R"]]


def test_headless_nonzero_exit_sets_the_error_from_stderr_and_keeps_the_report(agent, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "fail")
    r = hosts.headless(agent, "fake", "P")
    assert "the agent crashed" in r.error and r.text.startswith("did a piece") and r.usd == 0.5


def test_headless_nonzero_exit_without_stderr_names_the_code(agent, monkeypatch, tmp_path):
    script = tmp_path / "quiet_fail.py"
    script.write_text("import sys\nsys.exit(7)\n")
    p = write_toml_section(agent, f'[hosts.quiet]\ncmd = {json.dumps([sys.executable, str(script)])}')
    assert hosts.headless(p, "quiet", "P").error == "exit code 7"


def test_headless_timeout_returns_an_error_instead_of_raising(agent, monkeypatch):
    monkeypatch.setenv("FAKE_SLEEP", "10")
    r = hosts.headless(agent, "fake", "P", timeout=1)
    assert "stopped after" in r.error and r.usd == 0.0 and r.seconds < 5


def test_headless_program_missing_is_an_error_result(project):
    p = write_toml_section(project, '[hosts.ghost]\ncmd = ["definitely-not-installed-xyz", "{prompt}"]')
    r = hosts.headless(p, "ghost", "P")
    assert "not installed" in r.error and r.text == ""


def test_headless_unknown_host_raises_with_the_known_ones(project):
    with pytest.raises(RuntimeError, match="unknown host 'nope': known are claude, codex"):
        hosts.headless(project, "nope", "P")


def test_headless_plain_text_output_when_the_host_is_not_json(project, fake_agent, monkeypatch):
    monkeypatch.setenv("FAKE_RAW", "just words")
    p = write_toml_section(project, f'[hosts.plain]\ncmd = {json.dumps([sys.executable, str(fake_agent), "{prompt}"])}')
    r = hosts.headless(p, "plain", "P")
    assert r.text == "just words" and r.usd == 0.0


def test_headless_declared_json_but_plain_output_keeps_the_text(agent, monkeypatch):
    monkeypatch.setenv("FAKE_RAW", "not json at all")
    assert hosts.headless(agent, "fake", "P").text == "not json at all"


def test_headless_broken_json_keeps_the_raw_text(agent, monkeypatch):
    monkeypatch.setenv("FAKE_RAW", '{"result": "cut off')
    r = hosts.headless(agent, "fake", "P")
    assert r.text == '{"result": "cut off' and r.usd == 0.0


def test_headless_reports_an_error_flag_from_the_json(agent, monkeypatch):
    monkeypatch.setenv("FAKE_RAW", json.dumps({"result": "x", "is_error": True, "subtype": "error_max_turns", "total_cost_usd": 1.25}))
    r = hosts.headless(agent, "fake", "P")
    assert r.error == "error_max_turns" and r.usd == 1.25


def test_headless_model_is_the_costliest_one_of_the_report(agent, monkeypatch):
    monkeypatch.setenv("FAKE_RAW", json.dumps({"result": "x", "modelUsage": {"small": {"costUSD": 0.1}, "big": {"costUSD": 0.9}}}))
    assert hosts.headless(agent, "fake", "P").model == "big"


def test_headless_json_with_null_fields_does_not_crash(agent, monkeypatch):
    monkeypatch.setenv("FAKE_RAW", json.dumps({"result": None, "total_cost_usd": None, "num_turns": None}))
    r = hosts.headless(agent, "fake", "P")
    assert (r.text, r.usd, r.turns) == ("", 0.0, 0)


def test_available_checks_the_program_on_the_path(project, fake_agent, monkeypatch, tmp_path):
    p = add_fake_host(project, fake_agent)
    assert hosts.available(p, "fake") and not hosts.available(p, "nope")
    monkeypatch.setenv("PATH", str(tmp_path))
    assert not hosts.available(p, "claude") and not hosts.available(p, "codex")


def test_builtin_hosts_exist_and_can_be_overridden_per_key(project):
    assert hosts.spec(project, "claude")["cmd"][0] == "claude" and hosts.spec(project, "codex")["cmd"][0] == "codex"
    p = write_toml_section(project, '[hosts.claude]\nmodel = ["--m", "{model}"]')
    s = hosts.spec(p, "claude")
    assert s["model"] == ["--m", "{model}"] and s["cmd"][0] == "claude" and s["stdin"] is True


def test_a_prompt_containing_a_placeholder_is_passed_unchanged(project, fake_agent, tmp_path, monkeypatch):
    monkeypatch.setenv("FAKE_LOG", str(tmp_path / "log"))
    p = add_fake_host(project, fake_agent, extra='model = ["--model", "{model}"]')
    hosts.headless(p, "fake", "write {model} into the notes", model="big-1")
    assert json.loads((tmp_path / "log").read_text().splitlines()[0])["argv"][0] == "write {model} into the notes"


def test_headless_timeout_message_for_a_short_timeout_is_readable(agent, monkeypatch):
    monkeypatch.setenv("FAKE_SLEEP", "10")
    assert "0 minutes" not in hosts.headless(agent, "fake", "P", timeout=1).error


def test_a_program_that_is_cut_off_is_interrupted_first_and_its_report_is_read(agent, monkeypatch):
    monkeypatch.setenv("FAKE_SLEEP", "10")
    monkeypatch.setenv("FAKE_ON_INTERRUPT", "report")
    r = hosts.headless(agent, "fake", "P", timeout=1)
    assert r.error == "stopped after 1 seconds" and r.usd == 0.75 and r.turns == 9 and r.seconds < 5


def test_a_program_that_does_not_end_when_interrupted_is_killed(agent, monkeypatch):
    monkeypatch.setenv("FAKE_SLEEP", "30")
    monkeypatch.setenv("FAKE_ON_INTERRUPT", "ignore")
    monkeypatch.setattr(hosts, "GRACE", 1)
    r = hosts.headless(agent, "fake", "P", timeout=1)
    assert r.error == "stopped after 1 seconds" and r.usd == 0.0 and r.seconds < 8


# --- run.run ---------------------------------------------------------------------------------------------------------------------------------


@pytest.fixture
def work(accepted, fake_agent, tmp_path, monkeypatch):
    """An accepted question, an unfinished goal, the fake host, everything committed."""
    write_node(accepted, "main", "theorem", title="Main", body="Main claim.\n\n## Plan\nUse [[l1]].")
    lemma(accepted, "l1", proof="")
    monkeypatch.setenv("FAKE_LOG", str(tmp_path / "agent.log"))
    p = add_fake_host(accepted, fake_agent)
    commit_all(p, "setup")
    p.agent_log = tmp_path / "agent.log"  # type: ignore[attr-defined]
    return p


def go(project, hours=5.0, usd=100.0, cycles=0, host="fake", model="", unattended=False):
    lines: list[str] = []
    code = runmod.run(project, hours=hours, usd=usd, cycles=cycles, host=host, model=model, unattended=unattended, say=lines.append)
    return code, "\n".join(lines)


def rows(project):
    f = project.journal_dir / "runs.jsonl"
    return [json.loads(line) for line in f.read_text().splitlines()] if f.exists() else []


def git_log(project):
    return project.git("log", "--format=%s").stdout.splitlines()


def test_run_stops_after_the_given_number_of_cycles(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    code, out = go(work, cycles=2)
    assert code == 0 and "Stopped: 2 cycle(s) done. 2 cycle(s), $1.00." in out
    assert len(calls(work)) == 2 and len(rows(work)) == 2


def test_run_stops_when_the_money_is_spent(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    monkeypatch.setenv("FAKE_COST", "0.5")
    code, out = go(work, usd=1.0)
    assert "Stopped: the money is spent. 2 cycle(s), $1.00." in out and len(calls(work)) == 2


def test_run_stops_when_less_than_a_quarter_dollar_is_left(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    monkeypatch.setenv("FAKE_COST", "0.8")
    _, out = go(work, usd=1.0)
    assert "the money is spent" in out and len(calls(work)) == 1


def test_run_sums_the_costs_the_agent_reports(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    monkeypatch.setenv("FAKE_COST", "0.4")
    go(work, cycles=3)
    usd, n, _ = spent(work)
    assert n == 3 and usd == pytest.approx(1.2)


def test_run_passes_the_remaining_budget_to_the_agent(project, work, fake_agent, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    p = edit_toml(work, "json = true", 'json = true\nusd = ["--budget", "{usd}"]')
    commit_all(p)
    go(p, usd=5.0, cycles=1)
    argv = calls(work)[0]["argv"]
    assert argv[argv.index("--budget") + 1] == "5.00"


def test_run_does_not_pass_a_budget_when_unlimited(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    p = edit_toml(work, "json = true", 'json = true\nusd = ["--budget", "{usd}"]')
    commit_all(p)
    go(p, usd=0, cycles=1)
    assert "--budget" not in calls(work)[0]["argv"]


def test_run_stops_after_two_cycles_that_change_nothing(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "nothing")
    _, out = go(work)
    assert "Stopped: two cycles in a row changed nothing. 2 cycle(s)" in out and len(calls(work)) == 2


def test_one_idle_cycle_does_not_stop_the_run(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "nothing")
    go(work, cycles=1)
    assert len(calls(work)) == 1


def test_a_failing_agent_counts_as_idle_and_the_error_is_shown(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "fail")
    _, out = go(work)
    assert "the agent crashed" in out and "two cycles in a row changed nothing" in out
    assert all("the agent crashed" in r["error"] for r in rows(work))


def test_run_stops_on_a_blocking_open_question_before_any_work(work):
    journal.add(work, "question", "Is the grid square?", "ctx", blocking=True)
    code, out = go(work)
    assert code == 0 and "Stopped: a question waits for you: Is the grid square?. 0 cycle(s)" in out and calls(work) == []


def test_run_goes_on_past_a_question_that_is_not_blocking(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    journal.add(work, "question", "Is the grid square?", "ctx")
    go(work, cycles=1)
    assert len(calls(work)) == 1


def test_run_goes_on_once_the_blocking_question_is_answered(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    q = journal.add(work, "question", "Is the grid square?", "ctx", blocking=True)
    journal.answer(work, q, "Yes.", "human:alice")
    go(work, cycles=1)
    assert len(calls(work)) == 1


def test_run_stops_at_once_when_the_goal_is_already_solid(work):
    write_node(work, "main", "definition", body="Done.")
    code, out = go(work)
    assert code == 0 and "Stopped: the goal is solid (" in out and "is yours to say. 0 cycle(s), $0.00" in out
    assert calls(work) == [] and rows(work) == []


def test_run_stops_when_the_agent_solves_the_goal(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "solve")
    _, out = go(work)
    assert "Stopped: the goal is solid (" in out and "is yours to say. 1 cycle(s)" in out and len(calls(work)) == 1


def test_run_stops_when_the_time_is_spent(work):
    code, out = go(work, hours=0.01)
    assert "Stopped: the time is spent" in out and calls(work) == []


def test_stop_file_made_during_a_cycle_ends_the_run_after_it(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "stop")
    _, out = go(work)
    assert "Stopped: you stopped it. 1 cycle(s)" in out and len(calls(work)) == 1
    assert not (work.root / ".mh" / "STOP").exists()


def test_a_stop_file_left_from_an_earlier_run_does_not_stop_a_new_one(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    (work.root / ".mh").mkdir(exist_ok=True)
    (work.root / ".mh" / "STOP").write_text("stop\n")
    go(work, cycles=1)
    assert len(calls(work)) == 1


def test_mh_run_stop_writes_the_stop_file(mh, work):
    r = mh("run", "--stop")
    assert r.code == 0 and "stops after its current cycle" in r.out
    assert (work.root / ".mh" / "STOP").read_text() == "stop\n"


def test_each_cycle_appends_one_line_to_the_run_ledger(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    monkeypatch.setenv("FAKE_COST", "0.25")
    go(work, cycles=3)
    r = rows(work)
    assert len(r) == 3
    assert [x["usd"] for x in r] == [0.25] * 3 and all(x["host"] == "fake" and x["turns"] == 3 and x["error"] == "" for x in r)
    assert r[0]["summary"].startswith("did a piece of work") and all(x["at"].endswith("Z") for x in r)
    assert [x["what"] for x in r] == ["cycle 1", "cycle 2", "cycle 3"]
    assert r[0]["solid"][1] >= r[0]["solid"][0] and len(r[0]["route"]) == 2


def test_the_run_ledger_is_committed_with_a_message_naming_the_cost(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    go(work, cycles=2)
    log = git_log(work)
    assert any(m.startswith("mh run: cycle 1 booked ($0.50") for m in log) and any(m.startswith("mh run: cycle 2 booked") for m in log)
    assert work.git("status", "--porcelain").stdout.strip() == ""


def test_work_the_agent_left_uncommitted_is_committed(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    go(work, cycles=1)
    assert "mh run: cycle 1, work the agent left uncommitted" in git_log(work)
    assert "blueprint/aux-0.md" in work.git("show", "--stat", "--format=", "HEAD~1").stdout


def test_run_works_in_a_folder_that_is_not_a_git_repository(work, monkeypatch):
    import shutil

    monkeypatch.setenv("FAKE_MODE", "edit")
    shutil.rmtree(work.root / ".git")
    _, out = go(work, cycles=2)
    assert "2 cycle(s) done" in out and len(rows(work)) == 2


def no_git_identity(project, tmp_path, monkeypatch):
    """A machine on which git was never told a name: seen on a CI runner, and it is every new machine."""
    empty = tmp_path / "empty-gitconfig"
    empty.write_text("")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(empty))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    for key in ("GIT_AUTHOR_NAME", "GIT_AUTHOR_EMAIL", "GIT_COMMITTER_NAME", "GIT_COMMITTER_EMAIL", "EMAIL"):
        monkeypatch.delenv(key, raising=False)
    project.git("config", "--unset", "user.name")
    project.git("config", "--unset", "user.email")
    project.git("config", "user.useConfigOnly", "true")


def test_run_does_not_start_when_git_cannot_commit_and_says_what_to_do(work, tmp_path, monkeypatch):
    no_git_identity(work, tmp_path, monkeypatch)
    code, out = go(work, cycles=1)
    assert code == 2 and "git config --global user.name" in out and "user.email" in out
    assert calls(work) == [] and rows(work) == []  # no agent was started and nothing was booked


def test_work_that_could_not_be_committed_is_not_counted_as_saved(work, tmp_path, monkeypatch):
    no_git_identity(work, tmp_path, monkeypatch)
    (work.root / "notes" / "left.md").write_text("left by an agent")
    assert runmod._save_leftovers(work, 1) is False


def test_run_prompt_has_the_method_the_brief_and_the_cycle(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    go(work, hours=3, usd=7, cycles=1)
    prompt = calls(work)[0]["prompt"]
    assert "This is cycle 1 of a run with 2 h" in prompt and "$7.00" in prompt
    assert "Working on the problem" in prompt and "Refute before you prove" in prompt  # the mh-work skill
    assert "where things stand (mh brief)" in prompt and "the route to the goal" in prompt and "FIRST repair" not in prompt


def test_run_prompt_says_how_to_stay_within_the_commands_a_run_allows(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    go(work, cycles=1)
    prompt = calls(work)[0]["prompt"]
    assert "one command per call" in prompt and "never with `cat >`" in prompt and "under the same list" in prompt


def test_run_prompt_lists_the_errors_the_agent_must_repair_first(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    (work.blueprint_dir / "bad.md").write_text("---\nkind: lemma\nstatus: reviewed\n---\nS\n")
    commit_all(work)
    go(work, cycles=1)
    assert "FIRST repair what `mh check` reports" in calls(work)[0]["prompt"] and "remove `status`" in calls(work)[0]["prompt"]


def test_run_marks_the_agent_as_headless_so_it_cannot_sign(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    go(work, cycles=1)
    assert calls(work)[0]["env_headless"] == "1"


def test_run_unattended_flag_selects_the_unattended_mode(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    p = edit_toml(work, "json = true", 'json = true\nwork = ["--W"]\nunattended = ["--U"]')
    commit_all(p)
    go(p, cycles=1)
    go(p, cycles=1, unattended=True)
    assert calls(work)[0]["argv"][-1] == "--W" and calls(work)[1]["argv"][-1] == "--U"


def test_run_with_an_unavailable_host_says_so_and_returns_2(work):
    code, out = go(work, host="ghost")
    assert code == 2 and "`ghost` is not installed or not on the PATH" in out and rows(work) == []


def test_run_is_not_started_on_a_program_that_sees_no_file_of_the_project(work, monkeypatch):
    monkeypatch.setenv("OPENMATHMODEL_PLATFORM_TOKEN", "nuc_oc_a-made-up-key")
    code, out = go(work, host="openmath")
    assert code == 2 and rows(work) == [] and "Running on" not in out
    assert "sees no file" in out and "mh review <id> --via openmath" in out and "--host" in out


def test_run_reports_progress_in_each_cycle(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    _, out = go(work, cycles=1)
    assert "cycle 1: " in out and "solid 1/2" not in out and "→" in out and "Running on fake" in out


def test_run_prints_the_last_lines_of_the_agents_report(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    _, out = go(work, cycles=1)
    assert "    next: more" in out


def test_ctrl_c_saves_the_work_and_stops_cleanly(work, monkeypatch):
    def boom(*a, **k):
        (work.blueprint_dir / "half.md").write_text("---\nkind: definition\ntitle: Half\n---\nA half-done thought.\n")
        raise KeyboardInterrupt

    monkeypatch.setattr(runmod, "headless", boom)
    code, out = go(work)
    assert code == 0 and "Stopped: you stopped it." in out
    assert any("left uncommitted" in m for m in git_log(work)) and work.git("status", "--porcelain").stdout.strip() == ""


def test_run_the_stop_reason_order_goal_before_everything(work, monkeypatch):
    write_node(work, "main", "definition", body="Done.")
    journal.add(work, "question", "Blocking?", "x", blocking=True)
    _, out = go(work, hours=0.001, cycles=1)
    assert "Stopped: the goal is solid" in out


# --- the CLI around it ---------------------------------------------------------------------------------------------------------------------------
def test_mh_run_refuses_while_the_question_is_not_accepted(mh, project, fake_agent):
    p = add_fake_host(project, fake_agent)
    r = mh("run", "--host", "fake", "--cycles", "1")
    assert r.code == 2 and "The question is not settled" in r.err and "mh problem accept" in r.err and not (p.journal_dir / "runs.jsonl").exists()


def test_mh_run_refuses_while_the_question_changed_since_acceptance(mh, work):
    work.problem_path.write_text(work.problem_text() + "\nA sneaky change.\n")
    r = mh("run", "--host", "fake", "--cycles", "1")
    assert r.code == 2 and "question has changed" in r.err and calls(work) == []


def test_mh_run_end_to_end(mh, work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    r = mh("run", "--host", "fake", "--cycles", "1", "--usd", "5", "--hours", "1")
    assert r.code == 0 and "Running on fake: at most 1 h and $5, 1 cycle(s)." in r.out and "Stopped: 1 cycle(s) done." in r.out
    assert len(rows(work)) == 1 and "unattended runs: 1, $0.50" in mh("status").out


def test_mh_run_takes_its_budget_from_the_config(mh, work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    p = projmod.load(work.root)
    assert p.config["run"]["hours"] == 2 and p.config["run"]["usd"] == 10
    r = mh("run", "--host", "fake", "--cycles", "1")
    assert "at most 2 h and $10" in r.out


def test_mh_run_uses_the_host_from_the_config(mh, work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    p = projmod.load(work.root)
    text = (p.root / "mh.toml").read_text().replace('host = "claude"', 'host = "fake"')
    (p.root / "mh.toml").write_text(text)
    r = mh("run", "--cycles", "1")
    assert r.code == 0 and "Running on fake" in r.out


def test_status_shows_unattended_spending_after_a_run(mh, work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    mh("run", "--host", "fake", "--cycles", "2")
    assert "unattended runs: 2, $1.00" in mh("status").out and json.loads(mh("status", "--json").out)["spent"]["usd"] == 1.0


# --- what the three full runs of the comparison taught the unattended run ----------------------------------------------------------------


def test_a_cycle_that_is_cut_off_is_booked_with_its_cost_and_with_what_was_committed_in_it(work, monkeypatch):
    work = edit_toml(work, "cycle_minutes = 45", "cycle_minutes = 0.02")
    commit_all(work)
    monkeypatch.setenv("FAKE_MODE", "commit")
    monkeypatch.setenv("FAKE_SLEEP", "10")
    monkeypatch.setenv("FAKE_ON_INTERRUPT", "report")
    _, out = go(work, cycles=1)
    r = rows(work)[0]
    assert r["error"].startswith("stopped after") and r["usd"] == 0.75
    assert r["summary"].startswith("The agent gave no report.") and "- early: a definition written before the cut" in r["summary"]
    assert "early: a definition written before the cut" in out          # and the mathematician is told at once


def test_a_cycle_without_a_report_and_without_a_commit_says_so(work, monkeypatch):
    monkeypatch.setenv("FAKE_RESULT", " ")
    go(work, cycles=1)
    assert rows(work)[0]["summary"] == "The agent gave no report, and nothing was committed in this cycle."


def test_the_agent_is_told_when_the_cycle_is_stopped(work, monkeypatch):
    import time
    monkeypatch.setenv("FAKE_MODE", "edit")
    go(work, cycles=1)
    call = calls(work)[0]
    ends = float(call["env_cycle_ends"])
    assert 44 * 60 < ends - time.time() < 45 * 60 + 5
    assert f"This cycle is stopped at {time.strftime('%H:%M', time.localtime(ends))}" in call["prompt"]
    assert "`mh next` says what is next and how long the cycle still has" in call["prompt"]


def test_the_cycle_ends_with_the_run_when_that_is_sooner(work, monkeypatch):
    import time
    monkeypatch.setenv("FAKE_MODE", "edit")
    go(work, hours=0.25, cycles=1)
    assert 14 * 60 < float(calls(work)[0]["env_cycle_ends"]) - time.time() < 15 * 60 + 5


def test_the_agent_is_told_to_go_on_while_time_is_left_and_to_stop_before_it_is_cut_off(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    go(work, cycles=1)
    prompt = calls(work)[0]["prompt"]
    assert "Do ONE piece of work" not in prompt
    assert "take the next piece" in prompt and "only if you expect to finish it" in prompt


def test_the_agent_is_told_to_decide_where_nobody_answers(work, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "edit")
    go(work, cycles=1)
    prompt = calls(work)[0]["prompt"]
    assert "assume the answer you think most likely" in prompt and "what you assumed" in prompt
    assert "only the mathematician may decide" in prompt


def test_mh_next_says_how_long_the_cycle_still_has(mh, work, monkeypatch):
    import time
    assert "This cycle" not in mh("next").out                               # nobody is cut off in a live session
    monkeypatch.setenv("MH_CYCLE_ENDS", str(time.time() + 21 * 60 + 30))
    out = mh("next").out
    assert "This cycle is stopped at " in out and "in 21 minutes" in out and "is lost" in out
    assert "This cycle" not in mh("next", "--json").out
    monkeypatch.setenv("MH_CYCLE_ENDS", str(time.time() - 5))
    assert "in 0 minutes" in mh("next").out
    monkeypatch.setenv("MH_CYCLE_ENDS", "soon")                             # not a time: said nothing, no crash
    assert "This cycle" not in mh("next").out
