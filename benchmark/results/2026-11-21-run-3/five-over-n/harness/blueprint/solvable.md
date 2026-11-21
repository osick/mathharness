---
kind: definition
title: Solvable integers
lean: FiveOverN.Solvable
---
A positive integer $n$ is *solvable* if there are positive integers $x, y, z$ (not necessarily distinct) with

$$5xyz = n\,(yz + xz + xy).$$

For positive integers $n, x, y, z$ this equation is the equation $\dfrac5n = \dfrac1x + \dfrac1y + \dfrac1z$
multiplied by $nxyz > 0$, so $n$ is solvable exactly when $\dfrac5n$ is a sum of three unit fractions.

## Notes
This is the definition given with the problem (`lean/FiveOverN/Solvable.lean`), in the form with denominators
cleared, so that every statement of the blueprint is an equation between natural numbers. The Lean definition
is stated for every natural number $n$; for $n = 0$ it is false, because $5xyz > 0$.
