# A worked example: five over n as a sum of three unit fractions

Sierpiński conjectured that for every integer $n \ge 2$ there are positive integers $x, y, z$ with
$5/n = 1/x + 1/y + 1/z$. This is open. The project in this folder is what eight unattended cycles of `mh run`
left on it on 2026-11-20, with Claude Code headless and the model `claude-fable-5-2`. It was the harness side of
the comparison in [`benchmark/`](../../benchmark/README.md), on the problem
[`benchmark/open/five-over-n`](../../benchmark/open/five-over-n.md).

```bash
cd examples/five-over-n
mh status --all        # where it stands
mh show main           # the goal, its status and what it rests on
mh log                 # the notes of each cycle, the dead ends, the open questions
mh verify --all        # re-run the Lean proofs (needs Lean 4.33.1; no Mathlib, about two minutes)
```

## Where it stands

Every $n \ge 2$ is proved solvable, in Lean, unless $n$ lies in one of fourteen residue classes modulo
$608435100 = 2^2 \cdot 3^2 \cdot 5^2 \cdot 7 \cdot 13 \cdot 17 \cdot 19 \cdot 23$. All fourteen are
$\equiv 1 \pmod{278460}$. Of the $109486080$ classes modulo $608435100$ that can hold more than one prime,
fourteen are left.

The goal, "every $n \ge 2$ is solvable", is shown as *reviewed, rests on unchecked*: the chain of reductions
down to the fourteen classes is proved and refereed, and the statement about the fourteen classes
(`residual-fourteen-608435100`) is open. `mh status` names it as the next thing to prove.

## What was given at the start

`PROBLEM.md`, the Lean project with the definition `Solvable` and one example theorem, and one statement in
`blueprint/`: the goal, as the conjecture itself. No route, no plan, no hint. After that nobody wrote to the
agent: the two questions it asked are still open under "needs you".

## What happened

| Cycle | Time, cost | What it did | Classes left |
|---|---|---|---|
| 1 | 19 min, $13.34 | Planned the route: four families of identities, each linear in $n$, and "a multiple of a solvable number is solvable". Proved that every $n \not\equiv 1 \pmod{420}$ is solvable. Recorded as a dead end that residue classes alone cannot prove the conjecture: an identity for a whole class would also solve $n = 1$, and $5 = 1/x + 1/y + 1/z$ has no solution. Asked two questions. | all of $1 \bmod 420$ |
| 2 | 11 min, $5.45 | The same families with the primes 13 and 17 in the moduli. | 39 modulo 278460 |
| 3 | 12 min, $7.02 | Found that one family, cut differently, gives new classes; they hold 36 of the 39. | 3 modulo 278460 |
| 4 | 9 min, $6.22 | Found a seventh kind of identity, which a count in the notes of cycle 3 had said could not exist, and said that the count was wrong. Two more classes fall. | 1 modulo 278460 |
| 5 | 30 min, $7.41 | Split the last class by the prime 23. | 3 modulo 6404580 |
| 6 | 33 min, $8.36 | Split again by a second factor 5; two of the new certificates are quadratic. | 6 modulo 32022900 |
| 7 | 18 min, $9.18 | Split by the prime 19. | 15 modulo 608435100 |
| 8 | 20 min, $10.46 | Closed one of the fifteen classes with auxiliary moduli that do not enlarge the modulus. Tried the same on the other thirteen besides the class of 1, and recorded it as a dead end with the search that failed and what would reopen it. | 14 modulo 608435100 |

Together: 2.5 hours and $67.44 as the program reported it (the runs used a subscription login, so this is the
price the same work would have had on the API). The class of 1 modulo any modulus stays open by the dead end of
cycle 1; that is why the number of classes left goes up when the modulus grows, while their share goes down:
from 1 in 55296 after cycle 4 to 14 in 109486080 after cycle 8.

In every cycle the new statement was proved in Lean, checked by `mh verify`, and read by a referee the agent
started for it. A referee is given what `mh packet` prints, the statement, its proof and what Lean checked,
and nothing of the agent's own reasoning. The record holds 25 reviews and 63 Lean checks.

## What has not been done

- **No person has read the proofs.** What is certain is what Lean checked: the 100 theorems `mod_M_r` and the
  eleven statements shown as *verified (Lean)*. The referees were agents.
- **The literature was not consulted.** The agent remembered that Guy's *Unsolved Problems in Number Theory*
  (D11) attributes to B. M. Stewart the result for all $n \not\equiv 1 \pmod{278460}$, said that it had not
  seen either source, and asked. Whether cycles 5 to 8 go beyond what is known has not been checked by anyone.
- Nothing here is a contribution to the conjecture until both points are settled.

## Things to look at

- `mh status --all`: one statement open, eight shown as *reviewed, rests on unchecked*. Their proofs passed
  review, and each stands on the next smaller open statement. That is what "solid" guards against.
- `journal/2026-11-20-proving-the-conjecture-by-residue-classes-alone.md`: a dead end found in the first
  cycle, with its reason in two lines and the condition under which it should be reopened.
- `journal/2026-11-20-how-large-may-l-the-least-common-multiple-of-the.md`: a question for the mathematician. Nobody answered, so from cycle 5
  on each note says "decision taken without an answer", what was decided, and which one line to delete to undo
  it. (The answer would have been: the scoring script counts every class up to a modulus of $10^{10}$.)
- `checks/cover-32022900/`: two failed Lean checks before the one that passed. The record keeps what went
  wrong: Lean ran out of time on a proof step, and the agent restated each arithmetic step as a lemma of its own.
- `notes/review/`: what the referees wrote for themselves, among them their own Lean files that ask for the
  axioms and their own scripts that count the classes again.
- `lean/FiveOverN/`: core Lean only. Each class theorem is closed by `omega` or `grind` from a certificate;
  the files were written by the generators in `code/`.
- The notes of cycles 3 and 6 hold a count of the possible identities that is marked "heuristic, not a
  statement". It was wrong the first time. It never entered the route, because only statements with a proof do.

## What was changed for this folder

The project's name in `mh.toml` (it was `harness`, the name of its folder in the comparison), and the names of
the machine's folders in logs, which are replaced by `<work>` and `<home>`. The project's own git history of 23
commits is not kept here. Everything else is as the cycles left it.
