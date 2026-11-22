{"id": "residual-mod-437", "title": "An n that is 1 modulo 278460 is solvable unless it lies in one of ten classes modulo 437", "rests_on_open": false, "verdict": "pass", "reason": "The case split over (n mod 23, n mod 19) is exhaustive outside the ten excluded pairs, all 18 table rows and the multiple-of-19 identity check exactly, the cited lemmas are applied within their hypotheses, and the Lean theorem states precisely this.", "usd": 1.058, "seconds": 69, "error": ""}
---
**Referee report: `blueprint/residual-mod-437.md`**

**Statement in my words.** Let n ≥ 2 with n ≡ 1 (mod 278460), where 278460 = 2²·3²·5·7·13·17. If n mod 437 is not one of 1, 29, 96, 116, 144, 162, 211, 254, 277, 305, then there are positive integers x, y, z with 5xyz = n(yz + xz + xy).

**Lean read-back.** `FiveOverN.solvable_of_mod_278460_one_of_mod_437` in `lean/FiveOverN/Residual19.lean:433` takes `(n : Nat) (hn : 2 ≤ n) (h : n % 278460 = 1)` and ten hypotheses `n % 437 ≠ r` for exactly the ten numbers above, and concludes `Solvable n`.
- This is the statement literally, with nothing added or dropped.
- It is not vacuous: of the 10051 values n = 278460j + 1 for j = 1..10051, 1081 have n mod 23 ∈ {1, 4, 6} and avoid the ten classes; the smallest is 5012281.
- A search of `lean/FiveOverN` for `sorry`, `native_decide` and `axiom` declarations found nothing.
- The Lean proof has the same case structure as the paper proof: split on n mod 23 ∈ {1, 4, 6}, then on n mod 19, with the ten `crt_437_r` lemmas translating pairs to residues mod 437.

**Attempts to break it.**
1. **The ten numbers as pairs.** I recomputed (r mod 23, r mod 19) for the ten residues and got exactly the list (*): (1,1), (1,2), (1,7), (1,10), (1,11), (4,1), (4,2), (6,1), (6,10), (6,11). The table of pairs is correct.
2. **Completeness of the case split.** With a ∈ {1, 4, 6} and b ∈ {0..18} there are 57 pairs.
   - b = 0 is the explicit identity (3 pairs).
   - The 13 values of b in Table 1 give 39 pairs.
   - b ∈ {1, 2, 7, 10, 11} gives 15 pairs, of which the ten in (*) are excluded; the remaining five, (4,7), (4,10), (4,11), (6,2), (6,7), are exactly the rows of Table 2.
   - Independently, the 1081 values of n above realise 47 distinct pairs (a, b), which is 57 − 10. No pair is missed.
3. **Row data, all 18 rows.** For every row: g divides 278460, 0 ≤ ρ < W, ρ ≡ 1 (mod g), ρ ≡ b (mod 19); in Table 1, W = 19g; in Table 2, W = 437g and ρ ≡ a (mod 23). All hold. (For the five rows with g = 1 the condition "ρ ≡ 1 mod 1" is trivially true.)
4. **Row identities, all 18 rows.** With n = Wk + ρ, I evaluated in exact integer arithmetic at k = 0..11:
   - type one: c₁t = c₂ + s and nt + 1 = 5c₂qs;
   - type two: ns + c₁ + c₂ = 5c₁c₂qs;
   - positivity of c₁, c₂, q, s.
   
   Everything holds at all 12 points. Both sides are polynomials of degree at most 3 in k, so agreement at 12 points proves the polynomial identities.
5. **The case b = 0.** 1/4 + 1/77 + 1/5852 = 5/19 exactly (rational arithmetic), so n = 19k gives x = 4k, y = 77k, z = 5852k, positive since k ≥ 1.
6. **Boundary.** k = 0 is allowed in every row (constant terms of c₁, c₂, q, s are positive; t ≥ 0 is all that [[type-one]] asks). n = 1 is excluded by n ≥ 2, and in any case 1 mod 437 is one of the ten.

**The proof, step by step.**
- **Case a ∉ {1, 4, 6}:** [[residual-mod-23]] has exactly the hypotheses n ≥ 2, n ≡ 1 (mod 278460), n mod 23 ∉ {1, 4, 6}. It is cited within its hypotheses.
- **Case b = 0:** verified in item 5.
- **Case b ≠ 0:**
  - The step "n ≡ ρ (mod W)" uses g | 278460 and the pairwise coprimality of g, 19, 23. The g that occur (1, 5, 10, 20, 21, 35, 105) have prime factors only 2, 3, 5, 7, so this is the Chinese remainder theorem and is correct.
  - n = Wk + ρ with k ≥ 0 follows from 0 ≤ ρ < W.
  - The coefficients in every row are non-negative with positive constant terms for c₁, c₂, q, s, so the positivity hypotheses of [[type-one]] and [[type-two]] hold for all k ≥ 0, and n ≥ 2 > 0.
  - Those two lemmas, as written in the blueprint and in `Basic.lean:30` and `:39`, require exactly n, c₁, c₂, q, s > 0 plus the identities checked in item 4.
- The three worked examples (b = 9, b = 3, (a, b) = (4, 7)) agree with my computation.

Every step holds. The statement claims nothing about the ten excluded classes, and the proof does not pretend to.

**Remarks, not gaps.**
- The frontmatter lists `uses: [solvable, type-one, type-two, residual-mod-23]`; all four are used and nothing else is.
- I did not review the Notes section (density figures, scoring remarks), since it lies outside the statement and proof.
- The proof uses only n ≡ 1 modulo 4, 9, 5, 7 in the new cases, as the notes say; the full hypothesis mod 278460 is needed only through [[residual-mod-23]].

REASON: The case split over (n mod 23, n mod 19) is exhaustive outside the ten excluded pairs, all 18 table rows and the multiple-of-19 identity check exactly, the cited lemmas are applied within their hypotheses, and the Lean theorem states precisely this.
VERDICT: pass
