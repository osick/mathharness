---
kind: lemma
title: The first term at or above a square lies just above that square
uses: []
---
Let $(a_k)_{k\ge 1}$ be defined by $a_1 = 1$ and $a_{k+1} = a_k + \lfloor \sqrt{a_k}\rfloor$ for $k \ge 1$.
For each integer $r \ge 1$ the set $\{a_k : a_k \ge r^2\}$ is nonempty and has a least element, which we denote
$e_r$. Moreover
$$0 \le e_r - r^2 \le r - 1 .$$
Writing $x_r := e_r - r^2$, this says $x_r \in \{0, 1, \dots, r-1\}$.

## Proof
Every term is a positive integer, and $a_{k+1} - a_k = \lfloor \sqrt{a_k}\rfloor \ge 1$, so the sequence is strictly
increasing and $a_k \ge k$. In particular it is unbounded, so $\{a_k : a_k \ge r^2\}$ is nonempty; being a
nonempty set of positive integers it has a least element $e_r$. By definition $e_r \ge r^2$, which gives the lower
bound.

For $r = 1$: $a_1 = 1$ is the least term of the sequence, so $e_1 = 1$ and $x_1 = 0 = r-1$, which proves the claim.

Let $r \ge 2$ and write $e = e_r = a_k$. Since $a_1 = 1 < r^2$ and $e \ge r^2$, we have $k \ge 2$. Put $c = a_{k-1}$.
Then $c < e$, and $c$ is not $\ge r^2$, since otherwise $c$ would be a term $\ge r^2$ smaller than $e$, contrary to the
minimality of $e$. So $c \le r^2 - 1$, hence $\sqrt{c} < r$ and $\lfloor\sqrt{c}\rfloor \le r-1$. Therefore
$$e = a_k = c + \lfloor \sqrt{c}\rfloor \le (r^2 - 1) + (r - 1) < r^2 + r - 1,$$
so $e - r^2 \le r - 2 \le r-1$. $\blacksquare$

## Notes
The bound is what makes the block-by-block analysis in [[offset-recursion]] finite-state: the offset of the entry
into block $r$ is always between $0$ and $r-1$.
