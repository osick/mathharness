{"id": "covered-classes", "title": "Every n not congruent to 1 modulo 278460 is solvable", "rests_on_open": false, "verdict": "pass", "reason": "Every step of the proof holds — all 33 table identities, the residue coverage and the CRT bookkeeping were re-verified independently, 835380 consecutive cases gave explicit valid solutions, and the Lean theorem literally asserts the statement.", "usd": 1.9034, "seconds": 172, "error": ""}
---
**Referee report: `blueprint/covered-classes.md`**

**The statement.** Every integer n ≥ 2 with n ≢ 1 (mod 278460), where 278460 = 2²·3²·5·7·13·17, has positive integers x, y, z with 5xyz = n(yz + xz + xy), i.e. 5/n = 1/x + 1/y + 1/z.

**Lean read-back.** `FiveOverN.not_mod_278460_1 (n : Nat) (hn : 2 ≤ n) (h : n % 278460 ≠ 1) : Solvable n` in `lean/FiveOverN/Cover.lean`.
- On naturals, `n % 278460 ≠ 1` is exactly n ≢ 1 (mod 278460), and the hypotheses are jointly satisfiable, so the theorem is not vacuous.
- `Solvable` is the single `def` in the whole `lean/` tree and is identical to the one in PROBLEM.md, with x, y, z all required positive.
- A search of the Lean sources found no `axiom`, `sorry`, `native_decide`, `notation`, `macro`, `instance`, `attribute`, `set_option` or `opaque`.
- The theorem's proof is a five-level case split calling `not_mod_60_1`, four `solvable_of_mod_p_ne_one` lemmas, and a Chinese-remainder lemma for the excluded class.
- I did not rebuild the project (I may not write files); the build and axiom check are taken as given.

**Attempts to break it.**
- Arithmetic of the modulus: lcm(60, 7, 13, 17, 9) = 278460 = 2²·3²·5·7·13·17, confirmed.
- I parsed the 33 table rows directly from the markdown (not from `gen_cover.py`) and checked each with my own exact polynomial arithmetic:
  - W = g·p with gcd(g, p) = 1, and g | 60 (p = 7, 13), g | 420 (p = 17), g = 1 (p = 9);
  - ρ ≡ 1 (mod g), ρ ≡ a (mod p), 0 ≤ ρ < W;
  - all coefficients non-negative, constant terms of c₁, c₂, q, s positive;
  - the type-one identities c₁t = c₂ + s and nt + 1 = 5c₂qs, or the type-two identity ns + c₁ + c₂ = 5c₁c₂qs, as polynomial identities in k.
  - All 33 rows pass, including the two cubic ones with W = 1190.
- Coverage of residues: a = 2..6 for p = 7, 2..12 for p = 13, 2..16 for p = 17, and {4, 7} for p = 9. Complete, no row missing.
- End-to-end run of the proof as written, for every n from 2 to 835384 (three full periods) outside the class of 1: 835380 values.
  - For each I followed the case split (the nine identities of the mod-60 statement, Step 2, or the table row) and built x, y, z explicitly.
  - Each triple was tested against the defining equation 5xyz = n(yz + xz + xy) with x, y, z > 0, not against the cited lemmas.
  - 0 failures; the selected row always satisfied n mod W = ρ; all 33 rows were used.
- Boundary cases: k = 0 in every row (n = ρ) is inside that range; n = 0 and n = 1 are excluded by n ≥ 2.
- Cross-check of prose against Lean: the 33 rows agree one-for-one with the 33 type-one/type-two theorems in `Families.lean`, in docstring and in the arguments actually passed.

**The proof, step by step.**
- Step 1. If n ≢ 1 (mod 60), [[classes-mod-60]] applies within its hypotheses (n ≥ 2, n ≢ 1 mod 60). Otherwise 60 | n − 1; if 7, 13, 17, 9 all divided n − 1 too, then 278460 | n − 1, which is excluded. So a first p in the list 7, 13, 17, 9 with n ≢ 1 (mod p) exists, and n ≡ 1 modulo the earlier ones. Holds.
- Step 2. For a = 0 and n = pk with k ≥ 1:
  - (35 + 14 + 1)/70k = 5/7k;
  - (260 + 39 + 1)/780k = 5/13k;
  - (391 + 68 + 1)/1564k = 460/1564k = 5/17k, using 1564 = 4·17·23 = 92·17 and 460 = 92·5.
  - All correct. The case p = 9, a = 0 cannot occur because n ≡ 1 (mod 3). Holds.
- Step 3.
  - Remaining residues: a ∈ {2, …, p − 1} for the primes, and a ∈ {4, 7} for p = 9. Correct.
  - n ≡ 1 (mod g): from n ≡ 1 (mod 60) when g | 60; for p = 17 additionally from n ≡ 1 (mod 7), which holds because 7 precedes 17 in the list, giving n ≡ 1 (mod 420). Correct.
  - CRT with gcd(g, p) = 1 gives n ≡ ρ (mod W); with 0 ≤ ρ < W this gives n = Wk + ρ, k ≥ 0. Correct.
  - Positivity of c₁, c₂, q, s and non-negativity of t follow from the coefficient signs, which I checked. These are exactly the hypotheses of [[type-one]] (t ≥ 0 allowed) and [[type-two]], and n ≥ 2 > 0.
  - The three worked examples (p = 7, a = 2; p = 13, a = 10; p = 17, a = 13) are arithmetically right, including 1416100k³ + 1583890k² + 590170k + 73255.

Every step holds; I found no gap. The prose proof and the Lean theorem prove the same sentence for all n ≥ 2 outside the class of 1.

**Remarks that do not affect the verdict.**
- The Notes say each of the six conditions "is removed by its own short list of identities". That is loose: the rows for 7, 13 and 17 also use n ≡ 1 modulo 4, 3, 5 and, for 17, modulo 7. Only the mod-9 rows (g = 1) are unconditional. The proof itself states the dependence correctly.
- φ(278460) = 55296, so "55295 of 55296" in the Notes is consistent.
- The Stewart citation is declared unread and unused; nothing depends on it.

REASON: Every step of the proof holds — all 33 table identities, the residue coverage and the CRT bookkeeping were re-verified independently, 835380 consecutive cases gave explicit valid solutions, and the Lean theorem literally asserts the statement.
VERDICT: pass
