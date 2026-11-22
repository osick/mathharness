{"id": "residual-mod-11", "title": "An n that is 1 modulo 278460 is solvable unless its residue modulo 11 is one of 6", "rests_on_open": false, "verdict": "pass", "reason": "Every step holds — the 11k solution, the CRT reduction and the four polynomial identities check by hand and on 1818 exact cases, the cited lemmas are used within their hypotheses, and the Lean theorem states exactly the claim.", "usd": 0.6828, "seconds": 41, "error": ""}
---
**Referee report: `blueprint/residual-mod-11.md`**

**The statement, in my words.** Let n ≥ 2 with n ≡ 1 (mod 278460), where 278460 = 2²·3²·5·7·13·17. If n mod 11 is one of 0, 2, 6, 7, 8 (that is, not one of 1, 3, 4, 5, 9, 10), then there are positive integers x, y, z with 5xyz = n(yz + xz + xy). Nothing is claimed about the six excluded residues.

**Attempts to break it.**
- Factorisation: 4·9·5·7·13·17 = 278460 holds, and it is coprime to 11, so all 11 residues do occur in the class.
- Exact test: for n = 1 + 278460·j with j = 1..3999 I kept the 1818 values of n whose residue mod 11 is allowed. For each I built x, y, z from the proof's recipe and checked 5xyz = n(yz+xz+xy) and 5/n = 1/x+1/y+1/z in exact rational arithmetic. All 1818 pass.
- Boundary: n = 1 satisfies the congruence but is excluded by n ≥ 2 (and has residue 1 anyway). The smallest k in each family is k ≥ 0, where every constant term of c₁, c₂, q, s is positive (rows at k = 0: (1, 22, 1, 269, 247), (3, 22, 1, 9, 5), (1, 2, 3, –, 3), (3, 1, 3, –, 1)).
- Table side conditions, checked by hand and by program: W = 11g; g ∈ {4, 10} divides 278460; ρ < W; ρ ≡ 1 (mod g); ρ ≡ a (mod 11). The four residues are 101 = (1 mod 10, 2 mod 11), 61 = (1 mod 10, 6 mod 11), 29 = (1 mod 4, 7 mod 11), 41 = (1 mod 4, 8 mod 11).

**The proof, step by step.**
1. Case a = 0: n = 11k with k ≥ 1, and (x, y, z) = (3k, 9k, 99k). 5·3·9·99 = 13365 and 11·(891 + 297 + 27) = 11·1215 = 13365. Holds.
2. Case a ≠ 0, reduction to n ≡ ρ (mod W): g | 278460 gives n ≡ 1 ≡ ρ (mod g); n ≡ a ≡ ρ (mod 11); gcd(g, 11) = 1, so CRT gives n ≡ ρ (mod 11g). With 0 ≤ ρ < W, n = Wk + ρ with k ≥ 0. Holds.
3. Polynomial identities, expanded by hand:
   - a = 2, type one: (k+1)·269 = 22 + (269k+247); (110k+101)·269 + 1 = 29590k + 27170 = 5·22·(269k+247). Holds.
   - a = 6, type one: (k+3)·9 = 9k+27 = 22 + (9k+5); (110k+61)·9 + 1 = 990k + 550 = 5·22·(9k+5). Holds.
   - a = 7, type two: (44k+29)·3 + 1 + (3k+2) = 135k + 90 = 5·1·(3k+2)·3·3. Holds.
   - a = 8, type two: (44k+41) + 3 + (k+1) = 45k + 45 = 5·3·(k+1)·3·1. Holds.
4. Hypotheses of the cited lemmas: [[type-one]] needs n, c₁, c₂, q, s positive, t ≥ 0 and the two equations; [[type-two]] needs positivity and the one equation. All are supplied, so the citations are within their hypotheses.
5. Exhaustiveness: the residues 0..10 minus {1, 3, 4, 5, 9, 10} are {0, 2, 6, 7, 8}; the proof covers 0 and the table has rows 2, 6, 7, 8. Complete.

**Lean read-back.** `FiveOverN.solvable_of_mod_278460_one_of_mod_11 (n) (hn : 2 ≤ n) (h : n % 278460 = 1) (e1 … e10 : n % 11 ≠ 1, 3, 4, 5, 9, 10) : Solvable n`.
- This is literally the statement, with `Solvable` the unmodified definition from `Solvable.lean`.
- It is not vacuous: for example n = 278461·… any j with allowed residue satisfies the hypotheses, as the 1818 tested values show.
- It reduces to `solvable_of_mod_11`, which uses only n % 4 = 1 and n % 5 = 1, matching the blueprint's note.
- The `fam_W_ρ` theorems pass the same parameters as the table to `solvable_type_one` / `solvable_type_two`, whose Lean signatures match the cited blueprint lemmas.
- The helper lemmas `dvd_add_of_mod` and `mod_eq_of_dvd_add` say what their use requires (9 + 101 = 110, 49 + 61 = 110, 15 + 29 = 44, 3 + 41 = 44).
- I did not rebuild the project; that it builds without `sorry` is taken as given. A grep shows no `sorry`, `axiom` or `native_decide` in this file.

**Remarks (not gaps).**
- In the a = 2 Lean branch, mod 4 enters via `Nat.lcm 2 5` (only n odd is used). That is consistent with g = 10 in the table.
- The Notes sentence about the six remaining residues is correctly flagged as a report on one search, not a claim; it is outside the statement.

REASON: Every step holds — the 11k solution, the CRT reduction and the four polynomial identities check by hand and on 1818 exact cases, the cited lemmas are used within their hypotheses, and the Lean theorem states exactly the claim.
VERDICT: pass
