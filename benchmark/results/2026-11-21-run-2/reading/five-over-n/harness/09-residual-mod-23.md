{"id": "residual-mod-23", "title": "An n that is 1 modulo 278460 is solvable unless it is 1, 4 or 6 modulo 23", "rests_on_open": false, "verdict": "pass", "reason": "The Lean theorem states exactly the sentence, and an independent exact check confirms all 19 table rows (congruences, positivity, polynomial identities), the a = 0 identity, and 173 915 concrete n with no failure.", "usd": 1.3114, "seconds": 124, "error": ""}
---
# Referee report: `blueprint/residual-mod-23.md`

**Statement, in my words.** Every natural number n ≥ 2 with n ≡ 1 (mod 278460) and n mod 23 ∉ {1, 4, 6} admits positive integers x, y, z with 5xyz = n(yz + xz + xy). The statement also asserts 278460 = 2²·3²·5·7·13·17 and that this is coprime to 23.

**Lean read-back.** `FiveOverN.solvable_of_mod_278460_one_of_mod_23` in `lean/FiveOverN/Residual.lean:168` reads literally:
`(n : Nat) (hn : 2 ≤ n) (h : n % 278460 = 1) (e1 : n % 23 ≠ 1) (e4 : n % 23 ≠ 4) (e6 : n % 23 ≠ 6) : Solvable n`.
- This is the sentence as written, with `Solvable` the definition given with the problem in `Solvable.lean`.
- It is not vacuous: the smallest admissible n is 278461 = 23·12107, residue 0, and 278460 ≡ 22 (mod 23), so all 23 residues occur.
- The edge n = 1 is excluded by `hn`, and has residue 1 anyway.
- `Residual.lean` is imported by `lean/FiveOverN.lean`.
- A search of `Basic.lean`, `Residual.lean` and `Solvable.lean` found no `sorry`, `axiom`, `native_decide`, `macro`, `notation`, `set_option` or `instance`.
- The 19 row theorems and the case split in `solvable_of_mod_23` match the blueprint table row by row: same W, ρ, type and parameters, with residues 1, 4, 6 discharged by `absurd`.
- `solvable_type_one` and `solvable_type_two` have exactly the hypotheses of [[type-one]] and [[type-two]]: n, c₁, c₂, q, s positive, t any natural number.

I did not run `lake build`; that the project builds is taken as given, as permitted.

**Attempts to break it** (my own exact integer arithmetic, not the project's generator; I did not run `code/gen_residual.py`).
1. Arithmetic of the statement: 4·9·5·7·13·17 = 278460 and gcd(278460, 23) = 1. Both hold.
2. Case a = 0: 1/5 + 1/58 + 1/6670 = 5/23 exactly.
3. All 19 rows, symbolically, with polynomials in k as coefficient lists:
   - W = 23g, g | 278460, gcd(g, 23) = 1, 0 ≤ ρ < W, ρ ≡ 1 (mod g), ρ ≡ a (mod 23): true in every row.
   - All coefficients are ≥ 0 and the constant terms of c₁, c₂, q, s are > 0: true in every row.
   - Type one: c₁t = c₂ + s and nt + 1 = 5c₂qs as polynomial identities; type two: ns + c₁ + c₂ = 5c₁c₂qs. All 19 rows hold coefficient by coefficient.
   - The residues with a row are exactly {2, 3, 5, 7, …, 22}; together with 0 this leaves exactly {1, 4, 6}. The g values are {3, 5, 13, 30, 63}, as claimed.
4. The quadratic row a = 16: (690k + 361)(345k² + 430k + 134) + 1 = 238050k³ + 421245k² + 247690k + 48375 = 5(69k + 43)(690k² + 791k + 225). Confirmed.
5. End to end on actual n: for n = 278460j + 1, j = 1…200000 (n up to 55 692 000 001), I skipped residues 1, 4, 6 and otherwise built (x, y, z) from the table or the a = 0 formula. I asserted n mod W = ρ, positivity, and 5xyz = n(yz + xz + xy) in exact integers. All 173 915 admissible n passed, covering all 20 admissible residues. No counterexample.

**The proof, step by step.**
- *a = 0.* n = 23k with k ≥ 1 since n ≥ 2; (5k, 58k, 6670k) are positive and the fraction identity scales. Holds.
- *a ≠ 0, existence of a row.* The 19 admissible nonzero residues each have a row (item 3). Holds.
- *n ≡ ρ (mod W).* g | 278460 gives n ≡ 1 ≡ ρ (mod g); n ≡ a ≡ ρ (mod 23); gcd(g, 23) = 1 and W = 23g give the congruence mod W by CRT. Holds.
- *n = Wk + ρ with k ≥ 0.* Follows from 0 ≤ ρ < W and n ≥ 0. Holds.
- *Positivity.* Non-negative coefficients with positive constant terms give c₁, c₂, q, s ≥ 1 and t ≥ 0 for every k ≥ 0, and n ≥ 2 > 0. These are exactly the hypotheses of the cited lemmas. Holds.
- *Identities.* They are polynomial identities in k, so they hold for every k ≥ 0, not only sampled ones (item 3). The three worked examples (a = 3, 5, 16) are correct as printed.
- *Conclusion.* [[type-one]] and [[type-two]] are applied within their hypotheses. The statement is proved for all n it quantifies over; no step depends on a finite enumeration of n.

**Remarks (not gaps).**
- The proof uses only n ≡ 1 modulo 4, 9, 5, 7, 13, so the factor 17 is unused. The Notes say this, and it makes the statement weaker than what is proved, not wrong.
- The Notes' claims about the search finding nothing for a = 1, 4, 6 are outside the statement and I did not referee them.

Every step holds; I could not break the statement.

REASON: The Lean theorem states exactly the sentence, and an independent exact check confirms all 19 table rows (congruences, positivity, polynomial identities), the a = 0 identity, and 173 915 concrete n with no failure.
VERDICT: pass
