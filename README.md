<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/logo/mark-on-dark.svg">
  <img src="docs/img/logo/mark.svg" alt="" width="72">
</picture>

# mathharness

**Work on an open problem with AI agents, and know for every statement what stands behind it: a referee's
reading, a Lean proof, a computation that re-runs, your signature - or nothing yet.**

mathharness turns a folder into a *research blueprint*: your question, and a graph of statements -
definitions, lemmas, computations, cited results - that ends in the goal. Agents in the program you already use
(Claude Code, Codex) plan the route, attack the hardest statement first, and write proofs. Nothing they write
counts until someone who did not write it has tried to break it, and the harness - not the agent - says how far
each statement is checked.

It is small on purpose: plain Markdown files in git, one command (`mh`), no server, no database, no
dependencies beyond Python.

```
Is 4/n always a sum of three unit fractions?
goal   The Erdős–Straus conjecture [main]  open
route  8 of 11 statements solid  █████████████████░░░░░░░   unattended runs: 12, $7.11, 0.2 h

needs you (1)
  1. The route is complete except primes 1 mod 24, i.e. the full open conjecture. Should unattended runs keep attacking it, or switch to extending the verified computational range / writing up the reducti…
     answer with: mh answer <number> "..."

next
  prove   mordell-classes          Primes in Mordell's six classes m… a conjecture the goal rests on: prove it, refute it, or route around…
  prove   main                     The Erdős–Straus conjecture        open; its plan rests on 2 statement(s) that are not solid yet

the route to the goal
  ≝ solvable                 Solvable integers                              definition
  ✔ even                     Every even integer is solvable                 verified (Lean)
  ✔ three-mod-four           Integers congruent to 3 modulo 4 are solvable  verified (Lean)
  ✔ multiples                A multiple of a solvable integer is solvable   verified (Lean)
  ✔ two-mod-three            Integers congruent to 2 modulo 3 are solvable  verified (Lean)
  ✔ five-mod-eight           Integers congruent to 5 modulo 8 are solvable  verified (Lean)
  ✔ reduction                Only the residue class 1 modulo 24 is left     verified (Lean)
  ✔ mod-five-seven           The classes 2, 3 modulo 5 and 3, 5, 6 modulo…  verified (Lean)
  ○ mordell-classes          Primes in Mordell's six classes modulo 840 ar… open
  ● one-mod-24               Primes congruent to 1 modulo 24 are solvable   reviewed, rests on unchecked
  ○ main                     The Erdős–Straus conjecture                    open

2 statement(s) are not on the route to the goal (mh status --all)
```

That is `mh status` for the [example in this repository](examples/erdos-straus), as real agents left it: four
unattended cycles and one session that put the elementary statements into Lean.

## Start

```bash
uv tool install mathharness                                  # or: pipx install mathharness
mh init ~/math/my-problem
cd ~/math/my-problem && claude                               # or codex
```

It runs on Linux and macOS (on Windows: inside WSL) and needs Python 3.11 or newer and git. When Claude Code
opens the folder for the first time it asks whether you trust it and lists four permissions `mh init` has set:
`mh` itself and three git commands that only read.

Then say: **"set up the problem with me."** The agent interviews you for ten minutes, writes `PROBLEM.md` in
your words, and sketches a first route to the goal. After that you talk to it as you would to a collaborator:

| You say | What happens |
|---|---|
| "where are we?" | The goal, how much of the route is solid, what needs you, what it would do next. |
| "go on" | It takes the most valuable open item, tries to refute it, proves it, has a fresh referee check it, repairs what the referee finds. |
| "work on it while I'm away, two hours, ten dollars" | `mh run`: the same, unattended, inside that budget. |
| "show me" | `mh view`: the whole research as one page - the dependency graph, every statement with its proof and its checks, the dead ends. |
| "I read the reduction lemma, it is right" | `mh sign`: your signature stands above any agent's review. |
| "write it up" | `mh paper`: LaTeX, every statement with a line saying how far it is checked. |

You never have to run a command yourself; every one of them also works from the shell
([commands](docs/commands.md)).

<p align="center"><img src="docs/img/view.png" alt="The page mh view writes for the Erdős–Straus example: the goal, 8 of 11 statements on the route solid, an open question for the mathematician, what is worth doing next, and the dependency graph of the route with each statement's status, seven of them verified in Lean" width="720"></p>

## How a statement earns its status

A statement is a Markdown file. You or an agent write the statement and its proof; **nobody writes its
status**. The harness computes it from the checks on record:

| | Status | What it took |
|---|---|---|
| ○ | **open** | Stated. No proof. |
| ◐ | **claimed** | A proof is written. Nobody else has checked it. |
| ✗ | **gap** | A referee found a hole in the present text, or its Lean build or computation fails. |
| ● | **reviewed** | A referee who did not write it tried to break it - small cases, every step - and could not. |
| ✔ | **verified** | Reviewed, and machine-checked: a Lean proof whose statement the referee compared with the words, or a computation that re-runs. |
| ✗ | **refuted** | Shown false. Kept, so nobody tries it again. |
| ❝ | **cited** | From the literature. Counts once a referee has compared it with the source, or you signed it. |

Four things hold whatever an agent says about its work, because `mh` computes them from the files, in every
agent program:

- **The question is yours.** `PROBLEM.md` is frozen by its fingerprint; a change to it is seen, and nothing
  counts until you have accepted it.
- **A check covers exactly the text it read.** Change a proof - or the *statement* of anything it uses - and
  its review is void. No stale approvals.
- **A statement is solid only if everything beneath it is.** A beautiful theorem on an unchecked lemma is
  shown as resting on it.
- **A computation proves its bounds, nothing more,** and every machine check can be re-run from a clean clone
  with `mh verify --all`.

In Claude Code a hook also keeps agents from editing the question and the check records. It stops carelessness,
not intent: an agent that set out to forge a record could, and [the design page](docs/design.md) says what
stands against that.

The referee works blind: it is handed a packet - the problem, the statement, the proof, the *statements* of
what it uses - and nothing of how the author got there. Its report must show the work or it is not taken.
`mh review <id> --via codex` asks another model family.

## What it is not

- It does not do the mathematics and never calls a model: agents do the work in their own program, the harness
  keeps the record and the order.
- It is not a proof engine. It is the layer that says what counts - and it stays out of the way otherwise.
- It does not hide failures. Dead ends are first-class: every fresh agent reads them before it starts.

## Next to other tools

Most tools in this field produce proofs or run the agents. mathharness does neither: it keeps the record of
what is checked, for statements that are not in Lean as well as for those that are.

- **Provers and Lean agents** (AlphaProof, Aristotle, [Numina-Lean-Agent](https://arxiv.org/abs/2601.14027)) do the mathematics.
  The agent program you work in does it here, and may call any of them. What they prove in Lean enters the
  blueprint through `mh verify`, and counts once a referee has compared the Lean statement with the words.
- **Harnesses for many agents** ([LeanMarathon](https://arxiv.org/abs/2606.05400),
  [Choir](https://arxiv.org/abs/2609.31903)) spread a large formalisation over many agents. LeanMarathon
  names what goes wrong in long runs: statements that drift, context that goes stale, repairs that are hard to
  place. The seal is this harness's answer to the first, at the scale of one person or a small group.
- **Platforms that host the work** ([Open Math OS](https://os.openmathmodel.org) with its Open Math Harness)
  run agents, swarms and Lean search on their own machines. mathharness runs on yours, with the agent program
  you already use - and an agent on such a platform can be asked as a referee
  (`mh review <id> --via openmath`).
- **Records and blueprints.** [leanblueprint](https://github.com/PatrickMassot/leanblueprint) gave large
  formalisation projects their form: a graph of statements, each tied to its Lean declaration. mathharness uses
  that form for research that is still open, where most statements have no Lean proof yet and a referee's
  reading has to stand in; `mh import-blueprint` reads a Lean blueprint and `mh paper --leanblueprint` writes
  one. [Stemma](https://github.com/stemma-math/stemma-exedra) is a shared environment for a group and its
  agents, with a Lean library in which a declaration counts as proved when it does not depend on `sorry`. Its
  authors [name as open](https://arxiv.org/abs/2611.11645) who checks that a formal statement says what was
  intended; that comparison, and a status for what is proved only on paper, is what mathharness records.
- **A plain prompt in the same agent program** is the comparison that matters. The next section says what came
  out of it.

## Does it help? What was measured

The same problems were worked with the harness and with a plain four-line prompt, in the same agent program
with the same model and budget ([benchmark/](benchmark) has the problems, the scripts and every number).

- **By the score, no.** On four small problems both sides reached the known answer, and the harness cost one
  and a half to nine times as much. On one open problem, run three times for six hours a side and scored by
  what Lean accepts, the harness was ahead once and behind twice; the runs differed more than the sides.
- **By errors, hardly.** A fresh referee read all 116 statements the two sides presented as proved in those
  three runs. It found one false statement among the plain side's 71 and none among the harness side's 45.
  Today's strongest models make few errors on problems of this size, so there was little to stop.
- **What you get for the price is the record.** After every harness run the same things were there to read:
  each statement with its status, a Lean check or a review behind every one shown as proved, the open
  statement the goal rests on, the dead ends, the questions for you. The plain side left one long file, in a
  different form each time.

So mathharness is for work where that record matters: research over weeks, by several people or many
sessions, on mathematics hard enough that errors are made. The comparison has not reached that kind of work
yet.

## What an agent may do on your machine

mathharness starts the agent program you chose and does not sandbox it.

- In a session you talk to, the program's own permission rules apply; `mh init` allows it `mh` and three git
  commands that only read.
- `mh run` lets the agent edit files in the project, run `mh`, Python, `lake` and local git commands, and read
  the web. Python and `lake` run whatever code the agent writes, so this is a working order, not a wall.
  `mh run --unattended` lifts every limit and belongs in a container or a virtual machine.
- `mh verify` runs the commands a project's computations name and builds its Lean code. In a project you did
  not write, read `blueprint/` and `code/` before you run it.

[SECURITY.md](SECURITY.md) has the details and says how to report a problem.

## Status

1.0.0 alpha. Expect the file format to stay and details to move.

The core - statements, seals, status, checks, the run loop, hooks, the page - is covered by tests, with line
coverage above 90%; CI runs them on Linux and macOS, and re-runs the Lean proofs and the computation of the
[example](examples/erdos-straus) from a clean clone. The Lean check was run against Lean 4.12, 4.33 and 4.35,
with and without Mathlib.

How far each agent program has been tried:

| Program | Tried with the real program |
|---|---|
| Claude Code | In sessions and unattended: both examples, and every run of the comparison. |
| Codex | One review and one unattended cycle on a copy of the example. It reports no cost, so none is booked. |
| Open Math OS | One review on the real platform; the rest against a simulated server. |
| Gemini CLI | Not yet. It is started with the command line its documentation gives (`[hosts.gemini]` in `mh.toml` changes it). |

The [longer example](https://github.com/osick/mathharness-examples/tree/main/five-over-n) is what eight
unattended cycles left on an open problem, Sierpiński's conjecture on $5/n$: 100 theorems in Lean, two dead
ends and two questions on record, and a goal that is shown as open because it is.

**Read on:** [the project page](https://osick.github.io/mathharness/) · [concepts in one page](docs/concepts.md) · [commands](docs/commands.md) ·
[a worked example](examples/erdos-straus) · [a longer one](https://github.com/osick/mathharness-examples/tree/main/five-over-n) ·
[several people on one blueprint](docs/sharing.md) ·
[why it is built this way](docs/design.md)

MIT licence, copyright 2026 Oliver Sick. If you use it in work you publish, [CITATION.cff](CITATION.cff) says how
to cite it. Questions and bugs: [the issue tracker](https://github.com/osick/mathharness/issues); how to
contribute: [CONTRIBUTING.md](CONTRIBUTING.md).
