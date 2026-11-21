---
kind: conjecture
title: The class 1 modulo 278460 with one of eighteen pairs of residues modulo 23 and 19
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ whose pair of residues
$(n \bmod 23,\; n \bmod 19)$ is one of the eighteen pairs

$$(1, 1),\ (1, 2),\ (1, 7),\ (1, 8),\ (1, 10),\ (1, 11),\ (1, 12),$$
$$(4, 1),\ (4, 2),\ (4, 8),$$
$$(6, 1),\ (6, 8),\ (6, 10),\ (6, 11),\ (6, 12),$$
$$(12, 1),\ (12, 8),\ (12, 11)$$

is [[solvable]].

## Notes
This is the crux of the route and it is open: it is the conjecture itself, restricted to eighteen residue
classes modulo
$121687020 = 278460 \cdot 23 \cdot 19 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17 \cdot 19 \cdot 23$,
namely

$$1,\ 11416861,\ 12809161,\ 17821441,\ 19213741,\ 37035181,\ 56248921,\ 56805841,\ 64045801,$$
$$69615001,\ 80196481,\ 83259541,\ 86601061,\ 95233321,\ 96068701,\ 101080981,\ 102473281,\ 105814801 .$$

Among the $\varphi(121687020) = 21897216$ classes coprime to $121687020$ these eighteen are the ones no
identity on the route reaches (`code/score_results.py`).

Why it resists (exploration, not checked statements). The class of 1 modulo $121687020$ has no polynomial
identity at all, by Schinzel's theorem (stated with its source in the notes of the statement on the class 1
modulo 278460). For the other seventeen classes the obstruction is not a theorem, but it is more than a
bounded search: `code/explore_complete.py` tests every $a$ that can occur in a divisor-pair identity with
polynomial divisors on a class modulo $121687020$ (207 candidates, by the classification of such identities
described in the notes of the layer for 19; the classification is argued, not proved in the blueprint) and
finds none on these eighteen classes. So nothing more can be proved about them without a further modulus.

What can still move. The eighteen classes split modulo a further number $q$, and some of the parts have
identities. The search `code/explore_residual19.py` (exploration; every $a \le 3000$, so these are lower
bounds for what a layer can remove) finds, among the classes coprime to the new modulus:

- for $q = 5$ (the modulus 25 in place of 5): an identity for 67 of the 90 classes, 23 left (0.26); 36 of
  the 67 need only the residue modulo 25, 19 need it together with the residue modulo 23, 11 with the
  residue modulo 19, one with both;
- for $q = 43$: for 573 of 756, 183 left (0.24);
- for $q = 29$: for 364 of 504, 140 left (0.28);
- for $q = 11$: for 118 of 180, 62 left (0.34);
- for $q = 37$: for 343 of 648, 305 left (0.47);
- for $q = 7$ (the modulus 49 in place of 7): for 66 of 126, 60 left (0.48);
- for $q = 31$: for 240 of 540, 300 left (0.56).

The next statement on the route would be the layer for the modulus 25: it removes about three quarters of
what is left with the fewest identities (the modulus of the results grows by the factor 5 only), then 43 and
29. None of these layers removes the class of 1 modulo the larger modulus, and each needs identities that
use two or three of the new primes together, so the layers get longer while what they remove gets smaller:
after the layers for 23 and 19 the classes of primes without a result are 18 of 21897216.
