---
kind: lemma
title: The divisor-pair lemma
lean: FiveOverN.solvable_of_divisor_pair
---
Let $n$ and $a$ be positive integers and let $x$ be an integer with $5x = n + a$. Let $d_1$ and $d_2$ be
positive divisors of $nx$ such that $a$ divides $d_1 + d_2$. Put

$$s = \frac{d_1 + d_2}{a}, \qquad y = \frac{nx}{d_1}\, s, \qquad z = \frac{nx}{d_2}\, s .$$

Then $x, y, z$ are positive integers and $5xyz = n\,(yz + xz + xy)$. In particular $n$ is [[solvable]].

(The Lean form states the three divisibility hypotheses by witnesses: natural numbers $e_1, e_2, s$ with
$nx = d_1 e_1$, $nx = d_2 e_2$ and $d_1 + d_2 = a s$; its conclusion is that $n$ is solvable.)

## Proof
Since $n$ and $a$ are positive, $5x = n + a > 0$, so $x$ is a positive integer and $nx$ is a positive
integer. Put $e_1 = nx/d_1$ and $e_2 = nx/d_2$. These are positive integers, because $d_1$ and $d_2$ are
positive divisors of the positive integer $nx$, and

$$nx = d_1 e_1 = d_2 e_2 .$$

The number $s$ is an integer because $a$ divides $d_1 + d_2$, and it is positive because $d_1 + d_2 > 0$ and
$a > 0$; by its definition $d_1 + d_2 = a s$. Hence $y = e_1 s$ and $z = e_2 s$ are positive integers.

It remains to check the equation. First,

$$yz + xz + xy = e_1 e_2 s^2 + x s\,(e_1 + e_2),$$

so

$$n\,(yz + xz + xy) = n e_1 e_2 s^2 + s\,(nx \cdot e_1 + nx \cdot e_2).$$

In the bracket, replace $nx$ by $d_2 e_2$ in the first product and by $d_1 e_1$ in the second:

$$nx \cdot e_1 + nx \cdot e_2 = d_2 e_2 e_1 + d_1 e_1 e_2 = (d_1 + d_2)\, e_1 e_2 = a s\, e_1 e_2 .$$

Therefore

$$n\,(yz + xz + xy) = n e_1 e_2 s^2 + a e_1 e_2 s^2 = (n + a)\, e_1 e_2 s^2 = 5x\, e_1 e_2 s^2
  = 5x \cdot (e_1 s)(e_2 s) = 5xyz .$$

So $x, y, z$ are positive integers with $5xyz = n(yz + xz + xy)$, which is the definition of $n$ being
[[solvable]].

## Notes
In fractions: $\dfrac5n = \dfrac1x + \dfrac{a}{nx}$, and $\dfrac{a}{nx} = \dfrac{d_1}{nx\,s} + \dfrac{d_2}{nx\,s}
= \dfrac1y + \dfrac1z$.

Every identity on the route is an instance of this lemma, with $a$, $d_1$, $d_2$ chosen according to the
residue class of $n$. The lemma loses nothing: every solution of $5/n = 1/x + 1/y + 1/z$ arises in this way
from $a = 5x - n$ (not proved here, and not used on the route).
