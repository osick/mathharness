---
kind: lemma
title: Solutions of type one
uses: [solvable, divisor-identity]
lean: FiveOverN.solvable_type_one
---
Let $n, c_1, c_2, q, s$ be positive integers and $t$ a non-negative integer with

$$c_1 t = c_2 + s, \qquad n t + 1 = 5 c_2 q s .$$

Then $n$ is solvable in the sense of [[solvable]].

## Proof
Apply [[divisor-identity]] with $a = c_1 c_2 q$, the same $s$, and

$$d_1 = c_1,\quad e_1 = n c_2 q, \qquad d_2 = c_2 n,\quad e_2 = c_1 q .$$

The numbers $a, s, e_1, e_2$ are positive because $n, c_1, c_2, q, s$ are. The first two hypotheses of the
divisor identity hold: $d_1 e_1 = c_1 n c_2 q = n a$ and $d_2 e_2 = c_2 n c_1 q = n a$. For the third, the two
hypotheses here give

$$d_1 + d_2 + n s = c_1 + n (c_2 + s) = c_1 + n c_1 t = c_1 (n t + 1) = c_1 \cdot 5 c_2 q s = 5 a s .$$

## Notes
The solution is $\frac5n = \frac1{c_1 c_2 q} + \frac1{s n c_2 q} + \frac1{s c_1 q}$: exactly one denominator
is divisible by $n$ in general. With $e = 5a - n$ the hypotheses say $e t = 1 + 5 c_2^2 q$. Letting one of the
parameters run through an arithmetic progression and fixing the others gives residue classes of solvable $n$,
for example $n \equiv -u \pmod{5 c_2 q}$ for every divisor $u$ of $5 c_2^2 q + 1$.
