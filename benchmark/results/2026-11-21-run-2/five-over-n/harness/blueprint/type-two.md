---
kind: lemma
title: Solutions of type two
uses: [solvable, divisor-identity]
lean: FiveOverN.solvable_type_two
---
Let $n, c_1, c_2, q, s$ be positive integers with

$$n s + c_1 + c_2 = 5 c_1 c_2 q s .$$

Then $n$ is solvable in the sense of [[solvable]].

## Proof
Apply [[divisor-identity]] with $a = c_1 c_2 q$, the same $s$, and

$$d_1 = c_1,\quad e_1 = n c_2 q, \qquad d_2 = c_2,\quad e_2 = n c_1 q .$$

The numbers $a, s, e_1, e_2$ are positive because $n, c_1, c_2, q, s$ are. The first two hypotheses of the
divisor identity hold: $d_1 e_1 = c_1 n c_2 q = n a$ and $d_2 e_2 = c_2 n c_1 q = n a$. The third,
$d_1 + d_2 + n s = 5 a s$, is the hypothesis $n s + c_1 + c_2 = 5 c_1 c_2 q s$ with the terms reordered.

## Notes
The solution is $\frac5n = \frac1{c_1 c_2 q} + \frac1{s n c_2 q} + \frac1{s n c_1 q}$: two denominators are
divisible by $n$. Letting one parameter run and fixing the others gives residue classes of solvable $n$, for
example $n \equiv -(c_1 + c_2)/s \pmod{5 c_1 c_2}$ for every divisor $s$ of $c_1 + c_2$ (here $q$ runs), and
$n s \equiv -c_1 \pmod{5 c_1 q s - 1}$ (here $c_2$ runs).
