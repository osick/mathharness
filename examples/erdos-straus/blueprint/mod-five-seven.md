---
kind: lemma
title: The classes 2, 3 modulo 5 and 3, 5, 6 modulo 7 inside 1 modulo 24
lean: ErdosStraus.mod_five_seven
---
Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{24}$. If $n \equiv 2$ or $3 \pmod 5$, or if $n \equiv 3$, $5$ or
$6 \pmod 7$, then $n$ is [[solvable]].

## Proof
Since $n \equiv 1 \pmod{24}$ we have $n \equiv 1 \pmod 8$ and $n \equiv 1 \pmod 3$, and $n \ge 25$. In each case
below $k \ge 0$ is an integer, all denominators are visibly positive integers, and the identity is checked by
putting the right-hand side over the stated common denominator.

**Case $n \equiv 3 \pmod 5$.** With $n \equiv 1 \pmod 8$ this gives $n \equiv 33 \pmod{40}$ (Chinese remainder
theorem; $33 \equiv 1 \bmod 8$, $33 \equiv 3 \bmod 5$). Write $n = 40k + 33$, so $n + 7 = 40(k+1)$. Over the
common denominator $10n(k+1)$,
$$\frac{1}{10(k+1)} + \frac{1}{5n(k+1)} + \frac{1}{2n(k+1)} = \frac{n + 2 + 5}{10n(k+1)} = \frac{40(k+1)}{10n(k+1)} = \frac{4}{n}.$$

**Case $n \equiv 2 \pmod 5$.** With $n \equiv 1 \pmod 3$ this gives $n \equiv 7 \pmod{15}$. Write $n = 15k + 7$.
Over the common denominator $4n(2k+1)$,
$$\frac{1}{4n} + \frac{1}{2(2k+1)} + \frac{1}{4n(2k+1)} = \frac{(2k+1) + 2n + 1}{4n(2k+1)},$$
and $(2k+1) + 2n + 1 = 2k + 2 + 30k + 14 = 16(2k+1)$, so the sum is $16/(4n) = 4/n$.

**Case $n \equiv 3 \pmod 7$.** Write $n = 7k + 3$. Over the common denominator $2n(2k+1)$,
$$\frac{1}{2n} + \frac{1}{2k+1} + \frac{1}{2n(2k+1)} = \frac{(2k+1) + 2n + 1}{2n(2k+1)},$$
and $(2k+1) + 2n + 1 = 2k + 2 + 14k + 6 = 8(2k+1)$, so the sum is $8/(2n) = 4/n$.

**Case $n \equiv 6 \pmod 7$.** Write $n = 7k + 6$. Over the common denominator $2n(k+1)$,
$$\frac{1}{2n} + \frac{1}{2(k+1)} + \frac{1}{2n(k+1)} = \frac{(k+1) + n + 1}{2n(k+1)},$$
and $(k+1) + n + 1 = 8k + 8 = 8(k+1)$, so the sum is $8/(2n) = 4/n$.

**Case $n \equiv 5 \pmod 7$.** With $n \equiv 1 \pmod{24}$ this gives $n \equiv 145 \pmod{168}$ ($145 = 6\cdot 24 + 1
= 20 \cdot 7 + 5$). Write $n = 168k + 145$, so $n + 23 = 168(k+1)$. Over the common denominator $42n(k+1)$,
$$\frac{1}{42(k+1)} + \frac{1}{21n(k+1)} + \frac{1}{2n(k+1)} = \frac{n + 2 + 21}{42n(k+1)} = \frac{168(k+1)}{42n(k+1)} = \frac{4}{n}.$$

In every case $4/n$ is a sum of three unit fractions with positive integer denominators.

## Notes
These are Mordell-type identities, proved here directly rather than taken from [[mordell]]. The script
`code/mod57.py` re-checks each identity with exact arithmetic for $k \le 20000$ (a sanity check only).
