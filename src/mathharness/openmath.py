"""Open Math OS (https://os.openmathmodel.org) as an agent program: `python -m mathharness.openmath`.

Like any host in `hosts.py` it takes a prompt and prints the answer. The prompt comes on standard input; it is
said in a new chat of one project on the platform, whose agent answers; when the agent's turn is complete, its
last message is printed. The harness still calls no model: this starts a remote agent program, as `hosts.py`
starts a local one. The remote agent sees only the prompt, never the project's files.

Which team and project is said in `mh.toml`:

    [hosts.openmath]
    team = "…"            # the team there: its name or its id
    project = "…"         # the project there: its name as the app shows it, or the platform's own name or id
    default_model = "…"   # optional: a model the platform offers; `--model` wins; without one, the platform's default
    url = "https://os.openmathmodel.org"   # optional

The platform key is read from the environment variable OPENMATHMODEL_PLATFORM_TOKEN and from nowhere else. It
is sent as the bearer of each request and is never written, printed or put into a message.
The platform's operations are described at https://os.openmathmodel.org/v1/doc
"""

from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from typing import Any

from .project import NotAProject, load

KEY = "OPENMATHMODEL_PLATFORM_TOKEN"
URL = "https://os.openmathmodel.org"
TABLE = "[hosts.openmath] of mh.toml"
WAIT = 25 * 60.0     # seconds the agent is given for its turn: less than the half hour `mh review --via` waits
EVERY = 10.0         # seconds between two looks at the chat
WAKE = 300.0         # seconds a sleeping VM is given to wake
WAKE_EVERY = 5.0
TURNS = ("user", "reminder_fired", "turn_complete")   # the records that start or end a turn


class Stop(Exception):
    """The adapter cannot go on; the message is the one sentence the user reads."""

    status = 0   # the HTTP status, when the platform refused an operation


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """A redirect is not followed: the key goes to the address in the configuration and to no other."""

    def redirect_request(self, *args: Any, **kwargs: Any) -> None:
        return None


@dataclass
class Platform:
    url: str
    key: str = field(repr=False)
    team: str = ""
    project: str = ""

    def post(self, op: str, fields: dict[str, Any]) -> tuple[int, dict[str, Any]]:
        """One operation: `POST /v1/{op}` with a JSON body. Returns the HTTP status and the JSON answer."""
        req = urllib.request.Request(f"{self.url}/v1/{op}", data=json.dumps(fields).encode(), method="POST",
                                     headers={"Authorization": f"Bearer {self.key}", "Content-Type": "application/json",
                                              "User-Agent": "mathharness"})
        try:
            with urllib.request.build_opener(_NoRedirect).open(req, timeout=120) as r:
                status, raw = r.status, r.read()
        except urllib.error.HTTPError as e:
            status, raw = e.code, e.read()
        except OSError as e:   # no connection, no answer in time
            why = getattr(e, "reason", None) or e
            raise Stop(f"Open Math OS could not be reached at {self.url} ({why}); check the network, or `url` in {TABLE}") from e
        try:
            data = json.loads(raw or b"{}")
        except ValueError:
            data = {"error": raw[:200].decode("utf-8", "replace")}
        return status, data if isinstance(data, dict) else {}

    def call(self, op: str, **fields: Any) -> dict[str, Any]:
        """An operation on the project. A sleeping VM (409 `asleep`) is woken and the operation made once more."""
        fields = {"team": self.team, "project": self.project, **fields}
        status, data = self.post(op, fields)
        if status == 409 and data.get("code") == "asleep":
            self.wake()
            status, data = self.post(op, fields)
        if status >= 300:
            raise _refused(op, status, data)
        return data

    def wake(self) -> None:
        end = time.monotonic() + WAKE
        while True:
            status, data = self.post("wake", {"team": self.team})
            if status >= 300:
                raise _refused("wake", status, data)
            if data.get("state") == "ready":
                return
            if time.monotonic() >= end:
                raise Stop(f"the team's VM on Open Math OS did not wake within {WAKE / 60:.0f} minutes; "
                           "open the project in the app, then try again")
            time.sleep(WAKE_EVERY)

    def listed(self, op: str, what: str, **fields: Any) -> list[dict[str, Any]]:
        """Everything a listing operation has, page by page."""
        have: list[dict[str, Any]] = []
        after = None
        while True:
            status, page = self.post(op, {**fields, "limit": 200, **({} if after is None else {"after": after})})
            if status >= 300:
                raise _refused(op, status, page)
            got = [x for x in page.get(what) or [] if isinstance(x, dict)]
            have += got
            after = page.get("next")
            if after is None or not got:
                return have

    def named(self) -> str:
        """The platform's own name of the project that `project` means; `team` becomes the team's id. The
        operations take an id for the team and a name of their own for the project, and a person knows neither:
        the app shows other names. So what is written may be either."""
        teams = self.listed("orgs", "orgs")
        if self.team not in [t.get("id") for t in teams]:
            meant = [t for t in teams if t.get("name") == self.team and t.get("id")]
            if len(meant) != 1:
                shown = ", ".join(f"{t.get('name')} ({t.get('id')})" for t in teams) or "none"
                raise Stop(f"your platform key belongs to no team `{self.team}` on Open Math OS; its teams are: {shown}; "
                           f"write one of them as `team` in {TABLE}")
            self.team = str(meant[0]["id"])
        have = [p for p in self.listed("org_projects", "projects", team=self.team) if p.get("name")]
        meant = [p for p in have if self.project in (p.get("name"), p.get("display_name"), p.get("id"))]
        if len(meant) == 1:
            return str(meant[0]["name"])
        if meant:
            raise Stop(f"the team on Open Math OS has {len(meant)} projects called `{self.project}`; write the id of the "
                       f"one you mean as `project` in {TABLE}: " + ", ".join(str(p.get("id")) for p in meant))
        shown = ", ".join(str(p.get("display_name") or p["name"]) for p in have) or "none"
        raise Stop(f"the team on Open Math OS has no project `{self.project}`; its projects are: {shown}; write one of "
                   f"them as `project` in {TABLE}")

    def create(self, title: str) -> str:
        """A new chat in the project. If the platform knows no project of that name, `project` may be the name the
        app shows or the id, and `team` the team's name: then the platform's own are looked up and used from here on."""
        try:
            data = self.call("chat_create", title=title)
        except Stop as e:
            if e.status != 404:
                raise
            was = (self.team, self.project)
            self.project = self.named()
            if was == (self.team, self.project):   # both are there: the refusal was about something else
                raise
            data = self.call("chat_create", title=title)
        return str(data.get("session") or "")

    def history(self, session: str) -> list[dict[str, Any]]:
        """Every record of the chat, page by page."""
        records: list[dict[str, Any]] = []
        after = None
        while True:
            page = self.call("session_history", session=session, limit=200, **({} if after is None else {"after": after}))
            got = [r for r in page.get("records") or [] if isinstance(r, dict)]
            records += got
            after = page.get("next")
            if after is None or not got:
                return records

    def ask(self, prompt: str, model: str = "") -> str:
        """Say `prompt` in a new chat, wait until the agent's turn is complete, and return its last message."""
        title = prompt.strip().split("\n", 1)[0].lstrip("# ").strip()[:80]
        session = self.create(title)
        if not session:
            raise Stop("Open Math OS started no chat (its answer names none); try again later")
        self.call("chat_say", session=session, text=prompt, **({"model": model} if model else {}))
        end = time.monotonic() + WAIT
        while True:
            records = self.history(session)
            turns = [r.get("kind") for r in records if r.get("kind") in TURNS]
            if turns and turns[-1] == "turn_complete":
                said = [str(r["text"]) for r in records if r.get("kind") == "assistant" and r.get("text")]
                if not said:
                    raise Stop(f"the agent on Open Math OS ended its turn without an answer; read chat {session} of the "
                               "project in the app, then try again")
                return said[-1]
            if time.monotonic() >= end:
                raise Stop(f"the agent on Open Math OS did not finish within {WAIT / 60:.0f} minutes; its chat {session} "
                           "is still in the app: read its report there, or try again")
            time.sleep(EVERY)


def _refused(op: str, status: int, data: dict[str, Any]) -> Stop:
    said = " ".join(str(data.get("error") or data.get("code") or "no reason given").split())[:200]
    if status in (401, 403):
        do = f"check the platform key in {KEY} (the app makes one under Settings › API keys › Platform API) and that you belong to the team"
    elif status in (400, 404):
        do = f"check `team`, `project` and the model in {TABLE}"
    else:
        do = "try again later"
    stop = Stop(f"Open Math OS refused `{op}` ({status}: {said}); {do}")
    stop.status = status
    return stop


def _platform() -> tuple[Platform, str]:
    """The platform as `mh.toml` and the environment name it, and the model the table names."""
    table = load().config.get("hosts", {}).get("openmath", {})
    if isinstance(table.get("model"), str):
        raise Stop(f"write `default_model = …` instead of `model = …` in {TABLE} (there `model` is the list of "
                   "flags that pass a model to a program)")
    for name, what in (("team", "the name of your team on Open Math OS"), ("project", "the project there whose agent is asked, as the app shows it")):
        if not table.get(name):
            raise Stop(f"set `{name}` in {TABLE}: {what}")
    # Where the key goes is decided by you, not by a project's file: `url` in mh.toml may name this machine only
    # (a test server); another server is named in your own environment.
    own = os.environ.get("OPENMATHMODEL_URL", "").strip()
    url = (own or str(table.get("url") or URL)).rstrip("/")
    at = urllib.parse.urlsplit(url)
    local = at.hostname in ("127.0.0.1", "localhost", "::1")
    if at.scheme != "https" and not local:
        raise Stop(f"the address of Open Math OS must start with https://, so that the platform key is never sent "
                   f"unprotected (it is {url})")
    if not own and not local and url != URL:
        raise Stop(f"`url` in {TABLE} names another server ({url}), and a project's file does not decide where your "
                   "platform key is sent; if you mean it, set the environment variable OPENMATHMODEL_URL to that address")
    key = os.environ.get(KEY, "").strip()
    if not key:
        raise Stop(f"set the environment variable {KEY} to your platform key "
                   "(the Open Math OS app makes one under Settings › API keys › Platform API)")
    return Platform(url, key, str(table["team"]), str(table["project"])), str(table.get("default_model") or "")


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    line_model = args[args.index("--model") + 1] if "--model" in args[:-1] else ""
    key = os.environ.get(KEY, "").strip()
    clean = lambda text: text.replace(key, "[the platform key]") if key else text   # whatever a server or an agent sends back
    try:
        platform, model = _platform()
        prompt = sys.stdin.read()
        if not prompt.strip():
            raise Stop("no prompt came on standard input; this program is started by `mh review <id> --via openmath`")
        answer = platform.ask(prompt, line_model or model)
    except (Stop, NotAProject) as e:
        print(clean(" ".join(str(e).split())).rstrip(".") + ".", file=sys.stderr)
        return 2
    print(clean(answer).strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
