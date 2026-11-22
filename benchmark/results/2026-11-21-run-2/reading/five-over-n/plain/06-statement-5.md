{"id": "Statement 5", "title": "All n solvable except three classes modulo 6404580", "rests_on_open": null, "verdict": "pass", "reason": "The 64 Lean theorems say literally what the write-up claims, all their moduli divide L, and an independent exhaustive sieve mod L leaves exactly the residues 1, 5012281 and 5569201 uncovered, so every step of the proof holds.", "usd": 1.5337, "seconds": 124, "error": ""}
---
# Referee report: Statement 5 (`result.md`, line 210)

## The statement in my words

Let L = 6404580 = 2²·3²·5·7·13·17·23. Every integer n ≥ 2 whose residue mod L is not 1, 5012281 or 5569201 has positive integers x, y, z with 5/n = 1/x + 1/y + 1/z. Equivalently, a non-solvable n ≥ 2 must satisfy n ≡ 1 (mod 278460) and n mod 23 ∈ {1, 6, 4}. As a corollary, every n ≥ 2 with n ≢ 1 (mod 278460) is solvable. The statement does not claim the three excluded classes are unsolvable.

## Attempts to break it

- **Direct search, small n.** For every n in 2..6000 I searched for a solution independently of the write-up's identities (for each x, write 5/n − 1/x = a/b in lowest terms and look for a divisor d of b² with d ≡ −b mod a). Every n has one, so there is no small counterexample.
- **Boundary n = 2..11.** n = 2..10 are multiples of 2, 3, 5 or 7; n = 11 falls in `mod_4_3` and `mod_15_11`. None of the 64 classes contains 1, and every r satisfies 0 ≤ r < M, so no theorem is vacuous or bitten by the `2 ≤ n` hypothesis.
- **The exclusions.** 5012281 ≡ 1 (mod 278460) and ≡ 6 (mod 23); 5569201 ≡ 1 (mod 278460) and ≡ 4 (mod 23). All three residues are coprime to L, and the order "1, 6, 4" matches the order of the classes. For the record, 5012281, 5569201, 6404581 and 12809161 are each solvable by direct search, which is consistent with the statement.
- **Table against identities.** For each of the 57 table rows and q = 0..399 I checked exactly that the five parameters are ≥ 1, that the two equations of Statement 1 or 2 hold, and that the resulting triple gives 5/n. No failures. The seven prime solutions (5/2, 5/3, 5/5, 5/7, 5/13, 5/17, 5/23) are also correct.

## Reading the Lean back

- `Solvable n` is ∃ x y z : Nat, all positive, with 5xyz = n(yz + xz + xy). For positive integers this is exactly 5/n = 1/x + 1/y + 1/z, the notion in PROBLEM.md.
- I parsed every theorem in `Results.lean` (1), `Primes.lean` (6) and `Gen000.lean` (57). All 64 have literally the form `theorem mod_M_r (n : Nat) (hn : 2 ≤ n) (h : n % M = r) : Solvable n`, with the M and r in the statement equal to those in the name.
- The 57 pairs (M, r) in `Gen000.lean` are exactly the 57 rows of the table; with the 7 prime classes this gives the "64 theorems" of the text.
- The three files contain no `sorry`, `axiom`, `native_decide`, notation or instance declarations, and no second definition of `Solvable`. All three are imported by `FiveOverN.lean`.
- That Lean accepts these theorems I took as given; I did not rebuild the project.

## The proof, step by step

1. **The 64 classes are solvable for n ≥ 2.** This is the Lean theorems, read as above. It holds.
2. **Reduction to residues mod L.** The 27 distinct moduli are 2, 3, 4, 5, 7, 9, 13, 14, 15, 17, 23, 34, 35, 39, 65, 69, 85, 115, 119, 130, 170, 255, 299, 510, 690, 1190, 1449. I checked that each divides L, so n mod M is determined by n mod L and a sieve over the L residues decides the matter for all n ≥ 2. The write-up does not say "all M divide L" in words, but it is true and a one-line check.
3. **The sieve.** The write-up asserts this as a finite check and it is not itself a Lean theorem. I reproduced it independently, taking M and r from the Lean statements and not from the table. Exactly 6404577 of 6404580 residues are covered, and the uncovered ones are exactly 1, 5012281 and 5569201. Among the φ(L) = 1216512 residues coprime to L, 1216509 are covered. Both counts match the write-up.
4. **The "equivalently" form.** By the Chinese remainder theorem (278460·23 = L, gcd = 1), the three residues are exactly the classes n ≡ 1 (mod 278460) with n mod 23 ∈ {1, 6, 4}. It holds.
5. **The corollary.** Any n ≢ 1 (mod 278460) lies outside all three classes, so it is solvable. It holds.
6. **The cross-reference to Statement 13.** The six residues mod 5L listed there reduce mod L to {1, 5012281, 5569201}, as the parenthesis says. This is a second route and the proof does not need it.

Every step holds. I could not break the statement.

## Remarks that do not affect the verdict

- The attribution "B. M. Stewart, 1964" has no source in the folder. It is hedged ("attributed to") and nothing in the proof depends on it.
- The covering step is a computation in the write-up, not a Lean theorem for the modulus L. It is exhaustive (all L residues, all moduli dividing L) and reproducible, so I accept it as proof.

REASON: The 64 Lean theorems say literally what the write-up claims, all their moduli divide L, and an independent exhaustive sieve mod L leaves exactly the residues 1, 5012281 and 5569201 uncovered, so every step of the proof holds.
VERDICT: pass
