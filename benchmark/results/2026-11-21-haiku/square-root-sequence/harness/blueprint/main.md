---
kind: theorem
title: The perfect squares in the sequence are exactly the powers of 4
uses: [square-iff-zero-offset, zero-set-powers-of-two]
---
Let $(a_k)_{k\ge 1}$ be defined by $a_1 = 1$ and $a_{k+1} = a_k + \lfloor \sqrt{a_k}\rfloor$ for $k \ge 1$.
Then the set of perfect squares $s^2$ ($s \ge 1$ an integer) that occur as terms $a_k$ is exactly
$\{4^n : n \ge 0\}$. Thus each $4^n = (2^n)^2$ occurs, and no other perfect square does.

## Proof
Let $e_r = \min\{a_k : a_k \ge r^2\}$ and $x_r = e_r - r^2$ for $r \ge 1$, and let $Z = \{ r \ge 1 : x_r = 0\}$.
Let $s \ge 1$ be an integer.

Step 1. By [[square-iff-zero-offset]], the square $s^2$ occurs in the sequence if and only if $x_s = 0$, that is,
if and only if $s \in Z$.

Step 2. By [[zero-set-powers-of-two]], $Z = \{2^n : n \ge 0\}$. So $s \in Z$ if and only if $s = 2^n$ for some
$n \ge 0$.

Step 3. Combining the two steps, $s^2$ occurs in the sequence if and only if $s = 2^n$ for some $n \ge 0$, that is,
if and only if $s^2 = 4^n$ for some $n \ge 0$. Since every perfect square is $s^2$ for a unique integer $s \ge 1$,
the set of perfect squares occurring in the sequence is exactly $\{4^n : n \ge 0\}$. $\blacksquare$

The argument is only the reduction of Steps 1 and 2; all of the mathematical content sits in the two cited
statements, which are separately reviewed.

## Notes
Check: the first terms are $1,2,3,4,6,8,10,13,16,20,24,28,\dots$ and the squares $1, 4, 16, 64, 256, \dots$ appear.
A search in `code/explore_squares.py` found exactly the squares $4^n$ up to $4^{20}$ (not part of the proof).
