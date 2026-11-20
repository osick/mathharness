---
kind: lemma
title: Four linear families of solutions
uses: [solvable]
lean: [FiveOverN.familyA, FiveOverN.familyC, FiveOverN.familyB, FiveOverN.familyD]
---
Let $n$ be a positive integer. In each of the following four cases $n$ is solvable ([[solvable]]); all
letters denote natural numbers.

**(A)** $a, b, c, d$ are positive, $a + b = ck$ and $n + k = 5abd$. Then
$$\frac5n = \frac1{abd} + \frac1{acdn} + \frac1{bcdn}.$$

**(C)** $a, b, c, d$ are positive, $a + b = ck$ and $nk + 1 = 5abd$. Then
$$\frac5n = \frac1{abdn} + \frac1{acd} + \frac1{bcd}.$$

**(B)** $w, s$ are positive, $w = e_1 f_1 = e_2 f_2$ and $e_1 + n e_2 + s = 5ws$. Then
$$\frac5n = \frac1{nw} + \frac1{s n f_1} + \frac1{s f_2}.$$

**(D)** $x, s$ are positive, $5x = n + m$, $x = e_1 f_1 = e_2 f_2$ and $e_1 + n e_2 = ms$. Then
$$\frac5n = \frac1{x} + \frac1{s n f_1} + \frac1{s f_2}.$$

## Proof
In each case we name the triple $(x, y, z)$, check that its entries are positive, and check the equation
$5xyz = n(yz + xz + xy)$ of [[solvable]]. A product of positive integers is positive, which settles
positivity in (A) and (C). In (B) and (D) the product $e_1 f_1 = e_2 f_2$ is positive (it is $w$,
respectively $x$), so $f_1$ and $f_2$ are positive, and then so are $s n f_1$ and $s f_2$.

**(A)** $(x, y, z) = (abd,\ acdn,\ bcdn)$. Then
$yz + xz + xy = abc^2d^2n^2 + ab^2cd^2n + a^2bcd^2n = abcd^2n\,(cn + b + a)$. With $a + b = ck$ this is
$abc^2d^2n\,(n + k)$, and with $n + k = 5abd$ it is $5a^2b^2c^2d^3n$. So
$n(yz + xz + xy) = 5a^2b^2c^2d^3n^2 = 5 \cdot abd \cdot acdn \cdot bcdn = 5xyz$.

**(C)** $(x, y, z) = (abdn,\ acd,\ bcd)$. Then
$yz + xz + xy = abc^2d^2 + ab^2cd^2n + a^2bcd^2n = abcd^2\,(c + (a + b)n) = abc^2d^2\,(1 + kn)
= 5a^2b^2c^2d^3$, using $a + b = ck$ and then $nk + 1 = 5abd$. So
$n(yz + xz + xy) = 5a^2b^2c^2d^3n = 5 \cdot abdn \cdot acd \cdot bcd = 5xyz$.

**(B)** $(x, y, z) = (nw,\ s n f_1,\ s f_2)$. Rewriting $w = e_1 f_1$ in the product $xz$ and
$w = e_2 f_2$ in the product $xy$,
$yz + xz + xy = s^2 n f_1 f_2 + nw \cdot s f_2 + nw \cdot s n f_1
= s^2 n f_1 f_2 + n e_1 f_1 \cdot s f_2 + n e_2 f_2 \cdot s n f_1 = s n f_1 f_2\,(s + e_1 + n e_2)$.
By hypothesis $s + e_1 + n e_2 = 5ws$, so
$n(yz + xz + xy) = 5 w s^2 n^2 f_1 f_2 = 5 \cdot nw \cdot s n f_1 \cdot s f_2 = 5xyz$.

**(D)** $(x, y, z) = (x,\ s n f_1,\ s f_2)$. Rewriting $x = e_1 f_1$ in the product $xz$ and
$x = e_2 f_2$ in the product $xy$,
$yz + xz + xy = s^2 n f_1 f_2 + e_1 f_1 \cdot s f_2 + e_2 f_2 \cdot s n f_1 = s f_1 f_2\,(s n + e_1 + n e_2)$.
With $e_1 + n e_2 = ms$ this is $s^2 f_1 f_2\,(n + m) = 5 x s^2 f_1 f_2$, by $5x = n + m$. So
$n(yz + xz + xy) = 5 x s^2 n f_1 f_2 = 5 \cdot x \cdot s n f_1 \cdot s f_2 = 5xyz$.

## Notes
The four families are the two classical types of solutions, each cut in two ways. In (A) and (B) the number
$n$ divides two of the three denominators, in (C) and (D) one. (For a prime $n \ne 5$ every solution should
have one of these shapes; that is the heuristic behind the choice, it is not proved here and nothing uses
it.) What makes the lemma useful is that in each family the certificate is *linear* in $n$ once the small
parameters are fixed:

- (A) with $a, b, k$ fixed, $k \mid a + b$: all $n \equiv -k \pmod{5ab}$;
- (C) with $a, b, k$ fixed, $k \mid a + b$: all $n$ with $nk \equiv -1 \pmod{5ab}$;
- (B) with $w, e_1, e_2$ fixed, $e_1, e_2 \mid w$: all $n$ with $e_1 + n e_2 \equiv 0 \pmod{5w - 1}$;
- (D) with $m, e_1, e_2$ fixed: all $n \equiv -m \pmod{5 e_1 e_2}$ with $e_1 + n e_2 \equiv 0 \pmod m$
  ($e_1, e_2$ coprime).

The Lean lemmas ask for exactly the positivity that is listed; the positivity of the other letters follows.
