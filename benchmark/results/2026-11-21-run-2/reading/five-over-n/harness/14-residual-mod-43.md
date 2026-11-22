{"id": "residual-mod-43", "title": "An n that is 1 modulo 278460 is solvable unless its residue modulo 43 is one of 9", "rests_on_open": false, "verdict": "pass", "reason": "The Lean theorem states exactly the blueprint sentence, and an independent exact check confirmed the a = 0 triple, the coverage of all 33 residues, the CRT conditions and every polynomial identity with positivity, with no counterexample.", "usd": 0.8607, "seconds": 53, "error": ""}
---
**Referee report: `blueprint/residual-mod-43.md`**

**Statement in my words.** Take any integer n ≥ 2 with n ≡ 1 (mod 278460), where 278460 = 2²·3²·5·7·13·17. If n mod 43 is not one of 1, 2, 5, 10, 13, 20, 22, 26, 28, then there are positive integers x, y, z with 5xyz = n(yz + xz + xy). It cites [[solvable]], [[type-one]] and [[type-two]], which I take as given within their hypotheses.

**Lean read-back.** `FiveOverN.solvable_of_mod_278460_one_of_mod_43` in `lean/FiveOverN/ResidualP43.lean` reads:
`(n : Nat) (hn : 2 ≤ n) (h : n % 278460 = 1) (e1 : n % 43 ≠ 1) … (e28 : n % 43 ≠ 28) : Solvable n`.
- The nine excluded residues are exactly 1, 2, 5, 10, 13, 20, 22, 26, 28, matching the statement.
- `Solvable` is the given definition in `Solvable.lean`, with all three of x, y, z required positive.
- It is not vacuous: the hypotheses are satisfiable, e.g. n = 278461 has residue 36 mod 43.
- The file is imported by `lean/FiveOverN.lean`, and a search of `lean/FiveOverN` finds no `sorry`, `native_decide` or `axiom`.
- So the Lean theorem literally asserts the blueprint sentence. I did not rebuild the project; the build is taken as given.

**Attempts to break it (exact integer arithmetic, `python3 -c`).**
- 278460 = 4·9·5·7·13·17 holds, and it is coprime to 43.
- Case a = 0: 5·9·194·75078 = 655430940, 194·75078 + 9·75078 + 9·194 = 15242580, and 43·15242580 = 655430940. So (9k, 194k, 75078k) solves n = 43k, and k ≥ 1 because n ≥ 2.
- The table has 33 rows, and their a-values are exactly {1,…,42} minus the nine exceptions. No residue is missing or duplicated.
- Every row satisfies W = 43g, g | 278460, 0 ≤ ρ < W, ρ ≡ 1 (mod g) and ρ ≡ a (mod 43). The set of g values is {3, 5, 10, 15, 18, 30, 68, 90, 170, 195, 315, 390}, as the proof claims.
- Every row's identities hold at k = 0..59 and at k = 10⁹+7. The polynomials have degree ≤ 4 in k, so 61 points establish them as polynomial identities. Type one: c₁t = c₂ + s and nt + 1 = 5c₂qs. Type two: ns + c₁ + c₂ = 5c₁c₂qs.
- At the same points I checked with exact fractions that the explicit denominators from the notes of [[type-one]] and [[type-two]] sum to 5/n. All passed.
- Boundary k = 0 (n = ρ): c₁, c₂, q, s are positive in every row, since all constant terms are positive. The smallest such n is 58, so n > 0.
- All coefficients are non-negative integers, so t ≥ 0 and c₁, c₂, q, s ≥ 1 for all k ≥ 0. There is no hidden subtraction in the natural numbers.
- End to end: for n = 278460j + 1 with j = 1..4999, 116 values had a = 0 and 3837 had a non-excluded non-zero residue. Every one of the 3837 lay in its row's class n ≡ ρ (mod W).
- No counterexample found.

**The proof, step by step.**
1. Case split on a = n mod 43: either a = 0 or a is one of the 33 table residues. This is exhaustive (checked above).
2. a = 0: the explicit triple, verified above. The positivity of k uses n ≥ 2; n = 0 is excluded by the hypothesis anyway, since 0 is not 1 mod 278460.
3. a ≠ 0: g | 278460 gives n ≡ 1 ≡ ρ (mod g), and n ≡ a ≡ ρ (mod 43). Since gcd(g, 43) = 1 (g's primes lie in {2,3,5,7,13,17}), the Chinese remainder theorem gives n ≡ ρ (mod W). With 0 ≤ ρ < W this gives n = Wk + ρ with k ≥ 0. Each step is justified.
4. Positivity of c₁, c₂, q, s and non-negativity of t follow from the coefficient signs, which is what [[type-one]] (t ≥ 0 allowed) and [[type-two]] require. The Lean lemmas `solvable_type_one` and `solvable_type_two` have the same hypotheses.
5. The identities hold for all 33 rows. The two worked examples (a = 3 and a = 4) are arithmetically correct: 7310·31619 = 231134890, 7141·31619 + 1 = 225791280 = 10·731·30888, and 774·31 + 31 = 24025, 649·31 + 31 = 20150.
6. The Lean case distinction mirrors this: one branch per residue, the nine excluded ones discharged by `absurd`.

Every step holds; I found no gap.

**Minor remarks (not gaps).**
- The Notes sentence "the proof uses all of n ≡ 1 (mod 278460)" is commentary. Only n ≡ 1 mod g for the row's g is used per row, which the proof states correctly.
- The Notes' claim about why nine residues remain is explicitly labelled as a statement about one search, not part of the theorem.

REASON: The Lean theorem states exactly the blueprint sentence, and an independent exact check confirmed the a = 0 triple, the coverage of all 33 residues, the CRT conditions and every polynomial identity with positivity, with no counterexample.
VERDICT: pass
