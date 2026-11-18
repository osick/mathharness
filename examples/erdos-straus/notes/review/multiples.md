# Review of multiples: a multiple of a solvable integer is solvable

## Lean statement, read back

ErdosStraus.multiples : forall (n k : Nat), Solvable n -> 1 <= k -> Solvable (k * n).
In words: for all natural numbers n, k, if n is solvable and k >= 1, then k*n is solvable.
Solvable n unfolds (by Solvable.eq_1) to: 2 <= n and there exist naturals x, y, z, each > 0, with
4*x*y*z = n*(y*z + x*z + x*y). Everything here is a multiplication or an addition on Nat, so there is no
truncated subtraction and no division. The clause 2 <= n rules out n = 0 and n = 1.
Can it hold vacuously? No. Solvable has instances, for example n = 2 with x = 1, y = 2, z = 2:
4*1*2*2 = 16 = 2*(4+2+2). And the hypothesis 1 <= k is not empty.
Comparison with the definition in words: if n, x, y, z > 0, then 4/n = 1/x + 1/y + 1/z is equivalent to
4xyz = n(yz + xz + xy). To see this, multiply both sides by nxyz, which is nonzero. The clause 2 <= n
matches "an integer n >= 2". So the Lean statement says the same thing as the lemma in words.
I found no sorry or axiom in lean/ (I grepped for both). The theorem is at
lean/ErdosStraus/Elementary.lean:43.

## Statement in my words

For every integer n >= 2 such that 4/n = 1/x + 1/y + 1/z has a solution in positive integers x, y, z, and
for every integer k >= 1, the integer kn (which is >= 2) also has such a representation.

## Attempts to break it

- k = 1, the degenerate case: the conclusion is the hypothesis, so it holds trivially.
- n = 2, k = 3: 4/2 = 1/1 + 1/2 + 1/2. Scaling the denominators by 3 gives 1/3 + 1/6 + 1/6 = 2/3 = 4/6.
  Correct.
- The cleared-denominator form, for general k: 4(kx)(ky)(kz) = k^3 * 4xyz = k^3 * n(yz+xz+xy)
  = (kn)*((ky)(kz) + (kx)(kz) + (kx)(ky)). The identity holds for all k, so no counterexample can exist.
- The boundary kn >= 2: since k >= 1 and n >= 2, we get kn >= 2. k = 0 would fail, but k = 0 is excluded by
  the hypothesis.

## The proof, step by step

1. The step "Let 4/n = 1/x+1/y+1/z" is the definition of solvable. Fine.
2. "Dividing by k" gives 4/(kn) = 1/(kx) + 1/(ky) + 1/(kz). Valid because k != 0.
3. kx, ky, kz are positive integers because k >= 1 and x, y, z >= 1. Fine.
4. kn >= n >= 2 because k >= 1. So kn meets the n >= 2 requirement of the definition. Fine.
The proof covers the full statement, for all n and k. Lean independently certifies the same statement.

## Verdict

pass
