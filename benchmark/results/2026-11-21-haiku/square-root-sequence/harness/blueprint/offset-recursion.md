---
kind: lemma
title: How the entry offset passes from one block to the next
uses: [entry-offset]
---
Let $(a_k)_{k\ge 1}$ be defined by $a_1 = 1$ and $a_{k+1} = a_k + \lfloor \sqrt{a_k}\rfloor$ for $k \ge 1$, let
$e_r = \min\{a_k : a_k \ge r^2\}$ and $x_r = e_r - r^2$ for integers $r \ge 1$ (as in [[entry-offset]], so
$0 \le x_r \le r-1$). Then for every integer $r \ge 1$:

1. if $x_r \ge 1$, then $x_{r+1} = x_r - 1$;
2. if $x_r = 0$, then $x_{r+1} = r - 1$.

## Proof
Fix $r \ge 1$, put $e = e_r$ and $x = x_r$, so $e = r^2 + x$.

*Step inside a block.* If $a_j$ is a term with $r^2 \le a_j < (r+1)^2$, then $\lfloor\sqrt{a_j}\rfloor = r$, so
$a_{j+1} = a_j + r$. Since $e$ is a term with $r^2 \le e$, the terms $e, e+r, e+2r, \dots$ are successive terms of the
sequence as long as they stay below $(r+1)^2$: by induction on $i$, if $e + (i-1)r$ is a term below $(r+1)^2$, then
$e + ir$ is the next term. (Note $e < (r+1)^2$ by [[entry-offset]], since $x \le r-1 < 2r+1$.)

*Exit from the block.* Let $m \ge 1$ be the least integer with $e + mr \ge (r+1)^2$. For $0 \le i \le m-1$ the number
$e+ir$ is a term below $(r+1)^2$, hence $e+mr$ is the successor of the term $e+(m-1)r < (r+1)^2$, so $e+mr$ is the
first term $\ge (r+1)^2$ after $e$. Since no term below $e$ is $\ge r^2$ and the sequence is increasing, $e+mr$ is the
least term $\ge (r+1)^2$, that is, $e_{r+1} = e + mr$. The condition $e+ir \ge (r+1)^2$ reads $ir \ge 2r+1-x$, so
$m$ is the least positive integer with $mr \ge 2r+1-x$.

*Case $x = 0$.* We need $mr \ge 2r+1$. For $m=2$, $2r < 2r+1$ fails; for $m = 3$, $3r \ge 2r+1$ holds since $r \ge 1$.
So $m = 3$ and $e_{r+1} = r^2 + 3r = (r+1)^2 + (r-1)$, i.e. $x_{r+1} = r-1$. This is (2).

*Case $1 \le x \le r-1$.* We need $mr \ge 2r+1-x$. For $m=1$ this would need $x \ge r+1$, which is false; for $m=2$,
$2r \ge 2r+1-x$ holds since $x \ge 1$. So $m = 2$ and $e_{r+1} = r^2 + x + 2r = (r+1)^2 + (x-1)$, i.e.
$x_{r+1} = x-1$. This is (1). $\blacksquare$

## Notes
Together with [[entry-offset]] this is a complete description of the offsets $x_r$ as $r$ runs through the blocks;
[[zero-set-powers-of-two]] reads off when $x_r = 0$.
