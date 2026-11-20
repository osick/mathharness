---
kind: definition
title: Solvable integers
lean: FiveOverN.Solvable
---

A natural number $n$ is **solvable** if there are positive integers $x, y, z$ with

$$5\,x\,y\,z \;=\; n\,(y z + x z + x y).$$

For $n \ge 1$ this says $\dfrac{5}{n} = \dfrac1x + \dfrac1y + \dfrac1z$: divide both sides by $n x y z > 0$. The
integers $x, y, z$ need not be distinct.

## Notes

This is the definition given with the problem (`lean/FiveOverN/Solvable.lean`), in the form with denominators
cleared, so that everything is a statement about natural numbers. With this form $0$ is not solvable.
