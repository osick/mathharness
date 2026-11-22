# Concepts, in one page

## A project is a folder

```
PROBLEM.md      the question, in your words - frozen once you accept it
mh.toml         the config: the goal, what a run may spend, the Lean folder
blueprint/      one Markdown file per statement - this is the research
checks/         the record of every review, Lean build, re-run and signature (written by `mh` only)
journal/        notes, dead ends, your decisions, questions for you, what runs cost
refs/  code/  lean/  notes/     papers · computations · Lean project · scratch
AGENTS.md  .claude/             what agents read: the rules, the skills, the hooks
```

Everything is text in git. There is no hidden state: delete `.mh/` (a cache) and nothing is lost.

## A statement is a file

`blueprint/path-eigenvalues.md`:

```markdown
---
kind: lemma
title: Eigenvalues of the path
---
The path $P_n$ has the eigenvalues $2\cos(\pi j/(n+1))$ for $j = 1, \dots, n$.

## Proof
By [[chebyshev-recurrence]], …

## Notes
Anything else. Not covered by a review.
```

- The file name is the id. The text before the first `## ` heading is the **statement**; `## Proof` is the
  **proof**; a statement without a proof may carry a `## Plan`.
- `[[other-id]]` links to another statement and means *this one uses that one*. The links are the graph.
- `kind` is one of `definition`, `lemma`, `proposition`, `theorem`, `corollary`, `conjecture`, `computation`,
  `cited`.
- A **computation** names the command that re-runs it and exactly what it covers:
  `check: python3 code/search.py 20000` and `bounds: "every n with 2 <= n <= 20000"`.
- A **cited** result names its `source` in full, and the copy of it in the project if there is one
  (`ref: refs/mordell-1969-ch30.pdf`). See "Sources" below.
- A statement proved in Lean names its declaration: `lean: Lattice.Path.eigenvalues`.

## The goal and the route

`mh.toml` names the goal: the statement that answers the problem (several may be listed; any one, solid, is an
answer). The **route** is everything the goal rests on. The harness looks only at the route when it says what
is next - work that the goal does not rest on is shown as off the route. That is deliberate: agents left alone
collect easy lemmas, and a pile of lemmas is not progress.

An open statement on the route with nothing proved beneath it is a **plan**; the hardest of them is the
**crux**. The method agents follow says: crux first.

## Status is computed

Nobody writes a status. `mh` derives it from the checks on record
(`open → claimed → reviewed → verified`, or `gap`, or `refuted`; the table is in the [README](../README.md)).

Every check carries the **seal** of what it covered: a fingerprint of the statement, its proof, what it points
at (Lean, a computation), and the *statements* of what it uses. So:

- edit a proof, and its review no longer counts;
- change the statement of a lemma, and every review of something that uses it no longer counts;
- change only a lemma's *proof*, and what uses it is untouched - it relied on the statement.

A statement is **solid** when it is reviewed, verified, cited or a definition, *and everything it uses is
solid*. A statement that names a Lean proof or a computation is solid only when that check has passed for the
present text and the present sources; a review alone does not carry it. The goal is reached when a goal
statement is solid. Whether the goal statement answers the question in `PROBLEM.md` no program can say: an
agent may have set a narrower goal, and `mh run` names the statement it stopped at so that you can look.

## Sources

There is no separate knowledge base. What the research takes from the literature is in the blueprint like
everything else, as `cited` statements, and is checked like everything else:

| | A cited statement is … | because |
|---|---|---|
| ❝ | **cited, source not compared** - on record, carries nothing | an agent wrote it down, perhaps from memory |
| ❝ | **cited** - solid | a referee opened the source and found it says this, where cited; the report quotes the passage |
| ❝ | **cited, signed** - solid | you signed it: what you know from your field stands above any agent's reading |
| ✗ | **gap** | the source says something else or less, or nobody could read it - then it is a question for you |

The papers themselves, or exact excerpts, live in `refs/`. When a cited statement names its copy (`ref:`), the
comparison is bound to that file: replace the file and the comparison is void. Anything that uses an
uncompared citation is shown as resting on it, exactly as with an unchecked lemma. Dead ends are in the
journal, and every session starts by reading them.

`mh review` also looks the referee's quotes up in that file. A quoted passage is found when eight consecutive
words of it stand in the copy, whatever the line breaks, the punctuation and the markup; a `pass` is not taken
when none of the quoted passages is found, and the record says how many were. For this the copy must be
readable as text: a text file, or a PDF on a machine that has the program `pdftotext`. Otherwise the review is
recorded with the remark that the quotes were not looked up.

## Lean

`mh verify` is the judge: it builds the module, refuses `sorry` and any axiom beyond the standard three, and
records the statement Lean elaborated so that a referee can compare it with the words. A Lean statement says no
more than the definitions in it, so the record also holds what each definition it uses says in Lean (for a
blueprint definition that names its `lean:` declaration), and changing such a definition voids the comparison
of everything that uses it. How the proof gets
written is the agent's business, and tools help a great deal there. Two are worth installing for a project
with much Lean, both optional and both outside mathharness:

- the Lean language-server tools for agents (`lean-lsp-mcp`): goals, diagnostics and Mathlib search without
  a full build (`mh upgrade --lean-tools` registers them for Claude Code);
- a Lean skill pack for your agent program (for example `lean4-skills`): workflows for repairing proofs.

The `mh-lean` skill tells the agents to use them when they are there. Nothing they produce counts until
`mh verify` has passed and a referee has compared the Lean statement with the words.

## Checks

| Check | Written by | What it is |
|---|---|---|
| review | `mh review` | A referee's report with a verdict: `pass`, `gap` (not proved as written), `false` (counterexample). It must contain the attempts to break the statement. |
| lean | `mh verify` | `lake build`, then the axioms of the declaration: no `sorry`, nothing beyond the standard three. Records the statement Lean elaborated, so the referee can compare it with the words. |
| run | `mh verify` | The computation's command, re-run; passes on exit code 0 (and the `expect`ed output, if given). Bound to the scripts it ran. |
| sign | `mh sign` | You read it. Your signature (or your rejection) stands above any agent's review. |

A Lean proof makes a statement *verified* only once a referee has compared the Lean statement with the words:
Lean certifies the Lean statement, not the sentence beside it.

## Who does what

- **You** own the question, the goal, the budget, and the last word (`mh sign`, `mh answer`,
  `mh problem accept`). In Claude Code these three ask for your permission even when an agent runs them.
- **The lead agent** - whatever session you talk to - plans the route and proves.
- **Referees** are fresh agents that get a statement's id and nothing else (`mh packet <id>` is all they
  read). **Provers** are parallel attempts at one statement with different strategies. **Scouts** read the
  literature. **Formalizers** write Lean. In Claude Code these are subagents (`.claude/agents/`); elsewhere
  `mh review --via <program>` starts a fresh referee.
- **`mh`** keeps the record. It never calls a model.

The two hooks `mh init` adds to `.claude/settings.json` (Claude Code) are all the wiring there is:

```json
{"hooks": {
  "SessionStart": [{"matcher": "startup|clear|compact",
    "hooks": [{"type": "command", "command": "sh \"$CLAUDE_PROJECT_DIR/.claude/mh-hook.sh\" session-start"}]}],
  "PreToolUse": [{"matcher": "Edit|Write|NotebookEdit|Bash",
    "hooks": [{"type": "command", "command": "sh \"$CLAUDE_PROJECT_DIR/.claude/mh-hook.sh\" pre-tool"}]}]}}
```

The first puts `mh brief` in front of every new session. The second refuses an agent's edit of `PROBLEM.md`,
of anything under `checks/`, and of the question's fingerprint in `mh.toml`, and asks you before an agent
records your signature or your answer.

## Unattended runs

`mh run --hours 2 --usd 10` starts your agent program headless on the next piece of work, waits, books what
the program says it cost, checks the record, and repeats. It stops when the goal is solid, the budget is
spent, a question marked blocking waits for you, two cycles in a row changed nothing, or you stop it (Ctrl-C,
or `mh run --stop`). By default the agent may edit files in the project and run `mh`, Python, `lake` and local
git commands; `--unattended` lifts all limits and belongs in a container.

One start of the program is a cycle; it gets at most `cycle_minutes` (45 by default). The agent is told when
its cycle is stopped. When a piece of work is committed it takes the next one if it expects to finish that in
the time left, and `mh next` tells it how long that is. A cycle that is cut off all the same is interrupted as
Ctrl-C would, so that the program can still report what it spent, and it is booked with the work that was
committed in it.

Nobody answers a question during a run. Where the work can go on either way, the agent is told to assume the
answer it thinks most likely, to act on it, and to say in the question what it assumed, so that you can
overturn it. What only you may decide stays a question, and the agent works on something else meanwhile.

## The journal and dead ends

`mh log --dead-end "what was tried" --why "what killed it" --reopen-if "what would change that"`. Every agent
session starts with `mh brief`, which lists them. A failed idea costs its tokens once.

## Coming from a Lean blueprint

The Lean community's `leanblueprint` keeps the same kind of graph in LaTeX: theorem environments with `\label`,
`\lean{...}` and `\uses{...}`. `mh import-blueprint blueprint/src/content.tex` reads one into statement files:
one per labelled definition, lemma, proposition, theorem or corollary, the id from the label (`thm:main` becomes
`main`), the Lean names as `lean:`, the proof as `## Proof`, every `\uses` as a `[[link]]`. Formulas stay exactly
as they are; the commonest text markup becomes Markdown and the rest stays LaTeX. A statement marked `\mathlibok`
becomes a cited statement with the source Mathlib.

Not carried over: `\notready`, `\discussion`, the text between the environments, and whether a `\uses` stood in
the statement or in its proof. A `\ref` to a statement is a link here, so it counts as using that statement even
where `\uses` did not list it. And `\leanok` is not carried over, because nobody writes a status here: `\leanok`
is a claim made elsewhere about the text as it then was, and a status is computed from checks made in this
project on the text as it is now. `mh verify` builds the named declarations here; then it is a check.

`mh paper --leanblueprint` goes the other way and writes `paper/blueprint/content.tex`, with `\leanok` exactly
where that computed status says Lean passed. A computation is written there as a lemma and a cited statement as
a theorem (`\mathlibok` when its source is Mathlib): a Lean blueprint has no other word for them.
