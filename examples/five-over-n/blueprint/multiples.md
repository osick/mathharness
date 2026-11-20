---
kind: lemma
title: A multiple of a solvable number is solvable
uses: [solvable]
lean: FiveOverN.Solvable.mul_left
---
If the natural number $n$ is solvable ([[solvable]]) and $m$ is a positive integer, then $mn$ is solvable.

## Proof
Let $x, y, z$ be positive integers with $5xyz = n(yz + xz + xy)$. Then $mx, my, mz$ are positive, and
$$5 \cdot mx \cdot my \cdot mz = m^3 \cdot 5xyz = m^3 n\,(yz + xz + xy)
  = mn\,\bigl(my \cdot mz + mx \cdot mz + mx \cdot my\bigr),$$
which is the equation of [[solvable]] for $mn$ with the triple $(mx, my, mz)$.

## Notes
This is why results for primes matter most: the conjecture holds for all $n \ge 2$ as soon as it holds for
all primes.
