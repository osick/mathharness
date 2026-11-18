# Review of `reduction`: only the residue class 1 modulo 24 is left

## Statement in my words

For every integer n >= 2 with n not congruent to 1 modulo 24, there are positive integers x, y, z, which may be equal, with 4/n = 1/x + 1/y + 1/z.

## Lean statement, read back

`ErdosStraus.reduction : ∀ (n : Nat), 2 ≤ n → n % 24 ≠ 1 → ErdosStraus.Solvable n`

In plain words: for every natural number n, if 2 ≤ n and the remainder of n divided by 24 is not 1, then `Solvable n` holds. The statement has no truncated subtraction and no division. `n % 24 ≠ 1` means exactly n ≢ 1 (mod 24). It is not vacuous, since the hypotheses hold for n = 2, 3, 4, and so on.

`Solvable n` unfolds to `2 ≤ n ∧ ∃ x y z, 0 < x ∧ 0 < y ∧ 0 < z ∧ 4*x*y*z = n*(y*z + x*z + x*y)`. Over the positive naturals the equation is 4/n = 1/x + 1/y + 1/z with both sides multiplied by n·x·y·z, which is nonzero. So this is the same as the definition `solvable` in words: n ≥ 2 and there are positive x, y, z, not necessarily distinct. The Lean statement agrees exactly with the statement in words. A grep of `lean/` finds no `sorry` and no `axiom`.

## Attempts to break it

1. **Brute-force search.** For every n in 2..399 with n % 24 ≠ 1, I searched for x ≤ y and z with 4/n − 1/x − 1/y a unit fraction. Every such n has a representation. No counterexample.
2. **Boundary cases for each lemma's lower bound.**
   - n = 2 is even, so `even` applies (n ≥ 2).
   - n = 3 falls under Case 2, which uses `multiples` with k = 1 and n = 3 ≥ 2. `three-mod-four` gives n = 3 itself, since 3 ≥ 3 and 3 ≡ 3 (mod 4).
   - Case 4 with n ≡ 3 (mod 4) and n ≡ 1 (mod 3) has smallest n = 7 ≥ 3.
   - n ≡ 5 (mod 8) gives n ≥ 5, which matches the lower bound of `five-mod-eight`.

   No lemma is used outside its bounds.
3. **Coverage of residues.** I enumerated n mod 24 by hand.
   - Even residues are covered by Case 1.
   - Odd multiples of 3 (3, 9, 15, 21) are covered by Case 2.
   - Residues ≡ 2 (mod 3) (5, 11, 17, 23) are covered by Case 3.
   - The remaining odd residues ≡ 1 (mod 3) are 1, 7, 13 and 19. Residues 7 and 19 are ≡ 3 (mod 4), residue 13 is ≡ 5 (mod 8), and residue 1 is excluded.

   Every residue is covered.

## The proof, step by step

- **Case 1.** If n is even and n ≥ 2, `even` applies as stated. Correct.
- **Case 2.** If 3 | n and n ≥ 2, then n = 3k with k ≥ 1. The integer 3 is solvable by `three-mod-four` (3 ≥ 3 and 3 ≡ 3 mod 4). Then `multiples` with base 3 ≥ 2 and k ≥ 1 gives that n is solvable. Correct.
- **Case 3.** If n ≡ 2 (mod 3) and n ≥ 2, `two-mod-three` applies. Correct.
- **Case 4.** Here n is odd and n ≡ 1 (mod 3). Odd residues mod 8 are 1, 3, 5 and 7. Residues 3 and 7 mod 8 are ≡ 3 (mod 4), and n ≥ 7 in that case, so `three-mod-four` applies. Residue 5 mod 8 gives n ≥ 5, so `five-mod-eight` applies. Residue 1 mod 8 together with 1 mod 3 gives n ≡ 1 (mod 24) by CRT, since gcd(8, 3) = 1, and this case is excluded. Correct.
- **Exhaustiveness.** The cases are not disjoint, but they need not be. They are exhaustive: if n is not even and not divisible by 3, then n ≡ 1 or 2 (mod 3). Correct.

Typo-level remark: none.

## Verdict

pass. Every case uses its lemma within that lemma's hypotheses, the case split is exhaustive, and the Lean statement matches the words.
