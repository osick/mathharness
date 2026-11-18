# A worked example: the Erdős–Straus conjecture

A complete small project, as `mh` and real agents left it. Nothing here was written for show: the statements
after the first commit, every review and Lean check under `checks/`, the Lean proofs, the journal and the cost
ledger come from four unattended cycles (`mh run --cycles 1`) and one session with a single instruction, all
with Claude Code headless on 2026-11-17.

```bash
cd examples/erdos-straus
mh status --all        # where it stands
mh show reduction      # one statement, its status and its checks
mh view --open         # the whole thing as a page
mh verify --all        # re-run the computation and the Lean proofs (needs Lean; no Mathlib, about a minute)
```

## What happened

| | Who | What |
|---|---|---|
| start | a person | `PROBLEM.md`, and a first blueprint: the definition, five identities for residue classes, the reduction to $n \equiv 1 \pmod{24}$, Mordell's theorem as a cited result, a search up to 20000, and the goal with a plan. Everything *claimed*, nothing checked. |
| cycle 1 | Sonnet, 2.5 min, $0.58 | Had six statements refereed blind (`mh review --via claude`); all passed. The route went from 1 of 9 solid to 7 of 9. |
| cycle 2 | Sonnet, 16 s, $0.09 | Met the crux - primes $\equiv 1 \pmod{24}$, which is the conjecture itself - and stopped with a question for the mathematician. An honest non-result; it led to a sharper instruction in the method ("when the crux is the open problem itself, make it smaller"). |
| cycle 3 | Opus, 3 min, $1.00 | Proved five further identities modulo 5 and 7 (`mod-five-seven`), which reduce the crux from all primes $\equiv 1 \pmod{24}$ to primes in Mordell's six classes modulo 840 (`mordell-classes`), and had both new proofs refereed. In effect it re-derived the reduction that the blueprint had only cited. |

| a session | Opus, $1.10, and eight referees, $4.10 | Given one instruction - *formalize the reviewed elementary statements in Lean, without Mathlib, and have each Lean statement compared with the words* - it wrote `lean/` (the definition and seven statements, proved in core Lean), had `mh verify` check each, and had a blind referee read each Lean statement back (`mh review --via claude`). Formalizing made it sharpen one statement (`mod-five-seven` now says $n \ge 2$), which voided a review that rested on it; that one was reviewed again. |
| a fault found | - | One referee remarked that the packet never showed what Lean's `Solvable` *means*: the record of the definition held only its type, `Nat → Prop`. That was a fault in the harness. It was repaired - `mh verify` now records what a definition says, with every statement that uses it - and `mh verify --all` was run again. The seven comparisons no longer counted, as they should not: the referees had not seen the definition. |
| cycle 4 | Opus, 83 s, $1.33 | `mh run` found seven statements whose Lean form "the reviewer has not compared with the words" and had each compared again, now with the definition in front of the referee. All passed. One referee could not write its report and an older report file was recorded in its place; the agent noticed and said so in the journal, and `mh` now refuses a report that is already on record. |

The goal is open, as it has been since 1948. What the record shows is where exactly it is open, that everything
beneath that point was checked by someone who did not write it, and what it cost.

The six referee runs of cycle 1 were started before the ledger booked nested runs, so their cost is not in
`journal/runs.jsonl`; from cycle 3 on every headless run is booked. The Lean session was started directly, not
by `mh run`, so its own $1.10 is not in the ledger either; its eight referees are.

## Things to look at

- `blueprint/reduction.md` and its checks in `checks/reduction/`: the first referee enumerates all 23 residues
  and checks the lower bounds of every lemma used; the Lean record shows the statement Lean checked *and* the
  definition of `Solvable` it rests on; the last review reads both back against the words.
- `lean/ErdosStraus/Solvable.lean`: the definition clears denominators, $4xyz = n(yz + xz + xy)$ over the
  natural numbers, where the words say $4/n = 1/x + 1/y + 1/z$. Whether those say the same is exactly what a
  referee has to judge, and what Lean cannot.
- `checks/five-mod-eight/`: two reviews one after the other, the first of them the misfiled report mentioned
  above. The record keeps what happened, including what went wrong.
- `blueprint/one-mod-24.md`: *reviewed, rests on unchecked* - its proof is fine, and it stands on an open
  conjecture. That is what "solid" guards against.
- `blueprint/search.md`: a computation with its bounds; *verified (re-run)* and deliberately off the route - a
  search is a sanity check, not a step of the proof.
- `journal/`: an open question under "needs you", and the notes of each cycle.
