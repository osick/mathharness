---
kind: lemma
title: A multiple of a solvable integer is solvable
lean: ErdosStraus.multiples
---
If $n \ge 2$ is [[solvable]] and $k \ge 1$ is an integer, then $kn$ is solvable.

## Proof
Let $4/n = 1/x + 1/y + 1/z$ with positive integers $x, y, z$. Dividing by $k$ gives

$$\frac{4}{kn} = \frac{1}{kx} + \frac{1}{ky} + \frac{1}{kz},$$

and $kx, ky, kz$ are positive integers. Since $kn \ge n \ge 2$, the integer $kn$ is solvable.
