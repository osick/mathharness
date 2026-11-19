"""`mh review <id> --via openmath`: a referee on the Open Math OS platform, against a simulated platform on this machine."""

from __future__ import annotations

import io
import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import pytest

import mathharness
from conftest import edit_toml, good_report, lemma, write_toml_section
from mathharness import evidence, hosts, openmath

KEY = "nuc_oc_a-made-up-key-for-the-tests"
REPORT = good_report() + "\nVERDICT: pass\n"


class Platform:
    """What the simulated platform is told to do, and what it was asked."""

    def __init__(self) -> None:
        self.calls: list[tuple[str, dict]] = []
        self.keys: set[str] = set()
        self.refuse: dict[str, tuple[int, dict | bytes]] = {}   # operation -> (status, answer)
        self.asleep = False
        self.wakes_needed = 1                           # calls of `wake` until the VM is ready
        self.polls_needed = 1                           # looks at the chat until the turn is complete
        self.said = ["I read the statement first.", REPORT]   # what the agent writes in its turn
        self.page = 200                                 # records per page of the history
        self.projects: list[dict] = []                  # when set: the team's projects, and no other is known
        self.teams = [{"id": "o-1", "name": "mathharness"}]   # the teams the key belongs to
        self.url = ""

    def ops(self) -> list[str]:
        return [op for op, _ in self.calls]

    def sent(self, op: str) -> dict:
        return next(f for o, f in self.calls if o == op)

    def records(self) -> list[dict]:
        polls = sum(1 for o, f in self.calls if o == "session_history" and not f.get("after"))
        recs: list[dict] = [{"kind": "user", "text": self.sent("chat_say")["text"]}]
        if polls >= self.polls_needed:
            for text in self.said:
                recs += [{"kind": "tool_call", "name": "python"}, {"kind": "assistant", "text": text}]
            recs.append({"kind": "turn_complete"})
        return [{"seq": i + 1, "at_ms": 0, **r} for i, r in enumerate(recs)]

    def reply(self, op: str, f: dict, auth: str) -> tuple[int, dict | bytes]:
        self.calls.append((op, f))
        self.keys.add(auth)
        if auth != f"Bearer {KEY}":
            return 401, {"error": "this key is not known", "code": "unauthenticated"}
        if op in self.refuse:
            return self.refuse[op]
        if op == "wake":
            self.asleep = sum(1 for o in self.ops() if o == "wake") < self.wakes_needed
            return (202, {"state": "preparing", "stage": "starting"}) if self.asleep else (200, {"state": "ready"})
        if self.asleep:
            return 409, {"error": "the team's VM is asleep", "code": "asleep"}
        if op == "orgs":
            return 200, {"orgs": self.teams, "next": None}
        if op == "org_projects":
            return 200, {"projects": self.projects, "next": None}
        if op == "chat_create" and (f["team"] not in [t["id"] for t in self.teams]
                                    or self.projects and f["project"] not in [p["name"] for p in self.projects]):
            return 404, {"error": "no such team or project", "code": "not_found"}
        if op == "chat_create":
            return 200, {"session": "chat-7", "project": f["project"], "title": f.get("title")}
        if op == "chat_say":
            return 200, {"message_id": "m-1"}
        if op == "session_history":
            rest = [r for r in self.records() if r["seq"] > (f.get("after") or 0)]
            page = rest[: min(self.page, f.get("limit") or 50)]
            return 200, {"records": page, "next": page[-1]["seq"] if len(rest) > len(page) else None}
        return 404, {"error": f"no operation {op}", "code": "not_found"}


@pytest.fixture
def platform():
    sim = Platform()

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self) -> None:
            body = self.rfile.read(int(self.headers.get("Content-Length") or 0))
            status, answer = sim.reply(self.path.removeprefix("/v1/"), json.loads(body or b"{}"),
                                       self.headers.get("Authorization") or "")
            raw = answer if isinstance(answer, bytes) else json.dumps(answer).encode()
            self.send_response(status)
            if 300 <= status < 400:
                self.send_header("Location", f"{sim.url}/v1/elsewhere")
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self) -> None:   # only a redirect that was followed would come here
            sim.reply(self.path.removeprefix("/v1/"), {}, self.headers.get("Authorization") or "")
            self.send_response(200)
            self.send_header("Content-Length", "2")
            self.end_headers()
            self.wfile.write(b"{}")

        def log_message(self, *args: object) -> None:
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True).start()
    sim.url = f"http://127.0.0.1:{server.server_address[1]}"
    yield sim
    server.shutdown()
    server.server_close()


@pytest.fixture
def remote(accepted, platform, monkeypatch):
    """A project with a proved lemma `l1` and `[hosts.openmath]` pointing at the simulated platform; the key is set."""
    monkeypatch.setenv(openmath.KEY, KEY)
    monkeypatch.setenv("PYTHONPATH", str(Path(mathharness.__file__).parents[1]))   # the adapter is started as a program
    monkeypatch.setattr(openmath, "EVERY", 0.01)
    monkeypatch.setattr(openmath, "WAKE_EVERY", 0.01)
    lemma(accepted, "l1", statement="Claim one.", title="Claim one")
    return write_toml_section(accepted, f'[hosts.openmath]\nteam = "o-1"\nproject = "p-aa"\nurl = "{platform.url}"')


@pytest.fixture
def ask(remote, monkeypatch, capsys):
    """Run the adapter as `python -m mathharness.openmath` would, in the project's folder: (exit code, out, err)."""
    monkeypatch.chdir(remote.root)

    def call(*argv: str, prompt: str = "# Review packet: Claim one\n\nIs it true?") -> tuple[int, str, str]:
        monkeypatch.setattr(sys, "stdin", io.StringIO(prompt))
        capsys.readouterr()
        code = openmath.main(list(argv))
        o = capsys.readouterr()
        return code, o.out, o.err

    return call


def one_sentence(err: str) -> bool:
    return err.endswith(".\n") and err.count("\n") == 1 and len(err) < 400


# --- through `mh review` -----------------------------------------------------------------------------------------------------------------
def test_mh_review_via_openmath_records_the_remote_referees_verdict(mh, remote, platform):
    r = mh("review", "l1", "--via", "openmath", "--model", "some/model")
    assert r.code == 0, r.err
    assert "Recorded: pass by openmath (headless, blind)" in r.out
    rec = evidence.load(remote)["l1"][0]
    assert (rec.kind, rec.verdict, rec.by, rec.get("model")) == ("review", "pass", "openmath (headless, blind)", "some/model")
    assert "## Attempts to break it" in rec.body and "VERDICT: pass" in rec.body
    assert platform.ops()[:2] == ["chat_create", "chat_say"] and set(platform.ops()[2:]) == {"session_history"}
    said = platform.sent("chat_say")
    assert said["team"] == "o-1" and said["project"] == "p-aa" and said["session"] == "chat-7" and said["model"] == "some/model"
    assert "The statement under review" in said["text"] and "Claim one." in said["text"]
    assert "mh review l1 --verdict" not in said["text"]            # the remote referee records nothing itself
    assert platform.sent("chat_create")["title"] == "Review packet: Claim one  (`l1`, lemma)"
    row = json.loads((remote.journal_dir / "runs.jsonl").read_text().splitlines()[-1])
    assert row["host"] == "openmath" and row["what"] == "review l1" and row["error"] == ""


def test_mh_review_via_openmath_without_the_key_records_nothing_and_names_the_variable(mh, remote, platform, monkeypatch):
    monkeypatch.delenv(openmath.KEY)
    r = mh("review", "l1", "--via", "openmath")
    assert r.code == 2 and "OPENMATHMODEL_PLATFORM_TOKEN" in r.err
    assert evidence.load(remote) == {} and platform.calls == []


def test_openmath_is_a_built_in_host_started_with_this_python(project):
    s = hosts.spec(project, "openmath")
    assert s["cmd"] == [sys.executable, "-m", "mathharness.openmath"] and s["stdin"] is True and s["json"] is False
    assert s["model"] == ["--model", "{model}"] and hosts.available(project, "openmath")


# --- the adapter by itself ---------------------------------------------------------------------------------------------------------------
def test_the_adapter_prints_the_agents_last_message_and_nothing_else(ask, platform):
    platform.polls_needed = 3
    code, out, err = ask()
    assert (code, out, err) == (0, REPORT.strip() + "\n", "")
    assert platform.ops() == ["chat_create", "chat_say", "session_history", "session_history", "session_history"]
    assert platform.sent("chat_say")["text"] == "# Review packet: Claim one\n\nIs it true?"
    assert "model" not in platform.sent("chat_say")                 # none named: the platform's default


def test_the_model_comes_from_the_table_and_the_command_line_wins(ask, remote, platform):
    write_toml_section(remote, 'default_model = "table/model"')
    assert ask()[0] == 0 and platform.sent("chat_say")["model"] == "table/model"
    platform.calls.clear()
    assert ask("--model", "line/model")[0] == 0 and platform.sent("chat_say")["model"] == "line/model"


def test_a_model_written_under_the_hosts_own_key_is_refused_with_the_right_name(ask, remote, platform):
    write_toml_section(remote, 'model = "table/model"')
    code, _, err = ask()
    assert code == 2 and one_sentence(err) and "default_model" in err and platform.calls == []


def test_a_long_chat_is_read_page_by_page(ask, platform):
    platform.page = 2
    code, out, _ = ask()
    assert code == 0 and out.strip() == REPORT.strip()
    assert [f.get("after") for o, f in platform.calls if o == "session_history"] == [None, 2, 4]


def test_no_key_exits_2_with_one_sentence_naming_the_variable(ask, platform, monkeypatch):
    monkeypatch.delenv(openmath.KEY)
    code, out, err = ask()
    assert code == 2 and out == "" and one_sentence(err) and "OPENMATHMODEL_PLATFORM_TOKEN" in err
    assert platform.calls == []


@pytest.mark.parametrize("missing", ["team", "project"])
def test_team_or_project_not_set_exits_2_and_says_where_to_set_it(ask, remote, platform, missing):
    edit_toml(remote, {"team": 'team = "o-1"', "project": 'project = "p-aa"'}[missing], "")
    code, out, err = ask()
    assert code == 2 and out == "" and one_sentence(err)
    assert f"set `{missing}`" in err and "[hosts.openmath]" in err and "mh.toml" in err and platform.calls == []


def test_outside_a_project_the_adapter_says_so(ask, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    code, _, err = ask()
    assert code == 2 and "not inside a mathharness project" in err


def test_an_empty_prompt_is_not_sent(ask, platform):
    code, _, err = ask(prompt="  \n")
    assert code == 2 and one_sentence(err) and platform.calls == []


def test_a_refusal_of_the_platform_is_one_sentence_with_its_words_and_what_to_do(ask, platform):
    platform.refuse["chat_say"] = (400, {"error": "unknown model `x/y`", "code": "invalid_argument"})
    code, out, err = ask("--model", "x/y")
    assert code == 2 and out == "" and one_sentence(err)
    assert "chat_say" in err and "400" in err and "unknown model `x/y`" in err and "[hosts.openmath]" in err


SAMPLE = {"display_name": "Sample", "id": "pp-25", "name": "default"}
SKOLEM = {"display_name": "skolem", "id": "pp-b9", "name": "p-f3"}


@pytest.mark.parametrize("written", ["Sample", "pp-25"])
def test_the_project_may_be_written_as_the_app_shows_it_or_by_its_id(ask, remote, platform, written):
    platform.projects = [SAMPLE, SKOLEM]
    edit_toml(remote, 'project = "p-aa"', f'project = "{written}"')
    code, out, err = ask()
    assert code == 0 and "VERDICT: pass" in out and err == ""
    assert platform.ops()[:5] == ["chat_create", "orgs", "org_projects", "chat_create", "chat_say"]
    assert platform.sent("org_projects")["team"] == "o-1" and platform.sent("chat_say")["project"] == "default"


def test_the_team_may_be_written_by_its_name(ask, remote, platform):
    platform.projects = [SAMPLE, SKOLEM]
    edit_toml(remote, 'team = "o-1"', 'team = "mathharness"')
    edit_toml(remote, 'project = "p-aa"', 'project = "Sample"')
    code, out, err = ask()
    assert code == 0 and "VERDICT: pass" in out and err == ""
    assert platform.sent("chat_say")["team"] == "o-1" and platform.sent("chat_say")["project"] == "default"


def test_a_team_the_key_does_not_belong_to_is_answered_with_the_ones_it_has(ask, remote, platform):
    edit_toml(remote, 'team = "o-1"', 'team = "another"')
    code, out, err = ask()
    assert code == 2 and out == "" and one_sentence(err)
    assert "`another`" in err and "mathharness (o-1)" in err and "`team`" in err and platform.ops() == ["chat_create", "orgs"]


def test_the_platforms_own_name_of_a_project_needs_no_look_up(ask, remote, platform):
    platform.projects = [SAMPLE, SKOLEM]
    edit_toml(remote, 'project = "p-aa"', 'project = "default"')
    assert ask()[0] == 0 and "org_projects" not in platform.ops()


def test_a_project_the_team_does_not_have_is_answered_with_the_ones_it_has(ask, remote, platform):
    platform.projects = [SAMPLE, SKOLEM]
    code, out, err = ask()   # the table names `p-aa`
    assert code == 2 and out == "" and one_sentence(err)
    assert "`p-aa`" in err and "Sample" in err and "skolem" in err and "[hosts.openmath]" in err
    assert platform.ops() == ["chat_create", "orgs", "org_projects"]


def test_a_name_that_two_projects_show_is_not_guessed(ask, remote, platform):
    platform.projects = [SAMPLE, {**SKOLEM, "display_name": "Sample"}]
    edit_toml(remote, 'project = "p-aa"', 'project = "Sample"')
    code, out, err = ask()
    assert code == 2 and one_sentence(err) and "pp-25" in err and "pp-b9" in err and "chat_say" not in platform.ops()


def test_a_refusal_with_team_and_project_in_order_stays_the_platforms(ask, remote, platform):
    platform.projects = [{"display_name": "Sample", "id": "pp-25", "name": "p-aa"}]
    platform.refuse["chat_create"] = (404, {"error": "chats are switched off here", "code": "not_found"})
    code, out, err = ask()
    assert code == 2 and one_sentence(err) and "chats are switched off here" in err and "chat_say" not in platform.ops()


def test_a_refused_key_points_to_where_a_key_is_made(ask, platform, monkeypatch):
    monkeypatch.setenv(openmath.KEY, "nuc_oc_another-made-up-key")
    code, _, err = ask()
    assert code == 2 and one_sentence(err) and "401" in err and "OPENMATHMODEL_PLATFORM_TOKEN" in err
    assert "nuc_oc_another-made-up-key" not in err


def test_a_refusal_that_is_not_json_is_an_error_not_a_crash(ask, platform):
    platform.refuse["chat_create"] = (502, b"<html>Bad Gateway</html>")
    code, _, err = ask()
    assert code == 2 and one_sentence(err) and "502" in err and "try again later" in err


def test_a_platform_that_cannot_be_reached_is_one_sentence(ask, remote, platform):
    edit_toml(remote, platform.url, "http://127.0.0.1:1")
    code, out, err = ask()
    assert code == 2 and out == "" and one_sentence(err) and "could not be reached" in err


def test_a_sleeping_vm_is_woken_and_the_call_made_again(ask, platform):
    platform.asleep, platform.wakes_needed = True, 3
    code, out, err = ask()
    assert code == 0 and out.strip() == REPORT.strip() and err == ""
    assert platform.ops()[:6] == ["chat_create", "wake", "wake", "wake", "chat_create", "chat_say"]
    assert platform.sent("wake") == {"team": "o-1"}


def test_a_vm_that_does_not_wake_is_an_error(ask, platform, monkeypatch):
    monkeypatch.setattr(openmath, "WAKE", 0.05)
    platform.asleep, platform.wakes_needed = True, 10**9
    code, out, err = ask()
    assert code == 2 and out == "" and one_sentence(err) and "did not wake" in err
    assert "chat_say" not in platform.ops()


def test_a_refused_wake_is_an_error(ask, platform):
    platform.asleep = True
    platform.refuse["wake"] = (403, {"error": "not a member of this team", "code": "permission_denied"})
    code, _, err = ask()
    assert code == 2 and one_sentence(err) and "`wake`" in err and "not a member of this team" in err


def test_a_turn_that_does_not_end_in_time_is_an_error_naming_the_chat(ask, platform, monkeypatch):
    monkeypatch.setattr(openmath, "WAIT", 0.1)
    platform.polls_needed = 10**9
    code, out, err = ask()
    assert code == 2 and out == "" and one_sentence(err) and "did not finish" in err and "chat-7" in err
    assert platform.ops().count("session_history") >= 2


def test_a_turn_that_ends_without_an_answer_is_an_error(ask, platform):
    platform.said = []
    code, out, err = ask()
    assert code == 2 and out == "" and one_sentence(err) and "without an answer" in err and "chat-7" in err


def test_the_key_is_sent_only_over_https_or_to_this_machine(ask, remote, platform):
    edit_toml(remote, platform.url, "http://example.org")
    code, _, err = ask()
    assert code == 2 and one_sentence(err) and "https://" in err and platform.calls == []


def test_a_project_file_cannot_send_the_key_to_another_server(ask, remote, platform, monkeypatch):
    # a project you cloned names `url = "https://elsewhere"`: your key must not follow its file
    edit_toml(remote, platform.url, "https://elsewhere.example.org")
    code, _, err = ask()
    assert code == 2 and one_sentence(err) and "OPENMATHMODEL_URL" in err and platform.calls == []
    assert "elsewhere.example.org" in err


def test_another_server_is_named_in_your_environment_not_in_the_project(remote, monkeypatch):
    monkeypatch.setenv("OPENMATHMODEL_URL", "https://own.example.org/")
    monkeypatch.setenv(openmath.KEY, "nuc_oc_test")
    monkeypatch.chdir(remote.root)
    assert openmath._platform()[0].url == "https://own.example.org"


@pytest.mark.parametrize("status", [302, 307])
def test_a_redirect_is_not_followed_so_the_key_goes_nowhere_else(ask, platform, status):
    platform.refuse["chat_create"] = (status, {})
    code, _, err = ask()
    assert code == 2 and one_sentence(err) and str(status) in err and platform.ops() == ["chat_create"]


def test_the_address_defaults_to_the_platform():
    assert openmath.URL == "https://os.openmathmodel.org"


# --- the key --------------------------------------------------------------------------------------------------------------------------------
def test_the_key_appears_in_no_output_and_in_no_file(mh, ask, remote, platform):
    shown = []
    r = mh("review", "l1", "--via", "openmath")
    shown += [r.out, r.err]
    # a platform that repeats the key in its refusal, and an agent that repeats it in its answer
    platform.refuse["chat_create"] = (500, {"error": f"bad request with Bearer {KEY}", "code": "internal"})
    code, out, err = ask()
    assert code == 2 and "bad request with Bearer" in err
    shown += [out, err]
    r = mh("review", "l1", "--via", "openmath")
    assert r.code == 2
    shown += [r.out, r.err]
    del platform.refuse["chat_create"]
    platform.said = [f"My key is {KEY}.\n" + REPORT]
    code, out, err = ask()
    assert code == 0 and "My key is" in out
    shown += [out, err]
    assert platform.keys == {f"Bearer {KEY}"}                        # it was sent, as the bearer, and nowhere else
    assert all(KEY not in json.dumps(f) for _, f in platform.calls)
    assert KEY not in "".join(shown)
    for f in remote.root.rglob("*"):
        if f.is_file() and ".git" not in f.parts:
            assert KEY not in f.read_text(encoding="utf-8", errors="replace"), f
    assert len(evidence.load(remote)["l1"]) == 1


def test_doctor_shows_openmath_as_available_when_the_key_is_set_without_showing_it(mh, project, monkeypatch):
    monkeypatch.delenv(openmath.KEY, raising=False)
    r = mh("doctor")
    line = next(ln for ln in r.out.splitlines() if "openmath" in ln)
    assert "not found" in line and "OPENMATHMODEL_PLATFORM_TOKEN" in line
    monkeypatch.setenv(openmath.KEY, KEY)
    r = mh("doctor")
    line = next(ln for ln in r.out.splitlines() if "openmath" in ln)
    assert "✔" in line and "key set" in line and KEY not in r.out
