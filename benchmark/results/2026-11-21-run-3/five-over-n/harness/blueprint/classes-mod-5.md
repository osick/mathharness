---
kind: proposition
title: The classes 0, 2, 3, 4 modulo 5
lean: [FiveOverN.mod_5_0, FiveOverN.mod_5_2, FiveOverN.mod_5_3, FiveOverN.mod_5_4]
---
Every integer $n \ge 2$ with $n \not\equiv 1 \pmod 5$ is [[solvable]].

Explicitly: write $n = 5k + r$ with integers $k \ge 0$ and $r \in \{0, 2, 3, 4\}$. Then the following
$x, y, z$ are positive integers with $5xyz = n\,(yz + xz + xy)$:

| $r$ | $x$ | $y$ | $z$ |
|---|---|---|---|
| $0$ | $2k$ | $3k$ | $6k$ |
| $2$ | $k+1$ | $(k+1)(2k+1)$ | $n(2k+1)$ |
| $3$ | $k+1$ | $n(k+1)$ | $n(k+1)$ |
| $4$ | $k+1$ | $2n(k+1)$ | $2n(k+1)$ |

(The four Lean theorems state the first sentence, one theorem for each residue $r \in \{0, 2, 3, 4\}$:
if $n \ge 2$ and $n \bmod 5 = r$, then $n$ is solvable.)

## Proof
Let $n \ge 2$ with $n \not\equiv 1 \pmod 5$, and write $n = 5k + r$ with $k \ge 0$ an integer and
$r \in \{0, 2, 3, 4\}$ the remainder of $n$ modulo 5. It is enough to prove the explicit claim for each $r$:
positive integers $x, y, z$ with $5xyz = n(yz + xz + xy)$ show that $n$ is [[solvable]].

**The case $r = 0$.** Here $n = 5k$, and $k \ge 1$ because $n \ge 2$. The numbers $x = 2k$, $y = 3k$, $z = 6k$
are positive integers, and

$$5xyz = 5 \cdot 36 k^3 = 180 k^3, \qquad n\,(yz + xz + xy) = 5k\,(18k^2 + 12k^2 + 6k^2) = 5k \cdot 36 k^2 = 180k^3 .$$

**The cases $r = 2, 3, 4$.** Put $x = k + 1$ and $a = 5 - r \in \{3, 2, 1\}$. Then $n \ge 2$ and $a \ge 1$ are
positive integers and $5x = 5k + 5 = n + a$, so [[divisor-pair]] applies to any two positive divisors
$d_1, d_2$ of $nx$ with $a \mid d_1 + d_2$, and gives positive integers $x$, $y = (nx/d_1)s$, $z = (nx/d_2)s$
with $s = (d_1 + d_2)/a$ and $5xyz = n(yz + xz + xy)$.

- $r = 4$, $a = 1$: take $d_1 = d_2 = 1$. Both divide $nx$, and $a = 1$ divides $d_1 + d_2 = 2$, with
  $s = 2$. The lemma gives $y = z = 2nx = 2n(k+1)$.
- $r = 3$, $a = 2$: take $d_1 = d_2 = 1$. Both divide $nx$, and $a = 2$ divides $d_1 + d_2 = 2$, with
  $s = 1$. The lemma gives $y = z = nx = n(k+1)$.
- $r = 2$, $a = 3$: take $d_1 = n$ and $d_2 = x$. Both are positive divisors of $nx$, and
  $d_1 + d_2 = (5k + 2) + (k + 1) = 6k + 3 = 3(2k+1)$ is divisible by $a = 3$, with $s = 2k + 1$. The lemma
  gives $y = (nx/n)\,s = x(2k+1) = (k+1)(2k+1)$ and $z = (nx/x)\,s = n(2k+1)$.

In each case the triple is the one in the table.

## Notes
In fractions: $\dfrac{5}{5k} = \dfrac1{2k} + \dfrac1{3k} + \dfrac1{6k}$, and for $r = 2, 3, 4$ the first
fraction is $\dfrac1{k+1}$, which leaves $\dfrac{5}{n} - \dfrac{1}{k+1} = \dfrac{5 - r}{n(k+1)}$.

This settles three of the four residue classes modulo 5 that contain primes other than 5. Everything that is
hard about the problem lies in the class $n \equiv 1 \pmod 5$, where $5x - n \ge 4$ for every admissible $x$.
