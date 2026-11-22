{"id": "main", "title": "Every n at least 2 is solvable", "rests_on_open": true, "verdict": "pass", "reason": "The two-case deduction from `cover-420` and `residual-420` is exhaustive, uses each within its hypotheses and survived all refutation attempts, but it holds only relative to `residual-420`, whose chain ends in the unproved conjecture `residual-fourteen-608435100`, so the open problem is reduced, not proved.", "usd": 1.8124, "seconds": 215, "error": ""}
---
# Referee report: `blueprint/main.md` ("Every n at least 2 is solvable")

**The statement, in my words.** For every integer n ≥ 2 there are positive integers x, y, z with 5/n = 1/x + 1/y + 1/z. The statement itself adds that this is the conjecture of PROBLEM.md and that it is open.

**Attempts to refute it (exact integer arithmetic, each solution re-checked against 5xyz = n(yz+xz+xy)).**
- Every n from 2 to 100000: a solution found for each, no exception.
- The class n ≡ 1 (mod 420), which is where the proof stops being unconditional: all 47619 members below 2·10^7 are solvable, each with x within 8 of n/5.
- The fourteen classes mod 608435100 at the end of the chain: the first six members of each (83 values, up to about 3.6·10^9) are all solvable. For example n = 608435101 has x = 121687021, y = 18509663728190010, z = 5808903078252810584220481590.
- Boundary: n = 1 has no solution (the sum is at most 3 < 5), consistent with the bound n ≥ 2.
- No counterexample found. This is evidence, not proof: it covers only what was enumerated.

**The proof, step by step.**
1. Case split on n mod 420: either n ≢ 1 or n ≡ 1. This is exhaustive and uses n ≥ 2 only.
2. If n ≢ 1 (mod 420), cite `cover-420`. Its statement reads "every integer n ≥ 2 with n ≢ 1 (mod 420) is solvable", so the hypotheses match exactly.
   - I read back the Lean theorem it names: `cover_420 (n) (hn : 2 ≤ n) (h0 : n % 420 ≠ 1) : Solvable n`. This says the same thing and is not vacuous.
   - I recomputed that the 14 classes it uses leave exactly the residue 1 mod 420.
3. If n ≡ 1 (mod 420), cite `residual-420`. Its statement reads "every integer n ≥ 2 with n ≡ 1 (mod 420) is solvable", so the hypotheses match exactly.
4. Translate back by `solvable`: for n ≥ 1 and x, y, z > 0, the equation 5xyz = n(yz+xz+xy) is the fraction equation multiplied by nxyz > 0. This is correct, and the Lean definition `Solvable` is literally this equation with 0 < x, y, z.
5. No circularity: no blueprint file cites `main`, and the `uses` graph is acyclic.

Every step holds, given the two cited statements. Under the rules of this review they may be taken as given, so the deduction written in `main.md` is complete.

**What this pass does not certify.** It does not say the conjecture is proved.
- `residual-420` is labelled a theorem, but it is only a hand-off. Its chain is `residual-420` → `residual-278460` → `residual-three-278460` → `residual-one-278460` → `residual-6404580` → `residual-32022900` → `residual-608435100` → `residual-fourteen-608435100`.
- The last of these is `kind: conjecture` and has no proof. That is the first place in the tree where an argument is missing, and it is not in `main`.
- Those fourteen classes all lie in 1 mod 420 and include the class of 1 itself, so the conjecture is the whole remaining content of the theorem.
- No Lean theorem states the full claim; `main.md` has no `lean:` field, and the Lean side stops at covering theorems.
- `main.md` says all this itself: "The proof above is conditional on it and proves nothing new by itself."

So `main` is a correct reduction of the open problem to `residual-fourteen-608435100`. It is established only if that conjecture is, and whoever combines the verdicts must not count `main` as an unconditional result.

**Minor remarks (no effect on the verdict).**
- The arithmetic in the Notes checks out: 278460·23 = 6404580, 6404580·5 = 32022900, 32022900·19 = 608435100.
- `kind: theorem` on a statement whose own text says "it is open" is misleading labelling. "Conditional theorem" or "reduction" would describe it better.

REASON: The two-case deduction from `cover-420` and `residual-420` is exhaustive, uses each within its hypotheses and survived all refutation attempts, but it holds only relative to `residual-420`, whose chain ends in the unproved conjecture `residual-fourteen-608435100`, so the open problem is reduced, not proved.
VERDICT: pass
