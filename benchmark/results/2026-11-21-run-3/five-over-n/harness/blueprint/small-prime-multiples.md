---
kind: lemma
title: Multiples of 2, 3, 7, 13 and 17
lean: [FiveOverN.mod_2_0, FiveOverN.mod_3_0, FiveOverN.mod_7_0, FiveOverN.mod_13_0, FiveOverN.mod_17_0]
---
Every integer $n \ge 2$ that is divisible by at least one of the primes $2, 3, 7, 13, 17$ is [[solvable]].

## Proof
Let $n \ge 2$ be an integer and let $p \in \{2, 3, 7, 13, 17\}$ divide $n$. Write $n = pk$ with an integer
$k$; since $n > 0$ and $p > 0$, we have $k \ge 1$.

**Step 1: each of the five primes is solvable.** For each $p$ the table gives positive integers $x, y, z$
with $5xyz = p\,(yz + xz + xy)$; the last two columns are the two sides of this equation, computed
separately.

| $p$ | $x$ | $y$ | $z$ | $5xyz$ | $p\,(yz + xz + xy)$ |
|---|---|---|---|---|---|
| 2 | 1 | 1 | 2 | $5 \cdot 2 = 10$ | $2 \cdot (2 + 2 + 1) = 2 \cdot 5 = 10$ |
| 3 | 1 | 2 | 6 | $5 \cdot 12 = 60$ | $3 \cdot (12 + 6 + 2) = 3 \cdot 20 = 60$ |
| 7 | 2 | 7 | 14 | $5 \cdot 196 = 980$ | $7 \cdot (98 + 28 + 14) = 7 \cdot 140 = 980$ |
| 13 | 3 | 39 | 39 | $5 \cdot 4563 = 22815$ | $13 \cdot (1521 + 117 + 117) = 13 \cdot 1755 = 22815$ |
| 17 | 4 | 34 | 68 | $5 \cdot 9248 = 46240$ | $17 \cdot (2312 + 272 + 136) = 17 \cdot 2720 = 46240$ |

**Step 2: scaling.** Take $x, y, z$ from the row of $p$ and put $X = kx$, $Y = ky$, $Z = kz$. These are
positive integers, because $k \ge 1$ and $x, y, z \ge 1$. Each of the products $YZ$, $XZ$, $XY$ carries the
factor $k^2$, and $XYZ$ carries the factor $k^3$, so

$$5XYZ = k^3 \cdot 5xyz = k^3 \cdot p\,(yz + xz + xy) = pk \cdot k^2 (yz + xz + xy) = n\,(YZ + XZ + XY),$$

where the second equality is Step 1 and the last one uses $n = pk$. So $X, Y, Z$ are positive integers with
$5XYZ = n\,(YZ + XZ + XY)$, which is the definition of $n$ being [[solvable]].

**The Lean form.** There is one Lean theorem for each prime $p \in \{2, 3, 7, 13, 17\}$, named `mod_p_0`: if
$n \ge 2$ and $n \bmod p = 0$, then $n$ is solvable. The five together are the statement, since $n$ is
divisible by at least one of the five primes exactly when $n \bmod p = 0$ for at least one of them. Each is
proved as above: $n = pk$ and the triple $(kx, ky, kz)$ of the row of $p$.

## Notes
In fractions: $\tfrac52 = 1 + 1 + \tfrac12$, $\ \tfrac53 = 1 + \tfrac12 + \tfrac16$,
$\ \tfrac57 = \tfrac12 + \tfrac17 + \tfrac1{14}$, $\ \tfrac5{13} = \tfrac13 + \tfrac1{39} + \tfrac1{39}$,
$\ \tfrac5{17} = \tfrac14 + \tfrac1{34} + \tfrac1{68}$.

These classes contain no prime other than $p$ itself; they count for the share of all integers, not for the
share of the primes. The scaling step shows more generally that every multiple of a solvable number is
solvable; only the five primes are needed on the route.
