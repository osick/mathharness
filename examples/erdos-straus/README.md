# A worked example: the Erdős–Straus conjecture

A complete small project, as `mh` and real agents left it. Nothing here was written for show: the statements
after the first commit, every review under `checks/`, the journal and the cost ledger come from three unattended
cycles (`mh run --cycles 1`, Claude Code headless) on 2026-11-17.

```bash
cd examples/erdos-straus
mh status --all        # where it stands
mh show reduction      # one statement, its status and its checks
mh view --open         # the whole thing as a page
mh verify --all        # re-run the computation
```

## What happened

| | Who | What |
|---|---|---|
| start | a person | `PROBLEM.md`, and a first blueprint: the definition, five identities for residue classes, the reduction to $n \equiv 1 \pmod{24}$, Mordell's theorem as a cited result, a search up to 20000, and the goal with a plan. Everything *claimed*, nothing checked. |
| cycle 1 | Sonnet, 2.5 min, $0.58 | Had six statements refereed blind (`mh review --via claude`); all passed. The route went from 1 of 9 solid to 7 of 9. |
| cycle 2 | Sonnet, 16 s, $0.09 | Met the crux - primes $\equiv 1 \pmod{24}$, which is the conjecture itself - and stopped with a question for the mathematician. An honest non-result; it led to a sharper instruction in the method ("when the crux is the open problem itself, make it smaller"). |
| cycle 3 | Opus, 3 min, $1.00 | Proved five further identities modulo 5 and 7 (`mod-five-seven`), which reduce the crux from all primes $\equiv 1 \pmod{24}$ to primes in Mordell's six classes modulo 840 (`mordell-classes`), and had both new proofs refereed. In effect it re-derived the reduction that the blueprint had only cited. |

The goal is open, as it has been since 1948. What the record shows is where exactly it is open, that everything
beneath that point was checked by someone who did not write it, and what it cost.

The six referee runs of cycle 1 were started before the ledger booked nested runs, so their cost is not in
`journal/runs.jsonl`; from cycle 3 on every headless run is booked.

## Things to look at

- `blueprint/reduction.md` and its review in `checks/reduction/`: the referee enumerates all 23 residues and
  checks the lower bounds of every lemma used.
- `blueprint/one-mod-24.md`: *reviewed, rests on unchecked* - its proof is fine, and it stands on an open
  conjecture. That is what "solid" guards against.
- `blueprint/search.md`: a computation with its bounds; *verified (re-run)* and deliberately off the route - a
  search is a sanity check, not a step of the proof.
- `journal/`: an open question under "needs you", and the notes of each cycle.
