---
kind: lemma
title: Integers congruent to 3 modulo 4 are solvable
lean: ErdosStraus.three_mod_four
---
Every integer $n \ge 3$ with $n \equiv 3 \pmod 4$ is [[solvable]].

## Proof
Write $n = 4k + 3$ with $k \ge 0$. Then $4(k+1) - n = 1$, so

$$\frac{4}{n} - \frac{1}{k+1} = \frac{4(k+1) - n}{n(k+1)} = \frac{1}{n(k+1)}.$$

Splitting $\frac{1}{k+1} = \frac{1}{2(k+1)} + \frac{1}{2(k+1)}$ gives

$$\frac{4}{n} = \frac{1}{2(k+1)} + \frac{1}{2(k+1)} + \frac{1}{n(k+1)},$$

with three positive integer denominators.
