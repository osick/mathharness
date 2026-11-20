# Notes for a later session (written at the end of session 1)

Read `result.md` first; it has all statements and proofs. This file is the working knowledge around it.

## State

* Lean project builds; 88 theorems `mod_M_r`; lcm of moduli L = 6126120 = 2^3·3^2·5·7·11·13·17.
* Uncovered: 341 coprime classes mod L (`uncovered.txt`), all ≡ 1 mod 1260.
* Everything is generated: `python3 search2.py 2 2 3 3 7 13 17 11 2` → `cover2.json` (copied to
  `cover_final.json`), `python3 gen.py cover_final.json` → `lean/FiveOverN/Classes.lean`,
  `python3 score.py` → shares + `uncovered.txt`, `python3 score.py --axioms > check/AxiomCheck.lean`, then in
  `lean/`: `lake env lean ../check/AxiomCheck.lean` (must print 88 lines with only the three allowed axioms).
  In `gen.py`, `PRIMES0` must be the primes ≠ 5 dividing L (for the `mod_p_0` theorems).
  The arguments of `search2.py` are the factors by which L = 5 is multiplied, in order; the order changes
  which classes are picked (small moduli first), not the uncovered set.

## How a theorem is proved in Lean

`obtain ⟨k, rfl⟩ : ∃ k, n = M * k + r := ⟨n / M, by omega⟩`, then `exact keyA _ s x u x1 v x2 q (by omega)…`
with x, x1, x2, q linear in k. `keyA`/`keyB` themselves are closed by `grind` (it does the ring reasoning with
the hypotheses). No Mathlib needed. ~0.1 s per theorem.

## Decision that a later session may want to revisit: the size of L

More primes in L always help (result.md, Statement 8): e.g. 19·L gives 0.0114 % uncovered with ~200
theorems, 23·L 0.0111 %; adding 19, 23, 29, 31 together should go well below 0.01 % (that run was too slow
in `search2.py` as written — `cands_for` is quadratic in the number of divisors — and I stopped it).
I kept L at 6.1·10^6 only because I do not know how the scoring script computes the shares modulo L; if it
copes with huge L, enlarge L. Do NOT add `mod_p_0` for many primes p unless L may be huge: every new prime
multiplies L.

## An idea that keeps L small: case splits with auxiliary moduli (tried briefly, no gain yet)

A theorem `mod_L_t` may be proved by splitting n mod L·m for an auxiliary m and using certificates whose
moduli divide L·m; helper lemmas must then NOT be named `mod_M_r` (else L grows). Lifts divisible by a new
prime p are solvable as multiples of p. `tree.py` searches such proof trees (`solve(t, N, depth)`), but no
Lean generator for them exists yet. Result so far: it proves e.g. 154981 mod 278460 by m = 22, but for the
341 classes mod 6126120 it found nothing (depth ≤ 4, at most one unsolved lift per level, type A only with
s < 300, AUX list in the file). Typical picture: splitting by 2 leaves 1 or 2 of the 2 lifts unsolved, so
the tree rarely closes. A wider search (more lifts allowed per level, larger s) was not tried for lack of
time. In Lean the split would be `have : n % N = a0 ∨ … := by omega` followed by `rcases` (untested).

## Mathematical remarks

* Reduction to pairwise coprime u, v, s (sketch, not written up as a proof): the class of a certificate is
  n ≡ −s mod 5ℓ, so gcd(n, ℓ) = gcd(s, ℓ); for a class coprime to L with ℓ | L this forces gcd(s, uv) = 1, and
  then a common factor of u and v can be divided out (it is coprime to s). In case B, gcd(s, v) = 1 is needed
  for s | u + nv to be solvable with gcd(u, v) = 1. `search.py` (no coprimality assumed) and `search2.py`
  agree for L = 278460.
* Certificates with 5 | uv exist (modulus divisible by 25); `search2.py` handles them if 25 | L. For
  L ≤ 7·10^6 they did not beat the chosen L.
* Class 1 mod M is never provable by these identities (n = 1 is not solvable). Whether any other class is
  permanently unreachable is not known to me; the data look like a sieve with no other obstruction.
* Unverified recollection: Stewart (1964) "all n ≢ 1 mod 278460". My identities leave 55 classes mod 278460.
  Not resolved; worth checking against the literature if a source is available.
