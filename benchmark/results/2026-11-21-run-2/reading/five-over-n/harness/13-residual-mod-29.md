{"id": "residual-mod-29", "title": "An n that is 1 modulo 278460 is solvable unless its residue modulo 29 is one of 10", "rests_on_open": false, "verdict": "pass", "reason": "The table covers exactly the 18 non-excluded non-zero residues, every row's congruence, positivity and polynomial identity checks out exactly, the a = 0 triple is correct, and the Lean theorem literally asserts the stated result.", "usd": 0.8267, "seconds": 53, "error": ""}
---
**Referee report: `blueprint/residual-mod-29.md`**

**The statement, in my words.** Let n ≥ 2 with n ≡ 1 (mod 278460), where 278460 = 2²·3²·5·7·13·17. If n mod 29 is not in {1, 2, 5, 6, 8, 11, 15, 18, 21, 22}, then there are positive integers x, y, z with 5xyz = n(yz + xz + xy). That leaves 19 allowed residues: 0 and 18 non-zero ones.

**Attempts to break it.**
- **Coverage.** The 18 table rows together with the 10 excluded residues are exactly 1..28, with no residue missing or duplicated; a = 0 is handled separately.
- **Case a = 0.** 5·6·175·30450 = 159862500 = 29·(175·30450 + 6·30450 + 6·175). The equation is homogeneous of degree 3 in k, so it scales, and n ≥ 2 forces k ≥ 1.
- **Row side conditions.** For each of the 18 rows I recomputed W = 29g, g | 278460, 0 ≤ ρ < W, ρ ≡ 1 (mod g) and ρ ≡ a (mod 29). All hold.
- **Row identities.** For every row and every k = 0..199 I checked, in exact integer arithmetic:
  - c₁, c₂, q, s > 0 and t ≥ 0;
  - type one: c₁t = c₂ + s and nt + 1 = 5c₂qs; type two: ns + c₁ + c₂ = 5c₁c₂qs;
  - the resulting triple from the notes of [[type-one]] / [[type-two]] satisfies 5xyz = n(yz + xz + xy) directly.
  
  All pass. The identities have degree at most 3 in k, so 200 points establish them as polynomial identities.
- **Boundary k = 0.** The constant terms of c₁, c₂, q, s are positive in every row (smallest are 1 and 2), so k = 0 is not degenerate. The row a = 16 has ρ = 16 < 29, which is fine.
- **Actual n.** For n = 278460j + 1, j = 1..399, 262 values have an allowed residue; each lands in the class ρ mod W of its row (or is a multiple of 29). The n ≥ 2 hypothesis only excludes n = 1, which has the excluded residue 1 anyway.
- **Arithmetic.** 278460 = 4·9·5·7·13·17 is correct and coprime to 29.

**Lean read-back.** `FiveOverN.solvable_of_mod_278460_one_of_mod_29` takes `(n : Nat) (hn : 2 ≤ n) (h : n % 278460 = 1)` and ten hypotheses `n % 29 ≠ r` for r = 1, 2, 5, 6, 8, 11, 15, 18, 21, 22, and concludes `Solvable n`.
- This is literally the blueprint statement, and `Solvable` is the unmodified definition from PROBLEM.md.
- It is not vacuous: the hypotheses are satisfiable, e.g. j = 2 gives n = 556921 with residue 0.
- It reduces by `omega` to n ≡ 1 mod 4, 9, 5, 7, then a 29-way case split dispatches to `multiple_of_29` and the `fam_W_ρ` theorems, whose statements match the table rows.
- No `sorry`, `native_decide` or `axiom` appears in `lean/FiveOverN/`.

**The proof, step by step.**
1. Case a = 0: correct, as computed above.
2. Case a ≠ 0, the congruence step: g | 278460 gives n ≡ 1 ≡ ρ (mod g); n ≡ a ≡ ρ (mod 29); gcd(g, 29) = 1 gives n ≡ ρ (mod 29g). With 0 ≤ ρ < W this gives n = Wk + ρ, k ≥ 0. This holds.
3. Positivity: non-negative coefficients and positive constant terms give c₁, c₂, q, s ≥ 1 and t ≥ 0 for all k ≥ 0. Verified from the table.
4. The identities are as [[type-one]] and [[type-two]] require, and the hypotheses of those lemmas (n, c₁, c₂, q, s positive, t non-negative) are exactly what step 3 supplies. The two worked examples (a = 3, a = 9) are arithmetically right.
5. The "one checks for each row" and "checked by expanding" steps are finite verifications over an explicit table; I redid all of them.

Every step holds.

**Remarks (not gaps).**
- The front matter lists `uses: [solvable, type-one, type-two]`, consistent with the citations in the proof.
- The Notes' remarks about the search and the 10 residues left are explicitly flagged as not part of the claim.
- The Notes say only n ≡ 1 mod 4, 9, 5, 7 is used; in fact only mod 2, 3, 5, 7 is needed (g is squarefree). This is harmless.

REASON: The table covers exactly the 18 non-excluded non-zero residues, every row's congruence, positivity and polynomial identity checks out exactly, the a = 0 triple is correct, and the Lean theorem literally asserts the stated result.
VERDICT: pass
