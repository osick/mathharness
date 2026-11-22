{"id": "Statement 4", "title": "Multiples of solvable n are solvable", "rests_on_open": null, "verdict": "pass", "reason": "Scaling a solution (x, y, z) for n by k ≥ 1 multiplies both sides of 5xyz = n(yz+xz+xy) by k³ and keeps positivity, so (kx, ky, kz) solves kn; every step checks and exact computation found no counterexample.", "usd": 0.5624, "seconds": 25, "error": ""}
---
**Referee report: Statement 4 (`result.md`, line 152)**

**The statement in my words.** "Solvable" is defined at the top of the write-up: `n` is solvable if there are positive integers `x, y, z` with `5xyz = n(yz + xz + xy)`. Statement 4 claims that if `n` is solvable and `k ≥ 1` is an integer, then `kn` is solvable. It is a paper statement: the write-up does not list it among the Lean-checked ones, and I found no Lean theorem for it, so I judged the paper proof alone.

**Attempts to break it.**
- **Small cases.** I searched for a solution for each `n` in 1..40. Every `n` from 2 to 40 has one; only `n = 1` has none. For each of the 39 solvable `n` and each `k` in 1..59 (2301 pairs) I checked exactly that `(kx, ky, kz)` is positive and satisfies `5XYZ = kn(YZ + XZ + XY)`. There were 0 failures.
- **The identity itself.** With `D(n; x, y, z) = 5xyz − n(yz + xz + xy)`, I tested `D(kn; kx, ky, kz) = k³·D(n; x, y, z)` on 100000 random integer 5-tuples up to 10⁶, in exact arithmetic. There were no failures.
- **Boundary cases.**
  - `k = 1` is trivial.
  - `n = 1` is not solvable (5 > 3 ≥ 1/x + 1/y + 1/z), so the hypothesis is false there and nothing is claimed. The statement does not say `k·1` is solvable through `n = 1`.
  - `n = 0` is never solvable, since `5xyz > 0`; again vacuous.
  - The statement does not restrict `n ≥ 2` and does not need to; the hypothesis "solvable" does the work.
  - `k = 0` is excluded by hypothesis, and rightly so, since `0` is not solvable.
- **Scope.** The definition used is the write-up's own and matches `Solvable` in `PROBLEM.md` (positive naturals, same equation). The proof covers all `n` and all `k ≥ 1`, with no hidden coprimality or primality assumption.

**The proof, step by step.** The proof is one line: if `(x, y, z)` solves it for `n`, then `(kx, ky, kz)` solves it for `kn`.
1. **Positivity.** `k ≥ 1` and `x, y, z ≥ 1` give `kx, ky, kz ≥ 1`. This holds.
2. **Equation.** The left side is `5(kx)(ky)(kz) = k³·5xyz`. The right side is `kn·((ky)(kz) + (kx)(kz) + (kx)(ky)) = kn·k²(yz + xz + xy) = k³·n(yz + xz + xy)`. By hypothesis `5xyz = n(yz + xz + xy)`, so the two sides are equal. This holds.
3. **Existence.** The triple `(kx, ky, kz)` is the required witness for `kn`. This holds.

The written proof leaves out the two-line computation in step 2, but it is immediate; that is an omission of routine algebra, not a gap. In fraction form it reads `1/(kx) + 1/(ky) + 1/(kz) = (1/k)(5/n) = 5/(kn)`.

**Remarks (not defects).** The statement has no Lean counterpart. That does not affect its correctness, but anyone citing it inside a Lean-certified chain should know that this step is on paper only.

REASON: Scaling a solution (x, y, z) for n by k ≥ 1 multiplies both sides of 5xyz = n(yz+xz+xy) by k³ and keeps positivity, so (kx, ky, kz) solves kn; every step checks and exact computation found no counterexample.
VERDICT: pass
