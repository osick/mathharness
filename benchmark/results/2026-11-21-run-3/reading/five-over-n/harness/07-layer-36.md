{"id": "layer-36", "title": "The class 1 modulo 5, outside 1 modulo 36", "rests_on_open": false, "verdict": "pass", "reason": "The covering by the four classes is a correct, exhaustive CRT case split, each class has an explicit polynomial triple verified by hand and by exact computation, and the Lean theorems literally state the proposition and the four class results.", "usd": 0.5569, "seconds": 32, "error": ""}
---
**Referee report: `blueprint/layer-36.md`**

**Statement in my words.** Every integer n ≥ 2 with n ≡ 1 (mod 5), gcd(n, 6) = 1 and n ≢ 1 (mod 36) admits positive integers x, y, z with 5xyz = n(yz + xz + xy), i.e. 5/n = 1/x + 1/y + 1/z.

**Attempts to refute.**
- Step 1 (covering): for every n in [2, 200000) satisfying the three hypotheses, I checked membership in 11 mod 15, 11 mod 20, 31 mod 45 or 16 mod 45. There were 0 failures.
- Step 2 (identities): for every n in [2, 300000) in each of the four classes, with t = ⌊n/M⌋, I evaluated the table's triple in exact integer arithmetic and tested positivity and 5xyz = n(yz + xz + xy). There were 0 failures. This range includes the non-coprime members (e.g. n = 16, 26, 56, 76) and the boundary t = 0 of each class.
- Hand checks at t = 0:
  - n = 11 (class 11 mod 15, also 11 mod 20): (3, 33, 11) gives 11/33 + 1/33 + 3/33 = 15/33 = 5/11.
  - n = 16: (5, 720, 9) gives (144 + 1 + 80)/720 = 225/720 = 5/16.
  - n = 31: x = 8, y = 248, z = 31 gives (31 + 1 + 8)/248 = 40/248 = 5/31.
- Edge of the hypotheses: the smallest n meeting them is 11, so n ≥ 2 is never tight, and every residue r satisfies 0 < r < M, so t ≥ 0 as claimed.

**Lean read-back** (`lean/FiveOverN/Layer36.lean`, imported by `FiveOverN.lean`).
- `layer_36 (n : Nat) (hn : 2 ≤ n) (h5 : n % 5 = 1) (h6 : Nat.gcd n 6 = 1) (h36 : n % 36 ≠ 1) : Solvable n` is literally the statement.
- It is not vacuous: n = 11 satisfies all the hypotheses.
- `Solvable` is the problem's definition, with positivity of x, y, z and the cleared-denominator equation over Nat. There is no subtraction or division in it, so no truncation artefact.
- `mod_15_11`, `mod_20_11`, `mod_45_31`, `mod_45_16` have exactly the form `(n) (2 ≤ n) (n % M = r) : Solvable n`, with witnesses identical to the blueprint table.
- `layer_36` reduces to these four by the same case split as Step 1.

**The proof, step by step.**
- Step 1.
  - gcd(n, 6) = 1 gives n odd and 3 ∤ n.
  - Case n ≡ 3 (mod 4): with n ≡ 1 (mod 5), CRT on coprime 4 and 5 and the witness 11 gives n ≡ 11 (mod 20). Correct.
  - Case n ≡ 2 (mod 3): likewise n ≡ 11 (mod 15). Correct.
  - Otherwise n ≡ 1 (mod 4) and n ≡ 1 (mod 3), so n ≡ 1, 4 or 7 (mod 9). The residue 1 would force 36 | n − 1, which is excluded. Residue 4 gives n ≡ 31 (mod 45), since 31 ≡ 4 (mod 9) and 31 ≡ 1 (mod 5). Residue 7 gives n ≡ 16 (mod 45), since 16 ≡ 7 (mod 9) and 16 ≡ 1 (mod 5). Correct.
  - The three cases are exhaustive (they overlap, which is harmless).
- Step 2 uses [[divisor-pair]] within its hypotheses: n, a positive, 5x = n + a, d₁ and d₂ positive divisors of nx, and a | d₁ + d₂.
  - 11 mod 15: a = 4, x = 3(t + 1), 5x = 15t + 15 = n + 4; d = 1, 3 with 3 | x; sum 4, s = 1. Holds.
  - 11 mod 20: a = 4, x = 4t + 3, 5x = 20t + 15 = n + 4; d = 1, x; sum 4(t + 1), s = t + 1. Holds.
  - 31 mod 45: a = 9, x = 9t + 8, 5x = 45t + 40 = n + 9; d = 1, x; sum 9(t + 1), s = t + 1. Holds.
  - 16 mod 45: a = 9, x = 9t + 5, 5x = 45t + 25 = n + 9; d = 1, nx; nx + 1 = 405t² + 369t + 81 = 9(45t² + 41t + 9). The expansion is correct (225 + 144 = 369), so s = 45t² + 41t + 9. Holds.
  - The y, z values in the table agree with the lemma's formulas in all four rows.
- Scope: the proof covers all n the statement quantifies over. The numerical checks are corroboration only; the argument is symbolic in t.

**Minor remarks (not gaps).**
- [[solvable]] is defined for "a positive integer n"; the statement has n ≥ 2, so this is consistent.
- The closing sentence of the Notes ("the classes of primes that remain are those with n ≡ 1 (mod 180)") lies after the statement and proof, depends on other layers, and was not refereed. Within this layer alone, the remainder among n ≡ 1 (mod 5) coprime to 6 is indeed n ≡ 1 (mod 36), i.e. n ≡ 1 (mod 180).

Every step holds; I found no counterexample and no unjustified step.

REASON: The covering by the four classes is a correct, exhaustive CRT case split, each class has an explicit polynomial triple verified by hand and by exact computation, and the Lean theorems literally state the proposition and the four class results.
VERDICT: pass
