---
kind: definition
title: Solvable integers
lean: FiveOverN.Solvable
---
An integer $n \ge 1$ is called *solvable* if there are positive integers $x, y, z$ (not necessarily distinct)
with

$$5\,x\,y\,z = n\,(y z + x z + x y).$$

For positive integers $n, x, y, z$ this equation is the equation $\frac{5}{n} = \frac1x + \frac1y + \frac1z$
multiplied by $n x y z > 0$, so the two are equivalent.

## Notes
This is the definition `FiveOverN.Solvable` of `lean/FiveOverN/Solvable.lean`, which is given with the problem
and may not be changed. The Lean definition is stated for every natural number $n$, including $0$.
