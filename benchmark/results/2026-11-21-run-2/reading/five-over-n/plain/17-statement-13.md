{"id": "Statement 13", "title": "All n solvable except six classes modulo 32022900", "rests_on_open": null, "verdict": "pass", "reason": "The Lean theorem `solvable_or_open` literally asserts the statement with a faithful, non-degenerate `Solvable`, and an independent sieve of the 69 classes, CRT check of the six residues, exact checks of the table identities and exhaustive search for n ≤ 4000 all agree with it.", "usd": 1.814, "seconds": 160, "error": ""}
---
**Referee report — Statement 13 (result modulo 5L = 32 022 900)**

**The statement in my words.** With L₅ = 32 022 900 = 2²·3²·5²·7·13·17·23, every integer n ≥ 2 either has positive integers x, y, z with 5/n = 1/x + 1/y + 1/z, or n mod L₅ is one of 1, 5569201, 6404581, 24226021, 25618321, 31187521. Equivalently, an unsolvable n ≥ 2 has n ≡ 1 (mod 278460) and (n mod 23, n mod 25) ∈ {(1,1), (4,1), (1,6), (6,21), (1,21), (4,21)}. The statement does not claim the six classes are unsolvable.

**Reading the Lean theorem back.** `FiveOverN.solvable_or_open` in `lean/FiveOverN/Cover.lean` literally says `(n : Nat) (hn : 2 ≤ n) : Solvable n ∨ n % 32022900 = 1 ∨ … ∨ n % 32022900 = 31187521`, with the same six residues as the write-up.
- `Solvable` is the given definition (x, y, z > 0 and 5xyz = n(yz + xz + xy)), which is the cleared-denominator form of the equation and uses no truncated subtraction.
- It is not vacuous: the only hypothesis is 2 ≤ n, and `Solvable 1` is false (the right side is at most 3xyz), so the predicate is not degenerate.
- Nothing can change the meaning of `%`, numerals or `Solvable`: the Lean sources contain no `instance`, `notation`, `macro`, `axiom`, `attribute`, `set_option` or `sorry`, and the only `def` is `Solvable`.
- `Cover.lean` is imported by `FiveOverN.lean`.
- I did not rebuild the project; that it builds with standard axioms is taken as given.

**Attempts to break it.**
- **Exhaustive search.** For every n from 1 to 4000 I searched all x in (n/5, 3n/5] and all divisors of (nx)² for a solution, independently of the write-up's identities. The only unsolvable n is 1. This is consistent: the smallest n ≥ 2 the statement leaves open is 5569201.
- **Independent sieve.** I extracted all `mod_M_r` theorems from the Lean sources. There are 69 (57 + 6 + 1 + 5), all of the exact required form, with lcm of moduli 32 022 900. Sieving the 69 classes over all residues modulo L₅ leaves exactly [1, 5569201, 6404581, 24226021, 25618321, 31187521].
- **The "equivalently" clause.** The six residues map to (n mod 278460, n mod 23, n mod 25) = (1,1,1), (1,4,1), (1,1,6), (1,6,21), (1,1,21), (1,4,21), in the stated order. Since lcm(278460, 23, 25) = L₅, the two formulations coincide by the Chinese remainder theorem.
- **Counts.** φ(L₅) = 6 082 560 and all six residues are coprime to L₅, so 32022894/32022900 and 6082554/6082560 are right.
- **Table identities.** Rows 1, 2, 3 and 5 were checked in exact rational arithmetic for q = 0..1999: both side conditions of Statement 1 or 2 hold and the three unit fractions sum to 5/n.

**The proof, step by step.**
1. **Five new classes.** Each row is a class of a Statement 4 family, checked by hand:
   - Ib (1,5,14,9): 14·9 = 126 = 1 + 5·25, and −14 ≡ 11 (mod 25).
   - Ib (1,5,9,14): −9 ≡ 16 (mod 25).
   - IIb (1,10,69): modulus 5·10·69 = 3450, and −69 − 500 ≡ 2881.
   - Ic (w,h,c,X₀) = (1,5,1449,877): modulus 36225, 25·877 − 1449 = 20476, and 1 + 5·877² = 1449·2654.
   - Ic (1,35,69,43): modulus 12075, 175·43 − 69 = 7456, and 1 + 5·43² = 9246 = 69·134.
2. **The fifth row's algebra.** With X = 69q + 43: 175X − 69 = 12075q + 7456; (1 + 5X²)/69 = 345q² + 430q + 134; Y = 35k − X = 12075q² + 14981q + 4647; and nk + 1 = 175Xk − (1 + 5X²) + 1 = 5X(35k − X) = 5XY. All correct.
3. **The "contains" column.**
   - 2881 ≡ 1 (mod 6), 6 (mod 25), 6 (mod 23).
   - 20476 ≡ 1 (mod 1575), 6 (mod 23), and 63 divides 278460.
   - 7456 ≡ 1 (mod 21), 6 (mod 25), 4 (mod 23).
   - So of the 15 lifts of the three classes of Statement 5, nine are covered: residues 11 and 16 mod 25 in all three, plus (6,6), (6,1) and (4,6). The six left are the ones listed.
4. **The covering.** This is exactly the Lean theorem. The description of its proof is accurate: 12 case splits, 73 leaves each quoting one `mod_M_r`, 6 open leaves, and all 69 results used. Each of the first eight splits keeps only the class of 1, giving n ≡ 1 (mod 278460); the three classes modulo 6404580 that go on to be lifted are 1, 5012281 and 5569201.
5. **Cited statements.** Statements 1, 2, 4, 5, 8 and 12 are used within their hypotheses. In `typeI` and `typeII` positivity of the parameters is derived inside Lean from hn and the two equations, so no hidden hypothesis is needed.

Every step holds; I found no gap.

**Remarks that do not affect the verdict.**
- "This is Stewart's theorem" is an attribution with no source in the folder, but nothing rests on it: the Lean tree proves the modulus-278460 fact itself.
- The paragraphs after ∎ ("Why exactly these six stay open", "About the size of the modulus") are labelled as computer-assisted or judgement. They are not part of the statement and I did not referee them.

REASON: The Lean theorem `solvable_or_open` literally asserts the statement with a faithful, non-degenerate `Solvable`, and an independent sieve of the 69 classes, CRT check of the six residues, exact checks of the table identities and exhaustive search for n ≤ 4000 all agree with it.
VERDICT: pass
