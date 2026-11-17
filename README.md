<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/logo/mark-on-dark.svg">
  <img src="docs/img/logo/mark.svg" alt="" width="72">
</picture>

# mathharness

**Work on an open problem with AI agents, and know at every moment what is actually proved.**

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
route  8 of 11 statements solid  █████████████████░░░░░░░   unattended runs: 3, $1.67, 0.1 h

needs you (1)
  1. The route is complete except primes 1 mod 24, i.e. the full open conjecture. Should unattended runs keep attacking it, or switch to extending the verified computational range / writing up the reducti…
     answer with: mh answer <number> "..."

next
  prove   mordell-classes          Primes in Mordell's six classes m… a conjecture the goal rests on: prove it, refute it, or route around…
  prove   main                     The Erdős–Straus conjecture        open; its plan rests on 2 statement(s) that are not solid yet

the route to the goal
  ≝ solvable                 Solvable integers                              definition
  ● even                     Every even integer is solvable                 reviewed
  ● three-mod-four           Integers congruent to 3 modulo 4 are solvable  reviewed
  ● multiples                A multiple of a solvable integer is solvable   reviewed
  ● two-mod-three            Integers congruent to 2 modulo 3 are solvable  reviewed
  ● five-mod-eight           Integers congruent to 5 modulo 8 are solvable  reviewed
  ● reduction                Only the residue class 1 modulo 24 is left     reviewed
  ● mod-five-seven           The classes 2, 3 modulo 5 and 3, 5, 6 modulo…  reviewed
  ○ mordell-classes          Primes in Mordell's six classes modulo 840 ar… open
  ● one-mod-24               Primes congruent to 1 modulo 24 are solvable   reviewed, rests on unchecked
  ○ main                     The Erdős–Straus conjecture                    open

2 statement(s) are not on the route to the goal (mh status --all)
```

That is `mh status` for the [example in this repository](examples/erdos-straus), after three unattended cycles
of a real agent.

## Start

```bash
uv tool install git+https://github.com/osick/mathharness     # or: pipx install git+https://…
mh init ~/math/my-problem
cd ~/math/my-problem && claude                               # or codex
```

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

<p align="center"><img src="docs/img/view.png" alt="The page mh view writes for the Erdős–Straus example: the goal, 8 of 11 statements on the route solid, an open question for the mathematician, and the dependency graph of the route with each statement's status" width="720"></p>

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

Four things hold whatever an agent says, because code enforces them:

- **The question is yours.** `PROBLEM.md` is frozen by its fingerprint; an agent cannot edit it.
- **A check covers exactly the text it read.** Change a proof - or the *statement* of anything it uses - and
  its review is void. No stale approvals.
- **A statement is solid only if everything beneath it is.** A beautiful theorem on an unchecked lemma is
  shown as resting on it.
- **A computation proves its bounds, nothing more,** and every machine check can be re-run from a clean clone
  with `mh verify --all`.

The referee works blind: it is handed a packet - the problem, the statement, the proof, the *statements* of
what it uses - and nothing of how the author got there. Its report must show the work or it is not taken.
`mh review <id> --via codex` asks another model family.

## What it is not

- It does not do the mathematics and never calls a model: agents do the work in their own program, the harness
  keeps the record and the order.
- It is not a proof engine. It is the layer that says what counts - and it stays out of the way otherwise.
- It does not hide failures. Dead ends are first-class: every fresh agent reads them before it starts.

## Status

1.0.0 alpha. What is tested and what is not:

- The core - statements, seals, status, checks, the run loop, hooks, the page - has 873 tests.
- Claude Code, headless, worked the [example](examples/erdos-straus) for real: three cycles, $1.67 booked.
- The Lean check is tested against a simulated `lake` only; it has not yet run against a real toolchain.
- Codex goes through `AGENTS.md` and a configurable command line (`[hosts.codex]` in `mh.toml`); its flags are
  untested here.

Expect the file format to stay and details to move.

**Read on:** [concepts in one page](docs/concepts.md) · [commands](docs/commands.md) ·
[a worked example](examples/erdos-straus) · [why it is built this way](docs/design.md)

MIT licence, copyright 2026 Oliver Sick. Questions and bugs:
[the issue tracker](https://github.com/osick/mathharness/issues).
