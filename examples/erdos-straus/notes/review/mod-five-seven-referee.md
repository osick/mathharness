# Review: mod-five-seven

## Statement in my words
For every integer n >= 2 with n ≡ 1 (mod 24): if n mod 5 is 2 or 3, or n mod 7 is 3, 5 or 6, then there exist
positive integers x, y, z with 4/n = 1/x + 1/y + 1/z (n is solvable).

## Lean statement, read back
`∀ n : Nat, 2 ≤ n → n % 24 = 1 → (n%5=2 ∨ n%5=3 ∨ n%7=3 ∨ n%7=5 ∨ n%7=6) → Solvable n`, where
`Solvable n := 2 ≤ n ∧ ∃ x y z : Nat, 0<x ∧ 0<y ∧ 0<z ∧ 4*x*y*z = n*(y*z + x*z + x*y)`.
Natural numbers; no subtraction or division, so no truncation issues. The hypotheses can all hold (n = 73,
n = 145, ...), so the statement is not vacuous. For positive x, y, z, n the cleared equation
4xyz = n(yz+xz+xy) is equivalent to 4/n = 1/x+1/y+1/z (divide by nxyz). This matches the definition of
"solvable" in words and the statement in words exactly. A grep over `lean/` finds no `sorry` or `axiom`; the
theorem is in `lean/ErdosStraus/ModFiveSeven.lean`.

## Attempts to break it
- Computation: for every n ≡ 1 (mod 24) with 25 <= n < 200000, in every case that applies, I built the
  proof's triple and checked that it is positive and that 1/x+1/y+1/z = 4/n, in exact rational arithmetic.
  0 failures. This checks the formulas; it does not prove the statement.
- Smallest and boundary cases: n = 73 (≡ 3 mod 5, ≡ 3 mod 7): 1/20+1/730+1/292 = 4/73 and
  1/146+1/21+1/3066 = 4/73. n = 145 (≡ 5 mod 7, k = 0): 1/42+1/3045+1/290 = 4/145. With k = 0 every
  denominator is still positive (2k+1 >= 1, k+1 >= 1).
- CRT residues: 33 ≡ 1 mod 8 and ≡ 3 mod 5, so n ≡ 33 mod 40. 145 ≡ 1 mod 24 and ≡ 5 mod 7, so n ≡ 145
  mod 168. 7 ≡ 1 mod 3 and ≡ 2 mod 5, so n ≡ 7 mod 15. All three are correct and unique by CRT. In each case
  the least admissible n is the residue itself, so k >= 0. No counterexample.

## The proof, step by step
1. n ≡ 1 mod 24 gives n ≡ 1 mod 8, n ≡ 1 mod 3, and n >= 25 (since n >= 2). Correct.
2. Case n ≡ 3 mod 5: n = 40k+33, so n+7 = 40(k+1). Over 10n(k+1) the numerators are n, 2, 5; they sum to
   n+7 = 40(k+1), and 40(k+1)/(10n(k+1)) = 4/n. Correct.
3. Case n ≡ 2 mod 5: n = 15k+7. Over 4n(2k+1) the numerators are 2k+1, 2n, 1; they sum to
   32k+16 = 16(2k+1), giving 16/(4n) = 4/n. Correct.
4. Case n ≡ 3 mod 7: n = 7k+3. Over 2n(2k+1) the numerators are 2k+1, 2n, 1; they sum to 16k+8 = 8(2k+1),
   giving 8/(2n) = 4/n. Correct.
5. Case n ≡ 6 mod 7: n = 7k+6. Over 2n(k+1) the numerators are k+1, n, 1; they sum to 8k+8, giving
   8/(2n) = 4/n. Correct.
6. Case n ≡ 5 mod 7: n = 168k+145, so n+23 = 168(k+1). Over 42n(k+1) the numerators are n, 2, 21; they sum
   to 168(k+1), and 168/42 = 4, giving 4/n. Correct.
7. Every denominator is a product of positive integers. Scope: the five cases cover exactly the
   disjunction in the hypothesis, for all n. The proof uses only the definition of "solvable".

## Verdict
pass
