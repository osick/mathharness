# Review of `even` (Every even integer is solvable)

## Statement in my words
For every integer n with n >= 2 and n even, there exist positive integers x, y, z (not necessarily distinct) with 4/n = 1/x + 1/y + 1/z.

## Lean statement, read back
`ErdosStraus.even : ∀ n : Nat, 2 ≤ n → n % 2 = 0 → Solvable n`, where `Solvable n` unfolds to
`2 ≤ n ∧ ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 4*x*y*z = n*(y*z + x*z + x*y)`.
In words: every natural n >= 2 with n divisible by 2 satisfies n >= 2 and has positive naturals x, y, z with 4xyz = n(yz+xz+xy).
No subtraction or division appears, so no truncation issues; the hypotheses are satisfiable (n = 2), so it is not vacuous.
Since x, y, z, n are positive, 4xyz = n(yz+xz+xy) is equivalent to 4/n = 1/x+1/y+1/z (divide both sides by nxyz). So the Lean
definition matches the word definition of [[solvable]] exactly, and the Lean theorem matches the statement in words.
The Lean source (lean/ErdosStraus/Elementary.lean, line 17) uses the witnesses x = m, y = z = 2m with n = 2m; no `sorry`.

## Attempts to break it
1. Smallest case n = 2 (m = 1): 4/2 = 2 = 1/1 + 1/2 + 1/2. Holds.
2. Degenerate case: could m be 0? No: n >= 2 forces m >= 1, so all denominators are positive. Holds.
3. Exact rational check by script for all even n in [2, 198]: both 4/n = 1/m + 2/(2m) and the cleared-denominator
   identity 4*m*(2m)*(2m) = n*(4m^2+2m^2+2m^2) hold. No counterexample.
4. General algebraic check of the cleared form: LHS = 16 m^3, RHS = 2m * 8m^2 = 16 m^3. Identity for all m.

## The proof, step by step
- n = 2m with m >= 1: from n even and n >= 2. Correct.
- 4/n = 2/m: correct.
- 2/m = 1/m + 1/(2m) + 1/(2m), since 1/(2m) + 1/(2m) = 1/m: correct.
- m, 2m, 2m are positive integers since m >= 1: correct.
Uses only the definition of solvable, within its hypotheses (n >= 2). Scope: all even n >= 2, as stated.

## Verdict
pass
