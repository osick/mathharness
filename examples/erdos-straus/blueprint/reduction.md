---
kind: proposition
title: Only the residue class 1 modulo 24 is left
lean: ErdosStraus.reduction
---
Every integer $n \ge 2$ with $n \not\equiv 1 \pmod{24}$ is [[solvable]].

## Proof
Let $n \ge 2$ with $n \not\equiv 1 \pmod{24}$.

*Case 1: $n$ is even.* Then $n$ is solvable by [[even]].

*Case 2: $3 \mid n$.* The integer $3$ is solvable by [[three-mod-four]], so its multiple $n$ is solvable by
[[multiples]].

*Case 3: $n \equiv 2 \pmod 3$.* Then $n$ is solvable by [[two-mod-three]].

*Case 4: $n$ is odd and $n \equiv 1 \pmod 3$.* Look at $n$ modulo $8$; it is $1$, $3$, $5$ or $7$. If
$n \equiv 3$ or $7 \pmod 8$ then $n \equiv 3 \pmod 4$ and $n$ is solvable by [[three-mod-four]]. If
$n \equiv 5 \pmod 8$ then $n$ is solvable by [[five-mod-eight]]. If $n \equiv 1 \pmod 8$, then together with
$n \equiv 1 \pmod 3$ the Chinese remainder theorem gives $n \equiv 1 \pmod{24}$, which is excluded.

The four cases cover every $n$: an odd $n$ not divisible by $3$ is $\equiv 1$ or $2 \pmod 3$.
