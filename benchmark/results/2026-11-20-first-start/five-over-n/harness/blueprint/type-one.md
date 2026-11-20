---
kind: lemma
title: Solutions of type I
lean: FiveOverN.typeI
---

Let $n, a, b, c, d$ be natural numbers with $n \ge 1$ and $b \ge 1$ such that

$$c + n\,(a + b) \;=\; 5\,a\,b\,c\,d.$$

Then $n$ is solvable in the sense of [[solvable]].

## Proof

Since $n \ge 1$ and $b \ge 1$, the left side is at least $n b \ge 1$. So $5abcd \ge 1$, and therefore
$a \ge 1$, $c \ge 1$ and $d \ge 1$ (a product of natural numbers with a factor $0$ is $0$).

Put $x = a b d n$, $y = a c d$, $z = b c d$. These are positive integers, as products of positive integers. Then

$$y z + x z + x y \;=\; a b c^2 d^2 + a b^2 c d^2 n + a^2 b c d^2 n \;=\; a b c d^2\,\bigl(c + n b + n a\bigr)
\;=\; a b c d^2 \cdot 5 a b c d \;=\; 5 a^2 b^2 c^2 d^3,$$

where the third equality is the hypothesis. Hence

$$n\,(y z + x z + x y) \;=\; 5 a^2 b^2 c^2 d^3 n \;=\; 5 \cdot (a b d n)\cdot(a c d)\cdot(b c d) \;=\; 5 x y z ,$$

which is the equation in [[solvable]].

## Notes

In fractions: $\dfrac5n = \dfrac{1}{abdn} + \dfrac{1}{acd} + \dfrac{1}{bcd}$. Exactly one denominator carries the
factor $n$. The lemma is only the direction "these numbers give a solution"; whether every solution with
exactly one denominator divisible by $n$ has this shape is not claimed and not used.
