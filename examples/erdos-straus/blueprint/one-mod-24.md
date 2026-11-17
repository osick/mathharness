---
kind: lemma
title: Primes congruent to 1 modulo 24 are solvable
---
Every prime $p \equiv 1 \pmod{24}$ is [[solvable]].

## Proof
Let $p \equiv 1 \pmod{24}$ be prime. Then $p \ge 73$, so $p \ne 5$ and $p \ne 7$, hence $p \bmod 5 \in \{1,2,3,4\}$
and $p \bmod 7 \in \{1,\dots,6\}$. If $p \equiv 2, 3 \pmod 5$ or $p \equiv 3, 5, 6 \pmod 7$, then $p$ is solvable
by [[mod-five-seven]]. Otherwise $p \equiv 1 \pmod{24}$, $p \bmod 5 \in \{1, 4\}$ and $p \bmod 7 \in \{1, 2, 4\}$.
By the Chinese remainder theorem ($840 = 24 \cdot 5 \cdot 7$, pairwise coprime) these conditions single out
$1 \cdot 2 \cdot 3 = 6$ residues modulo $840$; they are $1, 121, 169, 289, 361, 529$, as one checks directly:
each is $\equiv 1 \pmod{24}$ ($0, 5, 7, 12, 15, 22$ times $24$, plus $1$), and their residues modulo $5$ and $7$ are
$(1,1), (1,2), (4,1), (4,2), (1,4), (4,4)$ respectively, six distinct admissible pairs. So $p$ lies in one of
these classes and is solvable by [[mordell-classes]].

## Notes
This reduces the crux to [[mordell-classes]], which is the open conjecture on primes in six classes modulo $840$.
