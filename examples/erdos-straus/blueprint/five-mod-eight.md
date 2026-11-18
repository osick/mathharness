---
kind: lemma
title: Integers congruent to 5 modulo 8 are solvable
lean: ErdosStraus.five_mod_eight
---
Every integer $n \ge 5$ with $n \equiv 5 \pmod 8$ is [[solvable]].

## Proof
Write $n = 8k + 5$ with $k \ge 0$. Then $8(k+1) - n = 3$, so

$$\frac{4}{n} - \frac{1}{2(k+1)} = \frac{8(k+1) - n}{2n(k+1)} = \frac{3}{2n(k+1)} = \frac{1}{n(k+1)} + \frac{1}{2n(k+1)}.$$

Hence $\frac{4}{n} = \frac{1}{2(k+1)} + \frac{1}{n(k+1)} + \frac{1}{2n(k+1)}$ with positive integer denominators.
