---
kind: theorem
title: Every n congruent to 1 modulo 420 is solvable
uses: [solvable, leftover-278460, cover-278460, residual-278460]
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{420}$ is solvable ([[solvable]]).

## Proof
Let $n \ge 2$ with $n \equiv 1 \pmod{420}$, and let $L_1 = 278460$ and $E_1$ be as in [[leftover-278460]].
The residue $n \bmod L_1$ either is not in $E_1$ or is in $E_1$. In the first case $n$ is solvable by
[[cover-278460]], in the second case by [[residual-278460]].

## Notes
The proof rests on [[cover-278460]], which is proved (in Lean), and on [[residual-278460]], which in turn is
reduced to three residue classes modulo $278460$ and from there to the single class $1 \bmod 278460$, which is
the open problem itself. The hypothesis $n \equiv 1 \pmod{420}$ is
not used; it is what [[cover-420]] leaves over, and this statement only passes the question on to the larger
modulus. When a still larger modulus is covered, the same step is added once more.
