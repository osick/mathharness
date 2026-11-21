---
kind: lemma
title: The divisor identity
uses: [solvable]
lean: FiveOverN.solvable_of_divisors
---
Let $n, d_1, d_2$ be non-negative integers and $a, s, e_1, e_2$ positive integers with

$$d_1 e_1 = n a, \qquad d_2 e_2 = n a, \qquad d_1 + d_2 + n s = 5 a s .$$

Then $n$ is solvable in the sense of [[solvable]], with $x = a$, $y = s e_1$, $z = s e_2$.

## Proof
The numbers $x = a$, $y = s e_1$, $z = s e_2$ are positive, because $a, s, e_1, e_2$ are. We have to show
$5xyz = n(yz + xz + xy)$, that is

$$5 a s^2 e_1 e_2 = n\,(s^2 e_1 e_2 + a s e_2 + a s e_1).$$

By the first two hypotheses $n a e_2 = d_1 e_1 e_2$ and $n a e_1 = d_2 e_2 e_1$. Hence the right-hand side is

$$s\,(n s\, e_1 e_2 + n a e_2 + n a e_1) = s\,(n s\, e_1 e_2 + d_1 e_1 e_2 + d_2 e_1 e_2)
  = s\, e_1 e_2\,(n s + d_1 + d_2),$$

and by the third hypothesis this equals $s\, e_1 e_2 \cdot 5 a s = 5 a s^2 e_1 e_2$, the left-hand side.

## Notes
In words: if $d_1$ and $d_2$ divide $na$ and $(5a - n)s = d_1 + d_2$, then
$\frac5n = \frac1a + \frac{d_1}{sna} + \frac{d_2}{sna}$. The third hypothesis is written without a
subtraction. Every identity in this project is an instance of this one.
