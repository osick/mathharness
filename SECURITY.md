# Security

mathharness is a command-line tool that keeps a research record in plain files and starts agent programs
(Claude Code, Codex, or one you configure). It has no server, stores no keys and never calls a model itself.
What can go wrong comes from what those programs, and the code in a project, are allowed to do on your machine.

## What runs, and with which rights

| When | What runs | Limits |
|---|---|---|
| You talk to an agent in a project | Your agent program, with its own permission rules. | `mh init` adds four allowances to `.claude/settings.json`: `mh`, and `git status`, `git diff`, `git log`. Everything else asks you, as your program is set up to. |
| A session starts (Claude Code) | `.claude/mh-hook.sh`, which calls `mh hook`. | It prints the brief. If `mh` is missing it installs nothing, unless the session is a cloud session or you set `MH_AUTO_INSTALL=1`; then it installs the release the project was set up with. |
| `mh run` | The agent program, headless, once per cycle. | It may edit files in the project, run `mh`, `python3`, `lake`, local git commands, `ls`, `cat`, `mkdir`, and search and fetch from the web. |
| `mh run --unattended` | The same, with every limit of the agent program lifted. | None. Use it only inside a container or a virtual machine that holds nothing else. |
| `mh review --via <program>` | The agent program, headless, as a referee. | Read-only tools, `python3`, `mh packet` and `mh show`. |
| `mh verify` | The `check:` command of each computation, and `lake build` in the Lean folder. | None: these are the project's own commands. |

Three things follow, and they are worth saying plainly:

- **The list for `mh run` is not a sandbox.** `python3` and `lake` run any code the agent writes, with your
  rights. The list keeps an honest agent in order; it does not hold a misled one.
- **An agent that reads the web can be misled by what it reads.** A page can contain text written to look like
  instructions. During `mh run` nobody is watching. Keep keys, tokens and private files out of reach of an
  unattended run: a separate user, a container, or a machine that holds only the project.
- **A project is code.** `mh verify` runs commands named in `blueprint/*.md` and builds the Lean sources;
  `.claude/settings.json` names a hook that runs when a session starts. Before you run `mh verify` or open an
  agent session in a project someone else wrote, read `blueprint/`, `code/`, `lean/` and `.claude/`.

## What the harness guards, and what it does not

Two hooks keep an agent from editing `PROBLEM.md`, anything under `checks/` and the question's fingerprint in
`mh.toml`, and ask you before an agent records your signature or your answer. Every check is bound to the text
it read, and the record is in git.

That is a guard against sloppiness, not against forgery. An agent that set out to write a false check record
could, because the agents are not sandboxed by the harness. [The design page](docs/design.md) says what stands
against it: git history, a referee in a different context, another model family, Lean, and your own reading.

## Money and keys

- The budget of `mh run` counts what the agent program reports as its cost. A program that reports nothing is
  limited only by the hours and the number of cycles.
- mathharness stores no keys. The agent programs use their own sign-in. The Open Math OS referee reads its key
  from the environment variable `OPENMATHMODEL_PLATFORM_TOKEN`, writes it nowhere, and sends it only to the
  platform's address: a project's `mh.toml` cannot name another server for it.

## Reporting a problem

Please report a security problem privately: on the repository's page, "Security" → "Report a vulnerability".
If that is not available, open an issue that says only that you have something to report, without details,
and you will be contacted. Problems in the latest release are fixed; older alphas are not.
