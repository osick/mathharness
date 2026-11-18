## Statement in my words

For every integer n with n >= 3 and n ≡ 3 (mod 4), there exist positive integers x, y, z (not necessarily
distinct) with 4/n = 1/x + 1/y + 1/z. (Since n >= 3 >= 2, n is in the domain of the definition "solvable".)

## Attempts to break it

- Smallest case n = 3 (k = 0): the formula gives x = y = 2, z = 3, and 1/2 + 1/2 + 1/3 = 4/3. Holds.
- n = 7 (k = 1): x = y = 4, z = 14: 1/4 + 1/4 + 1/14 = 7/14 + 1/14 = 8/14 = 4/7. Holds.
- Degenerate cases: the hypothesis n ≡ 3 (mod 4) excludes n = 0, 1, 2, so no degenerate n is in scope;
  denominators 2(k+1) >= 2 and n(k+1) >= 3 are positive for all k >= 0.
- Computation: for every n ≡ 3 (mod 4), 3 <= n < 100000, checked with exact rationals that
  2/(2(k+1)) + 1/(n(k+1)) = 4/n, and the cleared-denominator form 4xyz = n(yz + xz + xy). No failure.
  (This is a sanity check only; the proof below is the general argument.)
- Algebraic check for all k: with x = y = 2(k+1), z = (4k+3)(k+1):
  4xyz = 16(k+1)^3(4k+3); n(yz+xz+xy) = (4k+3)[2·2(k+1)^2(4k+3) + 4(k+1)^2]
  = (4k+3)·4(k+1)^2·(2(4k+3)+1)... recompute: yz + xz = 4(k+1)^2(4k+3), xy = 4(k+1)^2, sum
  = 4(k+1)^2(4k+4) = 16(k+1)^3; times n gives 16(k+1)^3(4k+3). Equal. Holds identically.

## The proof, step by step

1. n = 4k + 3 with k >= 0: valid since n ≡ 3 (mod 4) and n >= 3.
2. 4(k+1) - n = 4k + 4 - 4k - 3 = 1. Correct.
3. 4/n - 1/(k+1) = (4(k+1) - n)/(n(k+1)) = 1/(n(k+1)). Common denominator; correct.
4. 1/(k+1) = 1/(2(k+1)) + 1/(2(k+1)). Correct.
5. Hence 4/n = 1/(2(k+1)) + 1/(2(k+1)) + 1/(n(k+1)), denominators positive integers. Matches the
   definition of solvable (n >= 2 holds since n >= 3; repeats allowed).

Scope: the argument is uniform in k, so it covers every n in the statement. No dependency used beyond the
definition.

## Lean statement, read back

`ErdosStraus.three_mod_four : ∀ (n : Nat), 3 ≤ n → n % 4 = 3 → ErdosStraus.Solvable n`:
for every natural n, if n >= 3 and n mod 4 = 3 then Solvable n. Natural-number `%` has no edge case here
(divisor 4 ≠ 0); no subtraction or division occurs. Not vacuous: hypotheses are satisfied by n = 3, 7, ....

`Solvable n` unfolds (Solvable.eq_1) to: 2 ≤ n and there exist naturals x, y, z with 0 < x, 0 < y, 0 < z
and 4·x·y·z = n·(y·z + x·z + x·y). For positive x, y, z and n >= 2 this is equivalent to
4/n = 1/x + 1/y + 1/z (multiply by nxyz, which is nonzero). It is exactly the definition "solvable" in
words. The hypothesis 3 ≤ n is redundant given n % 4 = 3 but harmless. The Lean statement matches the
statement in words. (The Lean proof in lean/ErdosStraus/Elementary.lean uses the same witnesses
2(k+1), 2(k+1), (4k+3)(k+1).)

## Verdict

pass
