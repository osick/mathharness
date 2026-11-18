---
kind: lemma
title: Integers congruent to 2 modulo 3 are solvable
lean: ErdosStraus.two_mod_three
---
Every integer $n \ge 2$ with $n \equiv 2 \pmod 3$ is [[solvable]].

## Proof
Write $n = 3k + 2$ with $k \ge 0$. Then

$$\frac{1}{n} + \frac{1}{k+1} + \frac{1}{n(k+1)} = \frac{(k+1) + n + 1}{n(k+1)} = \frac{4k+4}{n(k+1)} = \frac{4}{n},$$

and $n$, $k+1$, $n(k+1)$ are positive integers.
