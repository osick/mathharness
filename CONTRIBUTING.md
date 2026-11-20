# Contributing

Bug reports, questions and worked examples are as welcome as code:
[the issue tracker](https://github.com/osick/mathharness/issues). The most useful report is a project (or a
small copy of one) in which `mh` said something that was wrong or hard to understand, with the output of
`mh doctor`.

## Working on the code

```bash
uv venv && uv pip install -e . pytest pytest-cov ruff mypy
.venv/bin/python -m pytest -q             # about 20 seconds
.venv/bin/python -m ruff check src tests
.venv/bin/python -m mypy
```

[AGENTS.md](AGENTS.md) says how the code base is laid out and what to hold on to; it is written for agents and
reads just as well for people. In short:

- **No runtime dependencies.** `mh` runs on a bare Python 3.11.
- **The harness never calls a model.** It starts agent programs and reads what they report.
- **Status is computed** in `status.py` from the check records and nowhere else. A change there, or to what a
  seal covers, needs its tests first and a very good reason: it can void the checks of every project.
- **Small is a feature.** A new command, record type or config key needs a reason a mathematician would give.
  A better sentence in a skill (`src/mathharness/data/skills/`) is often the better change.
- **Plain words** wherever a mathematician reads: messages, skills, docs.

A change comes with its tests, keeps the suite, the linter and the type check clean, and adds a line to
`CHANGELOG.md` under "Unreleased". After a change under `src/mathharness/data/`, run `mh upgrade` in
each folder of `examples/`.

## Sharing a worked project

A project that was really worked with mathharness - with its dead ends and its costs - is worth more to the
next reader than a feature. If yours can be public, open an issue with its address.
