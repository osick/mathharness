# Changelog

## 1.0.0a2

Prepared for going public.

- **Changed:** a project's session hook installs the release the project was set up with, not whatever is
  newest. The source package holds only what is in the repository.
- **New:** `SECURITY.md` says what an agent may do on your machine in each way of running it; the README has
  the short form. `CONTRIBUTING.md`, `CITATION.cff`.
- **New:** `docs/sharing.md`: several people on one blueprint, and `mh check` on every pull request. A new
  project keeps both sides' lines when two branches booked runs (`.gitattributes`).
- **Changed:** CI also runs on macOS and checks what the packages contain.

## 1.0.0a1

The first public version.

- **The blueprint.** One Markdown file per statement in `blueprint/`, linked with `[[id]]` into a graph that
  ends in the goal.
- **Status, computed.** open, claimed, gap, reviewed, verified, refuted, cited - derived from checks that are
  bound to the exact text they read. A statement is solid only when everything it uses is.
- **The route.** `mh next` proposes work only on what the goal rests on, most valuable first.
- **Blind review as a loop.** A fresh referee reads a packet (`mh packet`); its report must show the attempts
  to break the statement; the author repairs and a new referee reads the new text. `mh review --via` asks
  another agent program.
- **Machine checks that re-run.** Lean (build, no `sorry`, standard axioms, the elaborated statement recorded
  for comparison with the words) and computations (the command, bound to its scripts and its bounds).
- **Sources.** A cited result counts once a referee has compared it with the source, or you signed it.
- **Unattended runs.** `mh run` works inside a budget of hours and dollars and books what every run cost.
- **The page.** `mh view` writes the whole research as one offline page, with the graph of the route.
- **For agents.** Six skills and four subagents for Claude Code, `AGENTS.md` for every other program, and two
  hooks: every session starts with the brief, and the question and the check records cannot be edited by an
  agent.
