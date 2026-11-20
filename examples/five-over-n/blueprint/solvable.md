---
kind: definition
title: Solvable integers
lean: FiveOverN.Solvable
---
A natural number $n$ is called *solvable* if there are positive integers $x, y, z$ with

$$5xyz = n\,(yz + xz + xy).$$

For $n \ge 1$ this says exactly that $\dfrac5n = \dfrac1x + \dfrac1y + \dfrac1z$: the two equations differ by
the positive factor $nxyz$. The integers $x, y, z$ need not be distinct.

## Notes
This is the definition given with the problem (`lean/FiveOverN/Solvable.lean`), in the form with denominators
cleared, so that everything stays in the natural numbers. The number $0$ is not solvable, and neither is $1$,
because $\frac1x + \frac1y + \frac1z \le 3 < 5$.
