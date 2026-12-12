"""The project page's command reference names every command and every option `mh` has."""

import argparse
import re
from pathlib import Path

from mathharness.cli import build_parser

PAGE = Path(__file__).resolve().parent.parent / "site" / "commands.html"


def _commands() -> dict[str, argparse.ArgumentParser]:
    sub = next(a for a in build_parser()._actions if isinstance(a, argparse._SubParsersAction))
    hidden = {c.dest for c in sub._choices_actions if c.help == argparse.SUPPRESS}
    return {name: p for name, p in sub.choices.items() if name not in hidden and name != "hook"}


def _section(html: str, name: str) -> str:
    m = re.search(rf'<article class="cmd" id="cmd-{re.escape(name)}">(.*?)</article>', html, re.S)
    assert m, f"site/commands.html has no section for `mh {name}`"
    return m.group(1)


def test_every_command_and_option_is_on_the_page():
    html = PAGE.read_text(encoding="utf-8")
    missing = []
    for name, parser in _commands().items():
        section = _section(html, name)
        for action in parser._actions:
            for flag in action.option_strings:
                if flag.startswith("--") and flag != "--help" and flag not in section:
                    missing.append(f"mh {name} {flag}")
    assert not missing, "not described in site/commands.html: " + ", ".join(missing)


def test_the_page_lists_no_command_mh_does_not_have():
    html = PAGE.read_text(encoding="utf-8")
    on_page = set(re.findall(r'id="cmd-([a-z-]+)"', html))
    assert on_page == set(_commands())
