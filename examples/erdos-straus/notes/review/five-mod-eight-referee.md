# Review: five-mod-eight

## Statement in my words
For every integer n with n >= 5 and n = 5 (mod 8), there exist positive integers x, y, z (not necessarily
distinct) with 4/n = 1/x + 1/y + 1/z. Since n >= 2 holds automatically, n is solvable in the sense of the
definition. The hypothesis n >= 5 is redundant for naturals with n % 8 = 5, because the smallest one is 5.

## Lean statement, read back
`ErdosStraus.five_mod_eight : ∀ n : Nat, 5 ≤ n → n % 8 = 5 → Solvable n`, where
`Solvable n := 2 ≤ n ∧ ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 4*x*y*z = n*(y*z + x*z + x*y)`
(definition shown in lean/ErdosStraus/Solvable.lean).
In plain words: every natural n >= 5 with remainder 5 mod 8 satisfies n >= 2, and there are positive naturals
x, y, z with 4xyz = n(yz + xz + xy). No subtraction or division occurs, so truncation and division by zero
cannot arise. The hypotheses can be satisfied (n = 5, 13, ...), so the statement is not vacuous. When x, y, z
and n are all positive, the cleared equation is equivalent to 4/n = 1/x + 1/y + 1/z (divide both sides by
nxyz). The Lean statement therefore says exactly what the statement in words says, under the definition in
words. The Lean proof (lean/ErdosStraus/Elementary.lean) uses the same witnesses as the written proof:
2(k+1), n(k+1) and 2n(k+1).

## Attempts to break it
- Smallest case, n = 5 (k = 0): the witnesses are 2, 5, 10, and 1/2 + 1/5 + 1/10 = (5+2+1)/10 = 4/5. Holds.
- n = 13 (k = 1): the witnesses are 4, 26, 52, and (13+2+1)/52 = 16/52 = 4/13. Holds.
- A script with exact rationals checked, for k = 0..1999, both the identity
  4/n = 1/(2(k+1)) + 1/(n(k+1)) + 1/(2n(k+1)) and the cleared integer equation from the Lean definition.
  Every case passes.
- Degenerate witnesses: each denominator is a product of positive factors (k+1 >= 1, n >= 5), so none is 0.
I found no counterexample.

## The proof, step by step
1. n = 8k+5 with k >= 0, because n % 8 = 5. Correct.
2. 8(k+1) - n = 8k + 8 - 8k - 5 = 3. Correct.
3. 4/n - 1/(2(k+1)) = (8(k+1) - n)/(2n(k+1)): over the common denominator 2n(k+1) the numerator is
   4*2(k+1) - n. Correct.
4. 3/(2n(k+1)) = 2/(2n(k+1)) + 1/(2n(k+1)) = 1/(n(k+1)) + 1/(2n(k+1)). Correct.
5. Rearranging gives the representation, and all denominators are positive integers. n >= 2 holds because
   n >= 5. Correct.
Scope: the argument is one identity in k that covers every n in the class. It is not a bounded search.

## Verdict
pass
