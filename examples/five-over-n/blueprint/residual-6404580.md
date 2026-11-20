---
kind: theorem
title: Every n at least 2 in the residue classes 1, 5012281, 5569201 modulo 6404580 is solvable
uses: [solvable, cover-32022900, residual-32022900]
---
Every integer $n \ge 2$ with $n \bmod 6404580 \in \{1,\ 5012281,\ 5569201\}$ is solvable ([[solvable]]).

## Proof
Let $n \ge 2$ with $n \bmod 6404580 \in \{1, 5012281, 5569201\}$, and put $\rho = n \bmod 32022900$. If
$\rho \notin \{1, 5569201, 6404581, 24226021, 25618321, 31187521\}$, then $n$ is solvable by
[[cover-32022900]]. If $\rho$ is one of these six numbers, then $n$ is solvable by [[residual-32022900]].

## Notes
The proof is conditional on [[residual-32022900]], which is the open problem itself. What is proved
unconditionally is [[cover-32022900]]: of the fifteen residues modulo $32022900 = 6404580 \cdot 5$ that lie
over the three classes, nine are covered by five residue classes with moduli $25$, $3450$, $12075$, $36225$.
This statement only passes the question on from three classes modulo $6404580$ to six classes modulo
$32022900$.

Earlier this statement was the open crux of the route; that is now [[residual-32022900]].
