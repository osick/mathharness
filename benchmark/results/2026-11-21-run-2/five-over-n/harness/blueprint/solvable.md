---
kind: definition
title: Solvable integers
lean: FiveOverN.Solvable
---
A non-negative integer $n$ is called *solvable* if there are positive integers $x, y, z$ with

$$5xyz = n\,(yz + xz + xy).$$

For $n \ge 1$ this says exactly that $\dfrac5n = \dfrac1x + \dfrac1y + \dfrac1z$: the two equations differ by
the positive factor $nxyz$. The integers $x, y, z$ need not be distinct.

## Notes
The integer $0$ is not solvable, since $5xyz > 0$. The definition is the one given with the problem in
`lean/FiveOverN/Solvable.lean`; it is written with the denominators cleared so that everything stays in the
natural numbers.
