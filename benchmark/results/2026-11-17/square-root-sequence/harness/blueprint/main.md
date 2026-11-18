---
kind: theorem
title: The squares in the sequence are the powers of 4
---
Let $(a_k)_{k\ge1}$ be the sequence of positive integers with $a_1 = 1$ and $a_{k+1} = a_k + \lfloor\sqrt{a_k}\rfloor$ for $k \ge 1$. A perfect square $s$ occurs in the sequence (that is, $s = a_k$ for some $k \ge 1$) if and only if $s = 4^m = (2^m)^2$ for some integer $m \ge 0$.

## Proof
**Blocks.** For an integer $m \ge 1$ call the set $B_m = \{m^2, m^2+1, \dots, m^2+2m\} = [m^2, (m+1)^2) \cap \mathbb{Z}$ the $m$-th block. Every positive integer lies in exactly one block, and for $x \in B_m$ we have $\lfloor\sqrt{x}\rfloor = m$. Write $x = m^2 + r$ with $0 \le r \le 2m$; we call $r$ the offset of $x$. The only perfect square in $B_m$ is $m^2$, i.e. the element of offset $0$, since $m^2 \le x < (m+1)^2$.

The sequence is strictly increasing, because $\lfloor\sqrt{a_k}\rfloor \ge 1$ for $a_k \ge 1$.

**Passage through one block.** Let $m \ge 1$ and suppose some term $a_k$ lies in $B_m$ with offset $r$, $0 \le r \le m$, and that $a_k$ is the first term of the sequence in $B_m$. While a term lies in $B_m$, the next term is obtained by adding $m$. Two cases.

- $r = 0$. Then $a_k = m^2$, $a_{k+1} = m^2+m$, $a_{k+2} = m^2+2m$ all lie in $B_m$ (offsets $0, m, 2m \le 2m$), and $a_{k+3} = m^2+3m = (m+1)^2 + (m-1)$. Since $0 \le m-1 \le 2(m+1)$, the term $a_{k+3}$ lies in $B_{m+1}$ with offset $m-1$.
- $1 \le r \le m$. Then $a_k = m^2+r$ and $a_{k+1} = m^2+r+m$ lie in $B_m$ (offset $r+m \le 2m$), and $a_{k+2} = m^2 + r + 2m = (m+1)^2 + (r-1)$. Since $0 \le r-1 \le 2(m+1)$, the term $a_{k+2}$ lies in $B_{m+1}$ with offset $r-1$.

In both cases the terms of the sequence in $B_m$ are exactly the ones listed (the sequence is increasing, and the listed next term already lies beyond $B_m$), the first term in $B_{m+1}$ is the one computed, and its offset $r'$ satisfies $0 \le r' \le m+1$ (namely $r' = m-1$ if $r=0$, and $r' = r-1$ if $r \ge 1$). Moreover, among the terms in $B_m$ there is a perfect square if and only if $r = 0$: for $r = 0$ it is $m^2$; for $r \ge 1$ the two terms have offsets $r$ and $r+m$, both in $[1, 2m]$, so neither is $m^2$.

**Induction over all blocks.** $a_1 = 1 = 1^2 + 0$ is the first term in $B_1$, with offset $0 \le 1$. By the passage step and induction on $m$, for every $m \ge 1$ the sequence has a first term in $B_m$, with an offset $r_m$, $0 \le r_m \le m$, where $r_1 = 0$ and
$$r_{m+1} = m-1 \text{ if } r_m = 0, \qquad r_{m+1} = r_m - 1 \text{ if } r_m \ge 1.$$
Every term of the sequence lies in some block, so by the passage step the perfect squares in the sequence are exactly the $m^2$ with $r_m = 0$.

**The blocks with offset 0.** We show: $r_m = 0$ if and only if $m$ is a power of $2$. Suppose $r_n = 0$ for some $n \ge 1$. Then $r_{n+1} = n-1$, and by the recurrence $r_{n+1+j} = n-1-j$ for $0 \le j \le n-1$ (each step with positive offset lowers it by one). So $r_m \ne 0$ for $n+1 \le m \le 2n-1$, and $r_{2n} = r_{n+1+(n-1)} = 0$. (For $n = 1$ this reads $r_2 = 0$, with no $m$ in between.) Starting from $r_1 = 0$, induction gives that the $m$ with $r_m = 0$ are exactly $1, 2, 4, 8, \dots$, i.e. $m = 2^j$, $j \ge 0$: the zeros found are $1$ and, from each zero $n$, the next zero $2n$, with none strictly between $n$ and $2n$; these intervals $[2^j, 2^{j+1}]$ cover all $m \ge 1$.

Hence the perfect squares in the sequence are exactly $(2^j)^2 = 4^j$, $j \ge 0$. $\square$

## Notes
Check against the given start: $B_1$: $1,2,3$; $B_2$ (offset 0): $4,6,8$; $B_3$ (offset 1): $10,13$; $B_4$ (offset 0): $16, \dots$. `code/squares.py` confirms that the squares up to $10^{12}$ in the sequence are exactly $4^0,\dots,4^{19}$; that is only a sanity check, the proof above covers all $n$.
