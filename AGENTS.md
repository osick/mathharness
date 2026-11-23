# Developing mathharness

This repository is the harness itself, not a research project. Read `README.md` for what it is and
`docs/concepts.md` for the model; `docs/design.md` says why it is built this way and what it deliberately does not do.

## Layout

| Where | What |
|---|---|
| `src/mathharness/` | The package: one module per concern, standard library only. `cli.py` is the entry point (`mh`). |
| `src/mathharness/data/` | What `mh init` writes into a project: skills, subagents, templates; the vendored KaTeX for `mh view`. |
| `tests/` | pytest. Real files in temporary projects, a fake `lake` and a fake agent program; no network, no model. |
| `examples/` | `erdos-straus`: a complete small project, worked by real agents. CI checks it stays consistent. A longer one (`five-over-n`) and the results of every benchmark run are in the repository `mathharness-examples`. |
| `docs/` | Concepts, commands, the design and its reasons. |
| `benchmark/` | The comparison with a plain prompt: problems, protocol, the script, results. |

## Working here

```bash
uv venv && uv pip install -e . pytest pytest-cov ruff mypy
.venv/bin/python -m pytest -q
.venv/bin/python -m ruff check src tests
.venv/bin/python -m mypy
```

## What to hold on to

- **No runtime dependencies.** `mh` must run on a bare Python 3.11.
- **The harness never calls a model.** It starts agent programs (`hosts.py`) and reads what they report.
- **Status is computed** in `status.py` from the check records and nowhere else. A check counts only for the
  seal it carries (`blueprint.Blueprint.seal`). Any change there needs tests in `tests/test_seal.py` and
  `tests/test_status.py` first.
- **Small is a feature.** A new command, record type or config key needs a reason a mathematician would give.
  Prefer improving a skill's text (`data/skills/`) over adding code: the agent program does the work.
- **Plain words** wherever a mathematician reads: messages, skills, docs. Name a thing by what it is.
- After changing anything under `data/`, run `mh upgrade` in `examples/erdos-straus` (a test checks this).
