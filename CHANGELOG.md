# Changelog

## Unreleased

- **Fixed:** a page written by `mh view` and put on a web server (as on the project page) asked the server
  every 2.5 seconds for a file `version` that is not there. Only the page of `mh view --serve` asks now.

## 1.0.0a4

The first release on PyPI: `uv tool install mathharness` or `pipx install mathharness`. What counts as checked
says less than before, after an outside review of the record.

### Installing

- **From PyPI.** The README, `docs/sharing.md` and the session hook of a new project install `mathharness` from
  PyPI, pinned to the release that made the project (`mathharness==1.0.0a4`), instead of from GitHub.
- **A project page** at <https://osick.github.io/mathharness/>, with the page `mh view` writes for the example.

### What counts as checked

Four changes after an outside review of the record. Each makes the harness say less than it did before.

- **Changed: a statement that names a Lean proof or a computation is solid only when that check has passed** for
  the present text and the present sources. Until now a review alone made it solid, with a note that the check
  was missing or out of date; a goal could count as reached on it. `mh run` now names the goal statement it
  stopped at and says that whether it answers the question is the mathematician's to judge.
- **Changed: `mh verify` succeeds only when every check has run and passed.** Until now it ended with exit
  code 0 when checks could not be run (no `lake`, a missing script) or when it was stopped half-way, so a
  replay in CI could be green without having checked everything. Both now end it with exit code 1 and the line
  "Not complete". What was checked is recorded as before.
- **Changed: a Lean check is tied to the list of axioms it was run under.** `allowed_axioms` in `mh.toml` can
  be widened; a check passed under a wider list was still recorded as "only the standard axioms" and kept
  counting after the list was changed. Now a list other than the standard one is named in the record, and a
  check counts only for the list it ran under. Projects with the standard list keep every check.
- **Changed: a review is of the text the referee read.** The packet now names its text by a code, and the
  command it gives ends with `--read <code>`. If the statement, its proof or what it uses has changed when the
  report is filed, the review is not taken; until now it was recorded for the text as it stood at filing, so an
  edit between reading and filing got a review nobody had made. A report filed without `--read` is taken and
  says so in the record. (`mh review --via` always recorded for the text it had handed out.)

### Unattended runs

- **Changed in `mh run`,** after three full runs of the comparison on `open/five-over-n`:
  - *The agent decides where nobody answers.* Where the work can go on either way, it assumes the answer it
    thinks most likely, acts on it, and says in the question what it assumed. (One run held four cycles of
    proved results back because it had asked how large a modulus may get.)
  - *A cycle goes on while time is left.* The agent is told when its cycle is stopped, and `mh next` says how
    long it still has; after a piece of work it takes the next if it expects to finish it. (One run used a
    third of its time: six of eight cycles ended after ten minutes.)
  - *A cycle that is cut off leaves a record.* The program is interrupted as Ctrl-C would before it is killed,
    so Claude Code still reports the cost; and the cycle is booked with the work committed in it. (Two cycles
    of 45 minutes were booked with no cost and no word.)

### The comparison with a plain prompt

- **A problem that takes more than one sitting:** `open/five-over-n`. `run.py --sessions N` works both sides in
  N sessions, a problem can come with files, and `score.py` scores Lean theorems over residue classes by what
  Lean accepts; it counts the classes exactly, prime by prime where the modulus is large. The problem text now
  says that there is no bound on the moduli: in one run both sides held proved results back because they did
  not know.
- **Three full runs** on it, eight sessions per side. The runs differ more than the sides do.
- **A first reading by a referee:** `benchmark/referee.py` gives every statement a side presents as proved to a
  fresh, read-only referee, with one prompt for both sides. It found seven of seven errors put in by hand. In
  the three full runs it found one false statement presented as proved (plain side, second run) and none on the
  harness side.
- **The four small problems again, worked by Haiku 5.5.** Both sides reached the known answers.
- **The benchmark's README says first what came out,** then how the comparison is made. By the numbers the
  harness has not won it; the front page of the repository now says so as well.

### The repository

- **Moved out:** the results of the benchmark runs (1600 files) and the second worked example, `five-over-n`
  (eight unattended cycles on Sierpiński's conjecture on $5/n$), are in the repository `mathharness-examples`,
  with a log of the runs one by one. `examples/erdos-straus` stays, and CI still replays it.
- **Documents:** the README's section on what is tested is shorter, with one line per agent program.
- **The README claims what is shown.** Its first line names what stands behind a statement instead of promising
  that you know what is proved; it says that the four rules are computed by `mh`, and that the hook in Claude
  Code stops carelessness, not intent. "Next to other tools" goes by kind and names Stemma.

## 1.0.0a3

The first runs of the other programs: Codex and the Open Math OS referee.

- **Tried:** Codex (0.163) as a blind referee and for one unattended cycle, on a copy of the example. Nothing
  had to be changed for it.
- **Fixed:** `[hosts.openmath]` takes the team and the project as the Open Math OS app shows them. The platform
  knows a project under a name of its own (the first project of a team is `default`, shown as "Sample"), so a
  review with the visible name was refused with "no such team or project". If a name is not found, the message
  now lists the teams or projects there are.
- **Fixed:** `mh run --host openmath` is refused with a message. The platform's agent sees no file of the
  project, so a run on it changed nothing and only used the team's quota.

## 1.0.0a2

Checked against the real programs for the first time: Lean (4.12, 4.33 and 4.35, with and without Mathlib), and
Claude Code in a session and in unattended runs that put the example's elementary statements into Lean. What
that showed is fixed here.

**Lean**

- **Fixed:** `mh verify` reads a declaration whose name ends in a prime (`thm'`), and one named through an
  alias. Both were recorded as failed with "Lean printed no axioms".
- **Fixed:** the first `mh verify` in a new Lean project leaves a record that counts. The first `lake build`
  writes `lake-manifest.json`, and the record was bound to the folder as it was before.
- **Fixed:** a Lean definition is recorded with what it says, not only with its type, and every statement that
  uses a definition shows it under "What Lean checked". A referee who compares a Lean statement with the words
  now sees what the names in it mean, and a changed definition voids the comparison of everything that uses it.
  After this update, `mh verify --all` records the definitions, and statements that use a Lean definition wait
  for a referee to compare them again.
- **New:** `mh upgrade --lean-tools` registers the Lean language-server tools for agents (`lean-lsp-mcp`) for
  Claude Code, on request only.

**Reviews**

- **New:** `mh review <id> --via openmath`: a blind referee on the Open Math OS platform, next to Claude Code
  and Codex. Tested against a simulated server only.
- **New:** a deterministic check of quotations. When a referee passes a cited statement whose source is in the
  project (`ref:`), the passages quoted in the report are looked up in the copy; a `pass` with no quoted
  passage found there is not taken.
- **Fixed:** the packet names a new file for every report and the one command that records it, and `mh review`
  refuses a report that is already on record for the statement. In a real run a referee could not write its
  report, and an older file of the same name was recorded in its place.
- **Fixed:** `mh run` does not start on a machine where git was never told a name, and says how to tell it.
  It started, could commit nothing, and took the uncommitted work of each cycle for progress. Found by the
  first CI run.
- **Changed:** an unattended run is told how to stay within the commands it may use. Compound commands and
  here-documents were refused, and the work in them was lost.

**Working with others**

- **New:** `mh import-blueprint` reads the content file of a Lean blueprint (`leanblueprint`) into statements,
  and `mh paper --leanblueprint` writes one. What the file calls formalised is not taken over as a status.
- **New:** `docs/sharing.md`: several people on one blueprint, and `mh check` on every pull request. A new
  project keeps both sides' lines when two branches booked runs (`.gitattributes`).
- **New:** `benchmark/`: the comparison with a plain four-line prompt, as four problems, a protocol and a
  script anybody can run, with the first results.

**The page**

- **Fixed:** the live page (`mh view --serve`) gives out the page and KaTeX only; its filter could be walked
  around with `..`. A port that does not exist gets a plain message. The runs table names a referee's run.
- **Fixed:** the live page starts without asking the network for the name of the machine, which on macOS could
  take longer than ten seconds. Found by CI.

**The project itself**

- **Changed:** a project's session hook installs the release the project was set up with, not whatever is
  newest. The source package holds only what is in the repository.
- **New:** `SECURITY.md` says what an agent may do on your machine in each way of running it; the README has
  the short form. `CONTRIBUTING.md`, `CITATION.cff`.
- **New:** the example has Lean proofs of its seven elementary statements (core Lean, no Mathlib), and CI
  re-runs them from a clean clone. CI also runs on macOS, type-checks and checks what the packages contain.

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
