---
kind: theorem
title: Every n at least 2 congruent to 1 modulo 278460 is solvable
uses: [solvable, cover-6404580, residual-6404580]
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ is solvable ([[solvable]]).

## Proof
Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$. If $n \bmod 6404580 \notin \{1, 5012281, 5569201\}$, then $n$
is solvable by [[cover-6404580]]. If $n \bmod 6404580 \in \{1, 5012281, 5569201\}$, then $n$ is solvable by
[[residual-6404580]].

## Notes
The proof is conditional on [[residual-6404580]], which is the open problem itself. What is proved
unconditionally is [[cover-6404580]]: of the integers $n \equiv 1 \pmod{278460}$, those with
$n \bmod 23 \notin \{1, 4, 6\}$ are solvable, by nineteen residue classes with moduli $69$, $115$, $299$, $690$,
$1449$ and by the multiples of $23$. This statement only passes the question on from the class
$1 \bmod 278460$ to three of its 23 subclasses modulo $6404580 = 278460 \cdot 23$.

Earlier this statement was the open crux of the route; its notes are now those of [[residual-6404580]].
