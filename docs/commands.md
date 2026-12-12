# Commands

`mh` (also installed as `mathharness`). Every command works from anywhere inside a project; `-C <dir>` names
another one. `mh <command> --help` lists the options. With no command, `mh` prints the status.

This is the short table. [The reference on the project page](https://osick.github.io/mathharness/commands.html)
explains each command, says who runs it and when, and shows what it prints.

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
| `mh paper [--solid-only] [--leanblueprint]` | Write `paper/statements.tex` (regenerated) and, once, the frame `paper/main.tex`. `--leanblueprint` writes `paper/blueprint/content.tex` instead: the blueprint as the content file of a Lean blueprint (`leanblueprint`), with `\leanok` exactly where `mh verify` passed in Lean for the present text. |
| `mh import-blueprint <content.tex> [--dry-run]` | Read a Lean blueprint - the `content.tex` of a `leanblueprint` project and the files it `\input`s - into statement files: one per labelled definition, lemma, proposition, theorem or corollary, with its Lean names, its proof and what it uses. An existing statement is never overwritten; `--dry-run` writes nothing and says what would be written. No status comes along: run `mh verify`. |
| `mh doctor` | What is installed (git, agent programs, Lean, TeX) and whether the project is in order. |
| `mh upgrade [--lean-tools]` | Refresh the agents' instructions in a project after updating mathharness. `--lean-tools` also registers the Lean language-server tools for agents (`lean-lsp-mcp`) for Claude Code, in `.mcp.json`. |

## What agents use (and you may)

| Command | What it does |
|---|---|
| `mh brief` | What an agent reads first: the status, the dead ends, your decisions, the rules in short. Injected at the start of every Claude Code session. |
| `mh next [--json]` | What is worth doing on the route, in order: fix, verify, review, prove, plan. In a cycle of `mh run` it also says how long the cycle still has. |
| `mh new <kind> <id> [--title "..."]` | A statement file from a template. Writing the file by hand is as good. |
| `mh check [--strict]` | Is the record well-formed? Runs before every commit. |
| `mh packet <id>` | What a referee of this statement reads, and how to report. |
| `mh review <id> --verdict pass\|gap\|false --by <who> --report <file> [--read <code>]` | Record a referee's report. Refused if the report does not show its work, or if it passes a cited statement and none of the passages it quotes is in the copy of the source. `--read` is the code the packet names for its text: with it the report is refused when the statement, its proof or what it uses has changed since the packet was read; without it the record says that it does not name its packet. |
| `mh review <id> --via claude\|codex\|openmath [--model M]` | Start another agent program headless as a blind referee; the harness records what it finds. |
| `mh verify [<id>…] [--everything] [--all]` | Run the machine checks - Lean builds and computations - that the goal rests on and that have no passing record for the present text. `--everything` includes what is off the route; `--all` re-runs every one from scratch. A check that cannot be run here (a missing script, no `lake`) is reported and not recorded. The command succeeds (exit code 0) only when every check it set out to run has run and passed: a failed check, one that could not be run, or a stop by Ctrl-C all end it with exit code 1. |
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
cycle_minutes = 45         # one start of the agent program is stopped after this long
model = ""

[lean]
dir = "lean"
allowed_axioms = ["propext", "Classical.choice", "Quot.sound"]   # another list is named in each Lean record, and a check counts only for the list it ran under

[review]
min_attempts = 2           # attempts to break a statement that a report must list

# Another agent program, or other flags for a built-in one. {prompt}, {model}, {usd} are filled in.
[hosts.myagent]
cmd = ["myagent", "--prompt", "{prompt}"]
```

### A referee on Open Math OS

`mh review <id> --via openmath` asks the agent of one of your projects on the Open Math OS platform
(<https://os.openmathmodel.org>) for the blind review: a third model family beside Claude Code and Codex. The
agent is sent the review packet as text and nothing else - it sees no file of your project - and `mh` records
its verdict. Each review is a new chat in that project and counts in the team's model quota there; the platform
reports no cost in dollars, so none is booked.

```toml
[hosts.openmath]
team = "…"                 # your team there, by its name
project = "…"              # the project whose agent is asked, as the app shows it
default_model = "…"        # optional: a model the platform offers; `--model` on the command line wins
```

Write both as the app shows them; the platform's own ids are taken as well. If a name is not found, the message
lists the teams or projects there are. The platform key is read from the environment variable
`OPENMATHMODEL_PLATFORM_TOKEN` and from nowhere else: make one in the app under Settings › API keys › Platform
API, and set the variable in the shell where you run `mh`. The key never belongs in `mh.toml`. It is sent to
the platform's address and to no other: a project's file cannot name another server for it (if you run your
own, set `OPENMATHMODEL_URL` in your environment).

## Exit codes

`0` done · `1` a check found errors, or a machine check failed · `2` the command could not be carried out, with
a message that says what to do.
