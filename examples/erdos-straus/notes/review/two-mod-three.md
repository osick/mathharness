# Review: two-mod-three

## Lean statement, read back

`ErdosStraus.two_mod_three : ∀ (n : Nat), 2 ≤ n → n % 3 = 2 → ErdosStraus.Solvable n`

For every natural number n with n ≥ 2 and n mod 3 = 2, `Solvable n` holds. No subtraction or division
appears, so nothing truncates. The hypotheses can be met (n = 2, 5, 8, ...), so the statement is not vacuous.
`n % 3 = 2` on Nat is exactly n ≡ 2 (mod 3).

`Solvable n` is defined (shown, and also in `lean/ErdosStraus/Solvable.lean`) as: 2 ≤ n and there are
natural numbers x, y, z, all > 0, with 4xyz = n(yz + xz + xy). With x, y, z, n positive, multiplying
4/n = 1/x + 1/y + 1/z by nxyz gives exactly this equation, and conversely; so it is the definition in words
("n ≥ 2 and positive integers x, y, z, not necessarily distinct, with 4/n = 1/x + 1/y + 1/z"). Every Lean
name used is shown. The Lean statement matches the statement in words.

## Statement in my words

For every integer n ≥ 2 with n ≡ 2 (mod 3), there exist positive integers x, y, z (repetition allowed)
with 4/n = 1/x + 1/y + 1/z.

## Attempts to break it

- Smallest case n = 2 (k = 0): x = 2, y = 1, z = 2 gives 1/2 + 1 + 1/2 = 2 = 4/2. Holds; repetition and a
  denominator equal to 1 are allowed by the definition.
- n = 5 (k = 1): 1/5 + 1/2 + 1/10 = 8/10 = 4/5. Holds.
- Exact rational check with Python `fractions` of 1/n + 1/(k+1) + 1/(n(k+1)) = 4/n for every n ≡ 2 (mod 3),
  2 ≤ n < 3000: all hold. (Sanity only; the algebra below is the proof.)
- Degenerate: could k+1 be 0 or n(k+1) be 0? No, k ≥ 0 so k+1 ≥ 1, n ≥ 2. No counterexample found.

## The proof, step by step

1. n ≡ 2 (mod 3), n ≥ 2 gives n = 3k + 2 with k = (n-2)/3 a nonnegative integer. Correct.
2. Common denominator n(k+1): 1/n = (k+1)/(n(k+1)), 1/(k+1) = n/(n(k+1)), 1/(n(k+1)) = 1/(n(k+1)).
   Numerator (k+1) + n + 1 = k + 1 + 3k + 2 + 1 = 4k + 4 = 4(k+1). So the sum is 4(k+1)/(n(k+1)) = 4/n.
   Correct.
3. x = n, y = k+1, z = n(k+1) are positive integers. Correct.
4. Scope: covers every n in the statement. The Lean proof uses the same witnesses
   (3k+2, k+1, (3k+2)(k+1)) and the hypothesis 2 ≤ n for the first conjunct.

## Verdict

pass
