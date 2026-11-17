# Commands

`mh` (also installed as `mathharness`). Every command works from anywhere inside a project; `-C <dir>` names
another one. `mh <command> --help` lists the options. With no command, `mh` prints the status.

## What you use

| Command | What it does |
|---|---|
| `mh init [folder] [--title "..."]` | Start a project: the folders, `PROBLEM.md` to fill in, the agents' instructions, a git repository with a pre-commit check. |
| `mh status [--all] [--json]` | Where the research stands: the goal, how much of the route is solid, what needs you, what is next, the route. `--all` adds what is off the route. |
| `mh view [--serve] [--open] [--single-file]` | The research as one page: the graph, every statement with its proof and checks, dead ends, the journal. `--serve` keeps it live on `localhost:8377`; `--single-file` writes one HTML file you can mail. Works offline. |
| `mh show <id>` | One statement: its text, its status and the reasons, what it uses, its checks. |
| `mh run [--hours H] [--usd D] [--cycles N] [--host claude\|codex] [--model M]` | Let the agent work unattended inside a budget. `mh run --stop` ends it after the current piece of work. |
| `mh sign <id> [--note "..."]` | You read a statement and found it correct. `--gap "why"` or `--false "why"` records your rejection. Stands above any agent's review. |
| `mh answer <number> "..."` | Answer a question an agent asked you, by its number in `mh status`. |
| `mh problem accept [--reason "..."]` | Accept `PROBLEM.md` as written. Needed once at the start, and again - with a reason - whenever you change the question. `mh problem show` prints it. |
| `mh paper [--solid-only]` | Write `paper/statements.tex` (regenerated) and, once, the frame `paper/main.tex`. |
| `mh doctor` | What is installed (git, agent programs, Lean, TeX) and whether the project is in order. |
| `mh upgrade` | Refresh the agents' instructions in a project after updating mathharness. |

## What agents use (and you may)

| Command | What it does |
|---|---|
| `mh brief` | What an agent reads first: the status, the dead ends, your decisions, the rules in short. Injected at the start of every Claude Code session. |
| `mh next [--json]` | What is worth doing on the route, in order: fix, verify, review, prove, plan. |
| `mh new <kind> <id> [--title "..."]` | A statement file from a template. Writing the file by hand is as good. |
| `mh check [--strict]` | Is the record well-formed? Runs before every commit. |
| `mh packet <id>` | What a referee of this statement reads, and how to report. |
| `mh review <id> --verdict pass\|gap\|false --by <who> --report <file>` | Record a referee's report. Refused if the report does not show its work. |
| `mh review <id> --via claude\|codex [--model M]` | Start another agent program headless as a blind referee; the harness records what it finds. |
| `mh verify [<id>…] [--everything] [--all]` | Run the machine checks - Lean builds and computations - that the goal rests on and that have no passing record for the present text. `--everything` includes what is off the route; `--all` re-runs every one from scratch. A check that cannot be run here (a missing script, no `lake`) is reported and not recorded. |
| `mh log "..."` | A note in the journal. `--dead-end --why "..." [--reopen-if "..."]` records a failed approach; `--decision` something you decided. Without text: list the journal. |
| `mh ask "..." [--context "..."] [--blocking]` | Ask you something only you can settle. `--blocking` stops an unattended run until you answer. |
| `mh search <words>` | Search the blueprint, the journal, `refs/` and `notes/`. |

## Configuration: `mh.toml`

```toml
name = "my-problem"
goal = ["main"]            # the statement(s) that answer the problem

[problem]
sha256 = "…"               # written by `mh problem accept`

[run]
host = "claude"            # claude | codex | a host defined below
hours = 2
usd = 10
cycle_minutes = 45
model = ""

[lean]
dir = "lean"
allowed_axioms = ["propext", "Classical.choice", "Quot.sound"]

[review]
min_attempts = 2           # attempts to break a statement that a report must list

# Another agent program, or other flags for a built-in one. {prompt}, {model}, {usd} are filled in.
[hosts.myagent]
cmd = ["myagent", "--prompt", "{prompt}"]
```

## Exit codes

`0` done · `1` a check found errors, or a machine check failed · `2` the command could not be carried out, with
a message that says what to do.
