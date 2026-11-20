---
kind: lemma
title: Solutions of type II
lean: FiveOverN.typeII
---

Let $n, a, b, c, d$ be natural numbers with $n \ge 1$ and $b \ge 1$ such that

$$n\,c + a + b \;=\; 5\,a\,b\,c\,d.$$

Then $n$ is solvable in the sense of [[solvable]].

## Proof

Since $b \ge 1$, the left side is at least $1$. So $5abcd \ge 1$, and therefore $a \ge 1$, $c \ge 1$ and $d \ge 1$
(a product of natural numbers with a factor $0$ is $0$).

Put $x = a b d$, $y = a c d n$, $z = b c d n$. These are positive integers, as products of positive integers
($n \ge 1$). Then

$$y z + x z + x y \;=\; a b c^2 d^2 n^2 + a b^2 c d^2 n + a^2 b c d^2 n \;=\; a b c d^2 n\,\bigl(n c + b + a\bigr)
\;=\; a b c d^2 n \cdot 5 a b c d \;=\; 5 a^2 b^2 c^2 d^3 n,$$

where the third equality is the hypothesis. Hence

$$n\,(y z + x z + x y) \;=\; 5 a^2 b^2 c^2 d^3 n^2 \;=\; 5 \cdot (a b d)\cdot(a c d n)\cdot(b c d n) \;=\; 5 x y z ,$$

which is the equation in [[solvable]].

## Notes

In fractions: $\dfrac5n = \dfrac{1}{abd} + \dfrac{1}{acdn} + \dfrac{1}{bcdn}$. Exactly two denominators carry the
factor $n$.
