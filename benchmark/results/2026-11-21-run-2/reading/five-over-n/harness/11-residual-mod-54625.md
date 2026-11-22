{"id": "residual-mod-54625", "title": "An n that is 1 modulo 278460 is solvable unless it lies in one of 35 classes modulo 54625", "rests_on_open": false, "verdict": "pass", "reason": "The Lean theorem states exactly the written statement, and an independent exact recomputation of all 24 rows, all 215 served cells and the 35 open classes confirms every step of the written proof.", "usd": 1.1422, "seconds": 79, "error": ""}
---
**Referee report: `blueprint/residual-mod-54625.md`**

**Statement in my words.** Let n ≥ 2 with n ≡ 1 (mod 278460). If n mod 54625 (54625 = 19·23·125) is not one of 35 listed residues, then there are positive x, y, z with 5xyz = n(yz + xz + xy). The hypotheses fix n modulo 278460·437·25 = 3042175500, since 5 divides both moduli.

**Lean read-back.** `FiveOverN.solvable_of_mod_278460_one_of_mod_54625` (`lean/FiveOverN/Residual125.lean:1380`) takes `n : Nat`, `2 ≤ n`, `n % 278460 = 1` and 35 hypotheses `n % 54625 ≠ R`, and concludes `Solvable n`.
- The 35 values of R are exactly the 35 numbers of the statement; I compared them as sets.
- It is not vacuous: 250 − 35 = 215 classes modulo 3042175500 satisfy the hypotheses inside the ten hard classes modulo 437, plus all classes outside them.
- `Solvable` is the definition from PROBLEM.md, so the Lean theorem says what the prose says. I did not rebuild the project; that it builds is given.

**Attempts to break it** (plain Python, exact integers, tables parsed from the file itself):
1. The list has 35 distinct numbers. Recomputing by CRT the residue modulo 54625 of every "open" cell of Table 2 gives exactly the set in the statement.
2. The ten residues modulo 437 map to exactly the ten pairs (a, b) of Step 1.
3. Table 1, all 24 rows:
   - the factorisation equals W, with only 2², 3², 5³ and first powers of 7, 13, 17, 19, 23 at most, and 0 ≤ ρ < W;
   - no minus sign appears in any polynomial, the constant terms of c₁, c₂, q, s are positive, and that of t is ≥ 0;
   - c₁t = c₂ + s and nt + 1 = 5c₂qs hold at k = 0..39, which settles identities of degree ≤ 3;
   - the resulting triple x = c₁c₂q, y = s·n·c₂q, z = s·c₁q satisfies 5xyz = n(yz + xz + xy) with all three positive, checked directly without going through [[type-one]].
4. Table 2, all 215 non-open cells:
   - W = g·g₅·g₂₃·g₁₉, ρ ≡ 1 (mod g), ρ ≡ r (mod g₅), and ρ ≡ a (mod 23), ρ ≡ b (mod 19) when those primes divide W;
   - independently, I took the least n ≡ 1 (mod 278460) with the cell's residue modulo 54625 and confirmed n ≡ ρ (mod W) for the named row. Since W divides 3042175500, this covers the whole class.
   - Lines r run through 1, 6, …, 121, all 25 values allowed by n ≡ 1 (mod 5).
5. Boundary cases: k = 0 is covered by the positive constant terms; n = 1 is excluded by n ≥ 2 and lies in the excluded class 1 anyway; t = 0 never occurs and is allowed by [[type-one]] regardless.

Nothing failed. My first run flagged cells with g = 1, but that was my own script reading "ρ ≡ 1 (mod 1)" as ρ % 1 == 1; corrected, every cell passes.

I did not separately re-check the R column of Table 3 or the three worked examples; both are redundant given checks 1, 3 and 4.

**The proof, step by step.**
- *Step 1.* If n mod 437 is not one of the ten numbers, [[residual-mod-437]] applies; its hypotheses (n ≥ 2, n ≡ 1 mod 278460, residue not among the ten) are exactly those in hand. Otherwise (a, b) is one of ten pairs. Holds.
- *Step 2.* CRT for the coprime moduli 437 and 125 identifies the 35 excluded residues with the open cells, so the cell of n names a row. Holds (check 1); the claim r ∈ {1, 6, …, 121} is correct.
- *Step 3.* The four moduli g, g₅, g₂₃, g₁₉ are pairwise coprime with product W; g divides 278460/5, so n ≡ 1 (mod g), and the other three congruences come from r, a, b. Hence n ≡ ρ (mod W) and n = Wk + ρ with k ≥ 0, because 0 ≤ ρ < W. Positivity and the two identities then give the hypotheses of [[type-one]] (n, c₁, c₂, q, s positive, t ≥ 0). Holds (checks 3, 4).

One point of wording: g is defined as gcd(W, 4·9·7·13·17), without the factor 5, and "g divides 278460" is used only for n ≡ 1 (mod g). This is correct, since 5 is handled separately by g₅.

The Notes (density counts, the Palamà comparison, the remark on the search) are not part of the statement and were not refereed.

REASON: The Lean theorem states exactly the written statement, and an independent exact recomputation of all 24 rows, all 215 served cells and the 35 open classes confirms every step of the written proof.
VERDICT: pass
