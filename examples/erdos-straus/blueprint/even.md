---
kind: lemma
title: Every even integer is solvable
lean: ErdosStraus.even
---
Every even integer $n \ge 2$ is [[solvable]].

## Proof
Write $n = 2m$ with $m \ge 1$. Then

$$\frac{4}{n} = \frac{2}{m} = \frac{1}{m} + \frac{1}{2m} + \frac{1}{2m},$$

because $\frac{1}{2m} + \frac{1}{2m} = \frac{1}{m}$. The denominators $m, 2m, 2m$ are positive integers.
