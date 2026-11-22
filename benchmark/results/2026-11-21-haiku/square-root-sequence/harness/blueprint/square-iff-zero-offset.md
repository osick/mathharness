---
kind: lemma
title: A square occurs in the sequence exactly when its entry offset is zero
uses: [entry-offset]
---
Let $(a_k)_{k\ge 1}$ be defined by $a_1 = 1$ and $a_{k+1} = a_k + \lfloor \sqrt{a_k}\rfloor$ for $k \ge 1$, and let
$e_r = \min\{a_k : a_k \ge r^2\}$, $x_r = e_r - r^2$ for $r \ge 1$ (as in [[entry-offset]]). Then for every integer
$r \ge 1$: the number $r^2$ is a term of the sequence if and only if $x_r = 0$.

## Proof
Suppose $r^2 = a_k$ for some $k$. Then $r^2$ is a term $\ge r^2$, so $e_r \le r^2$; also $e_r \ge r^2$ by definition.
Hence $e_r = r^2$ and $x_r = 0$.

Conversely, if $x_r = 0$ then $r^2 = e_r$, and $e_r$ is a term of the sequence by definition. $\blacksquare$

## Notes
This reduces the question about squares to the question about the offsets $x_r$, which [[offset-recursion]] controls.
