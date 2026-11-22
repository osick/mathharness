{"id": "Statement 7", "title": "No family class contains the residue 1", "rests_on_open": null, "verdict": "pass", "reason": "If r ≡ 1 (mod m) then n = 1 lies in the family set, Statement 4 gives positive letters satisfying (A) or (B), and 5 = 1/x+1/y+1/z ≤ 3 is impossible; every step checks, and exhaustive small-letter tests found no counterexample.", "usd": 1.3278, "seconds": 234, "error": ""}
---
**Referee report: Statement 7 (result.md, line 399)**

**The statement, in my words.** Take one of the seven families A1–A3, B1–B4 of Statement 4 with its fixed letters positive integers. Let S be its set of n: the n ≥ 1 for which the remaining letters, computed by the table's formulas, are integers. If a whole residue class {n ≥ 1 : n ≡ r (mod m)} lies in S, then r ≢ 1 (mod m). Equivalently, 1 is never in S.

**Attempts to refute.**
- n = 1 itself: an exact search over 1 ≤ x ≤ y ≤ z ≤ 200 for 5xyz = yz + xz + xy found no solution.
- Letter equations at n = 1: (A) and (B) both become 5efwt = t + e + f; an exact search over all e, f, w, t ≤ 40 found no solution.
- Family sets taken literally from the table's formulas (exact rational arithmetic), all fixed-letter triples ≤ 12: 444 triples for A1 (those with t ∣ e+f) and 1728 for each of the other six. In every case 1 ∉ S.
- In the same run, every n found in S gave positive integer letters satisfying (A) or (B): 0 failures. So the part of Statement 4 that the proof uses holds on this range.
- Boundary m = 1: the class is all n ≥ 1, and the statement then says no family set is all of ℕ₊. This is consistent, since 1 ∉ S.
- Reading with n ≥ 2 (the form of the Lean theorems): could S contain every n ≥ 2 with n ≡ 1 (mod m) and miss only n = 1? No, because S is periodic. The same run tested n, n+P, n+2P for all n ≤ P with P = 5ef, 5ewt−1, 5afw, 5aef, 5eft, 5afw, 5aew for A1, A2, A3, B1, B2, B3, B4: 0 failures.
- Lean: no theorem named `mod_M_1` exists in `lean/`. The statement does not rest on Lean; `solvable_A` and `solvable_B` require 0 < e, f, w, t, matching the write-up.

**The proof, step by step.**
1. "If r ≡ 1 (mod m), then n = 1 is in the class." This holds because Statement 4 defines the family set over n ≥ 1, and Statement 4a writes the class the same way, as {n ≥ 1 : n ≡ r}.
2. "The formulas give positive integers e, f, w, t." This is Statement 4, cited within its hypotheses (n ≥ 1, fixed letters ≥ 1). I rechecked positivity at n = 1 by hand: every non-fixed letter is a quotient of positive quantities, and in A2 the divisor m = 5ewt − 1 is at least 4.
3. "By (A) or (B), 5/1 would be a sum of three unit fractions." This is Statements 1 and 2 with n = 1; their hypotheses are exactly what Statement 4 supplies.
4. "Such a sum is at most 3." Each unit fraction is at most 1, and 3 < 5. The contradiction can also be seen without fractions: 5efwt = t + e + f ≤ 3·max(e, f, t) ≤ 3efwt.

Every step holds. The proof covers all seven families and all positive fixed letters uniformly, with no enumeration and no hidden case.

**Remarks (none is a gap in the statement).**
- The parenthetical "that is how every theorem above arises" is loose. The eight "multiples" theorems (r = 0) do not come from a family; they trivially avoid residue 1.
- For the n ≥ 2 reading, and for the "Consequently" paragraph, one needs that S is periodic. The proof does not say so, but Statement 4 asserts it ("this set is a union of residue classes"), and it takes one line per family. For example, in B4 the shift n → n + 5aew moves f by a and leaves e + nf unchanged mod a.
- The closing sentence about polynomial families ("By Statement 4a the same is true…") also needs this periodicity. Statement 4a only gives integrality for large n, and periodicity is what carries it down to n = 1. With it, the sentence follows.
- The claim that 5/k² is solvable whenever 5/k is holds trivially, since a multiple of a solvable number is solvable.

REASON: If r ≡ 1 (mod m) then n = 1 lies in the family set, Statement 4 gives positive letters satisfying (A) or (B), and 5 = 1/x+1/y+1/z ≤ 3 is impossible; every step checks, and exhaustive small-letter tests found no counterexample.
VERDICT: pass
