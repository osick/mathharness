{"id": "classes-mod-60", "title": "Every n not congruent to 1 modulo 60 is solvable", "rests_on_open": false, "verdict": "pass", "reason": "All nine identities are exact polynomial identities with positive denominators, the residue case split is exhaustive with only n ≡ 1 (mod 60) left out, and the Lean theorem `not_mod_60_1` states literally the same non-vacuous claim.", "usd": 1.1467, "seconds": 129, "error": ""}
---
**Referee report: `blueprint/classes-mod-60.md`**

**The statement, in my words.** For every integer n ≥ 2 with n mod 60 ≠ 1 there are positive integers x, y, z with 5xyz = n(yz + xz + xy), i.e. 5/n = 1/x + 1/y + 1/z. It cites only `[[solvable]]` (the definition, plus the equivalence of the cleared and fractional forms for n ≥ 1), and names the Lean theorem `FiveOverN.not_mod_60_1`.

**Attempts to break it.**
- Boundary cases, taking the witness the proof's case analysis produces:

  | n | identity | (x, y, z) |
  |---|---|---|
  | 2 | 7 (k=0) | (1, 2, 1) |
  | 3 | 4 (k=0) | (1, 3, 3) |
  | 4 | 5 (k=0) | (2, 2, 4) |
  | 7 | 8 (k=0) | (2, 14, 7) |
  | 11 | 9 (k=0) | (3, 33, 11) |
  | 31 | 6 | (8, 248, 31) |
  | 59 | 5 | (24, 24, 708) |
  | 62 | 7 | (13, 16926, 273) |

  All satisfy the cleared equation exactly; the k = 0 instances are legitimate because a = k+1, s, b ≥ 1.
- I re-implemented the proof's case analysis literally, with assertions on every side condition (5a = n+2, 3s = n+1, 3s = a+1, 15b = n+4, the derived residues mod 15, k ≥ 1 or k ≥ 0). It ran over all 295,000 values of n in [2, 300000] with n mod 60 ≠ 1: every witness is positive and satisfies 5xyz = n(yz+xz+xy) in exact integer arithmetic, and no assertion fired. Identity usage was 10000, 40000, 60000, 60000, 60000, 5000, 20000, 20000, 20000 for identities 1–9, so every branch is exercised.
- 19,653 random n below 10^40 with n mod 60 ≠ 1: all exact.
- Each of the nine identities on its own full domain, for k < 20000 (k ≥ 1 for identities 1–3, k ≥ 0 for 4–9): all exact. Both sides are polynomials in k of degree at most 6, so agreement at 20000 points makes each a polynomial identity, valid for all k.
- Scope at the edges: n = 1 is not solvable (1/x+1/y+1/z ≤ 3 < 5), but it is excluded twice, by n ≥ 2 and by 1 ≡ 1 mod 60. n = 0 is not solvable and is excluded by n ≥ 2. No counterexample found.

**The proof, step by step.**
- Reduction: n ≥ 2 ≥ 1, so by `[[solvable]]` a fractional identity with positive denominators suffices. Holds.
- Identities 1–9: I re-added the fractions by hand for each.
  - 1: (2+2+1)/(2k).
  - 2: (3+1+1)/(3k).
  - 3: (3+2+1)/(6k) = 1/k = 5/(5k).
  - 4: (n+2)/(na) with 5a = n+2.
  - 5: 1/a + 1/(na) = (n+1)/(na) with 5a = n+1.
  - 6: (n+1+a)/(na) = 5a/(na) with 4a = n+1.
  - 7: 1/(sna) + 1/(sa) = (1+n)/(sna) = 3/(na), then (n+3)/(na) with 5a = n+3.
  - 8: 1/(sna) + 1/(sn) = (1+a)/(sna) = 3/(na), same finish.
  - 9: (n+1+3)/(3nb) = 15b/(3nb).
  
  All correct, and all denominators are positive on the stated ranges of k.
- Case split mod 5 is exhaustive (residues 0, 3, 4, 2, 1).
  - Residue 0: n = 5k with n ≥ 5, so k ≥ 1.
  - Residue 2: split mod 3. 3 | n gives k ≥ 1; (1 mod 3, 2 mod 5) is 7 mod 15; (2 mod 3, 2 mod 5) is 2 mod 15. Correct by CRT.
  - Residue 1: 3 | n gives identity 2 (k ≥ 1 since n ≥ 3; left implicit here, stated in the previous bullet). (2 mod 3, 1 mod 5) is 11 mod 15. Otherwise n ≡ 1 mod 15, and n ≡ 1 mod 4 would force n ≡ 1 mod 60, which is excluded. The remaining residues mod 4 are 0, 2 (even, identity 1, k = n/2 ≥ 1) and 3 (identity 6). Exhaustive.
- Every step holds; I found no "clearly" or "similarly" hiding work.

**Lean read-back.** `theorem not_mod_60_1 (n : Nat) (hn : 2 ≤ n) (h : n % 60 ≠ 1) : Solvable n`, in namespace `FiveOverN`, with `Solvable` as in the unmodified `Solvable.lean`.
- It says literally what the statement says, over the same set of n.
- It is not vacuous: n = 2 satisfies both hypotheses.
- `Results.lean` and `Basic.lean` contain no `sorry`, `axiom`, `native_decide`, macros, notation or attributes (searched).
- The witnesses in the nine `mod_M_r` proofs are the same triples as identities 1–9, and the assembly (`mod_5_2`, `mod_3_2`, `not_mod_60_1`) mirrors the blueprint's case split.
- I did not build the project; that it builds is taken as given, as permitted.

**Remarks (not gaps).**
- The title omits "n ≥ 2"; read alone it would be false for n = 0. The statement body has the hypothesis.
- The Notes' count is correct: the eleven classes used leave exactly residue 1 uncovered mod 60, giving 59/60 and 15/16.
- The Notes' remark that identities 4–9 are instances of `[[type-one]]`/`[[type-two]]` is not used by the proof. I spot-checked identities 4, 5 and 6 only.

REASON: All nine identities are exact polynomial identities with positive denominators, the residue case split is exhaustive with only n ≡ 1 (mod 60) left out, and the Lean theorem `not_mod_60_1` states literally the same non-vacuous claim.
VERDICT: pass
