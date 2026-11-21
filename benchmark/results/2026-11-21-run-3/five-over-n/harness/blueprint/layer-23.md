---
kind: proposition
title: The class 1 modulo 2730, outside 1, 4, 6 and 12 modulo 23
lean: [FiveOverN.layer_23, FiveOverN.mod_23_0, FiveOverN.mod_8970_8581, FiveOverN.mod_690_601, FiveOverN.mod_115_51, FiveOverN.mod_690_421, FiveOverN.mod_345_31, FiveOverN.mod_115_101, FiveOverN.mod_690_631, FiveOverN.mod_690_241, FiveOverN.mod_2415_841, FiveOverN.mod_115_106, FiveOverN.mod_115_61, FiveOverN.mod_690_361, FiveOverN.mod_115_86, FiveOverN.mod_115_41, FiveOverN.mod_115_111, FiveOverN.mod_115_66, FiveOverN.mod_690_481, FiveOverN.mod_115_91]
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{2730}$ and $n \not\equiv 1, 4, 6, 12 \pmod{23}$ is
[[solvable]]. Here $2730 = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 13$.

## Proof
Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{2730}$ and $n \not\equiv 1, 4, 6, 12 \pmod{23}$, and let
$k$ be the residue of $n$ modulo 23. Then $k$ is one of the nineteen numbers

$$0, \quad 2, 3, 5, 7, 8, 9, 10, 11, \quad 13, 14, 15, 16, 17, 18, 19, 20, 21, 22 ,$$

namely the numbers $0, \dots, 22$ without $1, 4, 6, 12$. The proof has three steps. Step 0 treats $k = 0$.
Step 1 shows that for $k \ne 0$ the number $n$ lies in one of the eighteen residue classes

$$8581 \bmod 8970, \quad 601 \bmod 690, \quad 51 \bmod 115, \quad 421 \bmod 690, \quad 31 \bmod 345, \quad
101 \bmod 115,$$
$$631 \bmod 690, \quad 241 \bmod 690, \quad 841 \bmod 2415, \quad 106 \bmod 115, \quad 61 \bmod 115, \quad
361 \bmod 690,$$
$$86 \bmod 115, \quad 41 \bmod 115, \quad 111 \bmod 115, \quad 66 \bmod 115, \quad 481 \bmod 690, \quad
91 \bmod 115 .$$

Step 2 shows that every integer $n \ge 2$ in one of these eighteen classes is solvable (with no further
hypothesis on $n$). The three steps together are the statement.

**Step 0: the multiples of 23.** Let $k = 0$, that is $n = 23j$ with an integer $j$; since $n > 0$, we have
$j \ge 1$. First, $23$ itself is solvable by the triple $(5, 58, 6670)$:

$$5 \cdot 5 \cdot 58 \cdot 6670 = 25 \cdot 386860 = 9671500, \qquad
23 \cdot (58 \cdot 6670 + 5 \cdot 6670 + 5 \cdot 58) = 23 \cdot (386860 + 33350 + 290) = 23 \cdot 420500 = 9671500 .$$

Now put $X = 5j$, $Y = 58j$, $Z = 6670j$. These are positive integers, because $j \ge 1$. Each of the
products $YZ$, $XZ$, $XY$ carries the factor $j^2$, and $XYZ$ carries the factor $j^3$, so

$$5XYZ = j^3 \cdot 9671500 = j^3 \cdot 23 \cdot 420500 = 23j \cdot j^2 \cdot 420500 = n\,(YZ + XZ + XY) .$$

So $n$ is [[solvable]]. (This step uses neither $n \equiv 1 \pmod{2730}$ nor $n \ge 2$ beyond $n > 0$.)

**Step 1: the eighteen classes.** Let $k \ne 0$. Each of $5, 15, 30, 105, 390$ divides
$2730 = 5 \cdot 546 = 15 \cdot 182 = 30 \cdot 91 = 105 \cdot 26 = 390 \cdot 7$, so $n \equiv 1$ modulo each
of these five numbers; and none of them is divisible by the prime 23 (their prime factors are among
$2, 3, 5, 7, 13$), so each is coprime to 23. For each of the eighteen values of $k$ the table below names a
number $m \in \{5, 15, 30, 105, 390\}$ and a number $r$ with $r \equiv k \pmod{23}$ and
$r \equiv 1 \pmod m$; both congruences are shown by writing $r$ out. Then $n - r$ is divisible by 23
(because $n \equiv k \equiv r$) and by $m$ (because $n \equiv 1 \equiv r$), hence, as $23$ and $m$ are
coprime, by $M = 23m$: so $n \equiv r \pmod M$.

| $k = n \bmod 23$ | $m$ | $r$ | $r \equiv k \pmod{23}$ | $r \equiv 1 \pmod m$ | class of $n$ |
|---|---|---|---|---|---|
| 2 | 390 | 8581 | $8581 = 373 \cdot 23 + 2$ | $8581 = 22 \cdot 390 + 1$ | $8581 \bmod 8970$ |
| 3 | 30 | 601 | $601 = 26 \cdot 23 + 3$ | $601 = 20 \cdot 30 + 1$ | $601 \bmod 690$ |
| 5 | 5 | 51 | $51 = 2 \cdot 23 + 5$ | $51 = 10 \cdot 5 + 1$ | $51 \bmod 115$ |
| 7 | 30 | 421 | $421 = 18 \cdot 23 + 7$ | $421 = 14 \cdot 30 + 1$ | $421 \bmod 690$ |
| 8 | 15 | 31 | $31 = 1 \cdot 23 + 8$ | $31 = 2 \cdot 15 + 1$ | $31 \bmod 345$ |
| 9 | 5 | 101 | $101 = 4 \cdot 23 + 9$ | $101 = 20 \cdot 5 + 1$ | $101 \bmod 115$ |
| 10 | 30 | 631 | $631 = 27 \cdot 23 + 10$ | $631 = 21 \cdot 30 + 1$ | $631 \bmod 690$ |
| 11 | 30 | 241 | $241 = 10 \cdot 23 + 11$ | $241 = 8 \cdot 30 + 1$ | $241 \bmod 690$ |
| 13 | 105 | 841 | $841 = 36 \cdot 23 + 13$ | $841 = 8 \cdot 105 + 1$ | $841 \bmod 2415$ |
| 14 | 5 | 106 | $106 = 4 \cdot 23 + 14$ | $106 = 21 \cdot 5 + 1$ | $106 \bmod 115$ |
| 15 | 5 | 61 | $61 = 2 \cdot 23 + 15$ | $61 = 12 \cdot 5 + 1$ | $61 \bmod 115$ |
| 16 | 30 | 361 | $361 = 15 \cdot 23 + 16$ | $361 = 12 \cdot 30 + 1$ | $361 \bmod 690$ |
| 17 | 5 | 86 | $86 = 3 \cdot 23 + 17$ | $86 = 17 \cdot 5 + 1$ | $86 \bmod 115$ |
| 18 | 5 | 41 | $41 = 1 \cdot 23 + 18$ | $41 = 8 \cdot 5 + 1$ | $41 \bmod 115$ |
| 19 | 5 | 111 | $111 = 4 \cdot 23 + 19$ | $111 = 22 \cdot 5 + 1$ | $111 \bmod 115$ |
| 20 | 5 | 66 | $66 = 2 \cdot 23 + 20$ | $66 = 13 \cdot 5 + 1$ | $66 \bmod 115$ |
| 21 | 30 | 481 | $481 = 20 \cdot 23 + 21$ | $481 = 16 \cdot 30 + 1$ | $481 \bmod 690$ |
| 22 | 5 | 91 | $91 = 3 \cdot 23 + 22$ | $91 = 18 \cdot 5 + 1$ | $91 \bmod 115$ |

In every row $M = 23m$: $8970 = 23 \cdot 390$, $690 = 23 \cdot 30$, $115 = 23 \cdot 5$,
$345 = 23 \cdot 15$ and $2415 = 23 \cdot 105$.

**Step 2: each of the eighteen classes is solvable.** Let $M$ and $r$ be the modulus and the residue of one
of the eighteen classes, and let $n \ge 2$ be an integer with $n \equiv r \pmod M$. Write $n = Mt + r$ with
an integer $t$. Since $0 < r < M$ and $n > 0$, we have $Mt = n - r > -M$, so $t > -1$, that is $t \ge 0$.

In each class we name positive integers $a$ and $x$ with $5x = n + a$ and two positive divisors $d_1, d_2$
of $nx$ with $a \mid d_1 + d_2$. As $n \ge 2$ and $a \ge 1$ are positive, [[divisor-pair]] applies and gives
that $x$, $y = (nx/d_1)\,s$ and $z = (nx/d_2)\,s$, with $s = (d_1 + d_2)/a$, are positive integers with
$5xyz = n\,(yz + xz + xy)$; so $n$ is [[solvable]]. In every class $x$, $d_1$, $d_2$ are positive because
$t \ge 0$ and $n > 0$.

- *The class $8581 \bmod 8970$: $n = 8970t + 8581$.* Take $a = 299$ and $x = 1794t + 1776 = 6(299t + 296)$;
  then $5x = 8970t + 8880 = n + 299$. Take $d_1 = x/6 = 299t + 296$ and $d_2 = 3$. Both divide $nx$, because
  both divide $x = 6(299t + 296)$. Their sum is
  $$d_1 + d_2 = 299t + 299 = 299\,(t + 1).$$
  So $s = t + 1$, and
  $$y = \frac{nx}{x/6}\,s = 6\,n\,(t + 1), \qquad z = \frac{nx}{3}\,s = 2\,n\,(299t + 296)(t + 1).$$
- *The class $601 \bmod 690$: $n = 690t + 601$.* Take $a = 69$ and $x = 138t + 134 = 2(69t + 67)$; then
  $5x = 690t + 670 = n + 69$. Take $d_1 = 2$ and $d_2 = x/2 = 69t + 67$. Both divide $nx$, because both
  divide $x = 2(69t + 67)$. Their sum is
  $$d_1 + d_2 = 69t + 69 = 69\,(t + 1).$$
  So $s = t + 1$, and
  $$y = \frac{nx}{2}\,s = n\,(69t + 67)(t + 1), \qquad z = \frac{nx}{x/2}\,s = 2\,n\,(t + 1).$$
- *The class $51 \bmod 115$: $n = 115t + 51$.* Take $a = 294$ and $x = 23(t+3)$; then
  $5x = 115t + 345 = n + 294$. Take $d_1 = t + 3$ and $d_2 = 23n$. Both divide $nx$: $t + 3$ divides
  $x = 23(t+3)$, and $23n$ divides $nx$ because $23 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 3) + (2645t + 1173) = 2646t + 1176 = 294\,(9t + 4),$$
  since $294 \cdot 9 = 2646$ and $294 \cdot 4 = 1176$. So $s = 9t + 4$, and
  $$y = \frac{nx}{t+3}\,s = 23\,n\,(9t + 4), \qquad z = \frac{nx}{23n}\,s = \frac{x}{23}\,s = (t+3)(9t+4).$$
- *The class $421 \bmod 690$: $n = 690t + 421$.* Take $a = 269$ and $x = 138(t+1)$; then
  $5x = 690t + 690 = n + 269$. Take $d_1 = t + 1$ and $d_2 = 23n$. Both divide $nx$: $t + 1$ divides
  $x = 138(t+1)$, and $23n$ divides $nx$ because $23 \mid x = 23 \cdot 6(t+1)$. Their sum is
  $$d_1 + d_2 = (t + 1) + (15870t + 9683) = 15871t + 9684 = 269\,(59t + 36),$$
  since $269 \cdot 59 = 15871$ and $269 \cdot 36 = 9684$. So $s = 59t + 36$, and
  $$y = \frac{nx}{t+1}\,s = 138\,n\,(59t + 36), \qquad z = \frac{nx}{23n}\,s = \frac{x}{23}\,s = 6(t+1)(59t+36).$$
- *The class $31 \bmod 345$: $n = 345t + 31$.* Take $a = 69$ and $x = 69t + 20$; then
  $5x = 345t + 100 = n + 69$. Take $d_1 = 1$ and $d_2 = nx$, positive divisors of $nx$. Now
  $$nx = (345t + 31)(69t + 20) = 23805t^2 + 6900t + 2139t + 620 = 23805t^2 + 9039t + 620,$$
  so
  $$d_1 + d_2 = 23805t^2 + 9039t + 621 = 69\,(345t^2 + 131t + 9),$$
  since $69 \cdot 345 = 23805$, $69 \cdot 131 = 9039$ and $69 \cdot 9 = 621$. So $s = 345t^2 + 131t + 9$, and
  $$y = nx\,s = n\,(69t + 20)(345t^2 + 131t + 9), \qquad z = \frac{nx}{nx}\,s = s = 345t^2 + 131t + 9.$$
- *The class $101 \bmod 115$: $n = 115t + 101$.* Take $a = 14$ and $x = 23(t+1)$; then
  $5x = 115t + 115 = n + 14$. Take $d_1 = t + 1$ and $d_2 = 23n$. Both divide $nx$: $t + 1$ divides
  $x = 23(t+1)$, and $23n$ divides $nx$ because $23 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 1) + (2645t + 2323) = 2646t + 2324 = 14\,(189t + 166),$$
  since $14 \cdot 189 = 2646$ and $14 \cdot 166 = 2324$. So $s = 189t + 166$, and
  $$y = \frac{nx}{t+1}\,s = 23\,n\,(189t + 166), \qquad z = \frac{nx}{23n}\,s = \frac{x}{23}\,s = (t+1)(189t+166).$$
- *The class $631 \bmod 690$: $n = 690t + 631$.* Take $a = 59$ and $x = 138(t+1)$; then
  $5x = 690t + 690 = n + 59$. Take $d_1 = t + 1$ and $d_2 = 23n$. Both divide $nx$: $t + 1$ divides
  $x = 138(t+1)$, and $23n$ divides $nx$ because $23 \mid x = 23 \cdot 6(t+1)$. Their sum is
  $$d_1 + d_2 = (t + 1) + (15870t + 14513) = 15871t + 14514 = 59\,(269t + 246),$$
  since $59 \cdot 269 = 15871$ and $59 \cdot 246 = 14514$. So $s = 269t + 246$, and
  $$y = \frac{nx}{t+1}\,s = 138\,n\,(269t + 246), \qquad z = \frac{nx}{23n}\,s = \frac{x}{23}\,s = 6(t+1)(269t+246).$$
- *The class $241 \bmod 690$: $n = 690t + 241$.* Take $a = 69$ and $x = 138t + 62 = 2(69t + 31)$; then
  $5x = 690t + 310 = n + 69$. Take $d_1 = 1$ and $d_2 = 2n$. Both divide $nx$: the first trivially, the
  second because $2 \mid x$. Their sum is
  $$d_1 + d_2 = 1 + (1380t + 482) = 1380t + 483 = 69\,(20t + 7),$$
  since $69 \cdot 20 = 1380$ and $69 \cdot 7 = 483$. So $s = 20t + 7$, and
  $$y = nx\,s = n\,(138t + 62)(20t + 7), \qquad z = \frac{nx}{2n}\,s = \frac{x}{2}\,s = (69t + 31)(20t + 7).$$
- *The class $841 \bmod 2415$: $n = 2415t + 841$.* Take $a = 69$ and $x = 483t + 182 = 7(69t + 26)$; then
  $5x = 2415t + 910 = n + 69$. Take $d_1 = 7$ and $d_2 = nx/7 = n(69t + 26)$. Both divide $nx$: the first
  because $7 \mid x$, the second because $nx = 7 \cdot n(69t + 26)$. Now
  $$n\,(69t + 26) = (2415t + 841)(69t + 26) = 166635t^2 + 62790t + 58029t + 21866 = 166635t^2 + 120819t + 21866,$$
  so
  $$d_1 + d_2 = 166635t^2 + 120819t + 21873 = 69\,(2415t^2 + 1751t + 317),$$
  since $69 \cdot 2415 = 166635$, $69 \cdot 1751 = 120819$ and $69 \cdot 317 = 21873$. So
  $s = 2415t^2 + 1751t + 317$, and
  $$y = \frac{nx}{7}\,s = n\,(69t + 26)(2415t^2 + 1751t + 317), \qquad z = \frac{nx}{nx/7}\,s = 7s = 7\,(2415t^2 + 1751t + 317).$$
- *The class $106 \bmod 115$: $n = 115t + 106$.* Take $a = 9$ and $x = 23(t+1)$; then
  $5x = 115t + 115 = n + 9$. Take $d_1 = t + 1$ and $d_2 = 23n$. Both divide $nx$: $t + 1$ divides
  $x = 23(t+1)$, and $23n$ divides $nx$ because $23 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 1) + (2645t + 2438) = 2646t + 2439 = 9\,(294t + 271),$$
  since $9 \cdot 294 = 2646$ and $9 \cdot 271 = 2439$. So $s = 294t + 271$, and
  $$y = \frac{nx}{t+1}\,s = 23\,n\,(294t + 271), \qquad z = \frac{nx}{23n}\,s = \frac{x}{23}\,s = (t+1)(294t+271).$$
- *The class $61 \bmod 115$: $n = 115t + 61$.* Take $a = 54$ and $x = 23(t+1)$; then
  $5x = 115t + 115 = n + 54$. Take $d_1 = t + 1$ and $d_2 = 23n$. Both divide $nx$: $t + 1$ divides
  $x = 23(t+1)$, and $23n$ divides $nx$ because $23 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 1) + (2645t + 1403) = 2646t + 1404 = 54\,(49t + 26),$$
  since $54 \cdot 49 = 2646$ and $54 \cdot 26 = 1404$. So $s = 49t + 26$, and
  $$y = \frac{nx}{t+1}\,s = 23\,n\,(49t + 26), \qquad z = \frac{nx}{23n}\,s = \frac{x}{23}\,s = (t+1)(49t+26).$$
- *The class $361 \bmod 690$: $n = 690t + 361$.* Take $a = 69$ and $x = 138t + 86 = 2(69t + 43)$; then
  $5x = 690t + 430 = n + 69$. Take $d_1 = 2$ and $d_2 = nx/2 = n(69t + 43)$. Both divide $nx$: the first
  because $2 \mid x$, the second because $nx = 2 \cdot n(69t + 43)$. Now
  $$n\,(69t + 43) = (690t + 361)(69t + 43) = 47610t^2 + 29670t + 24909t + 15523 = 47610t^2 + 54579t + 15523,$$
  so
  $$d_1 + d_2 = 47610t^2 + 54579t + 15525 = 69\,(690t^2 + 791t + 225),$$
  since $69 \cdot 690 = 47610$, $69 \cdot 791 = 54579$ and $69 \cdot 225 = 15525$. So
  $s = 690t^2 + 791t + 225$, and
  $$y = \frac{nx}{2}\,s = n\,(69t + 43)(690t^2 + 791t + 225), \qquad z = \frac{nx}{nx/2}\,s = 2s = 2\,(690t^2 + 791t + 225).$$
- *The class $86 \bmod 115$: $n = 115t + 86$.* Take $a = 29$ and $x = 23(t+1)$; then
  $5x = 115t + 115 = n + 29$. Take $d_1 = t + 1$ and $d_2 = n$. Both divide $nx$: $t + 1$ divides
  $x = 23(t+1)$, and $n$ divides $nx$ trivially. Their sum is
  $$d_1 + d_2 = (t + 1) + (115t + 86) = 116t + 87 = 29\,(4t + 3),$$
  since $29 \cdot 4 = 116$ and $29 \cdot 3 = 87$. So $s = 4t + 3$, and
  $$y = \frac{nx}{t+1}\,s = 23\,n\,(4t + 3), \qquad z = \frac{nx}{n}\,s = x\,s = 23(t+1)(4t+3).$$
- *The class $41 \bmod 115$: $n = 115t + 41$.* Take $a = 189$ and $x = 23(t+2)$; then
  $5x = 115t + 230 = n + 189$. Take $d_1 = t + 2$ and $d_2 = 23n$. Both divide $nx$: $t + 2$ divides
  $x = 23(t+2)$, and $23n$ divides $nx$ because $23 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 2) + (2645t + 943) = 2646t + 945 = 189\,(14t + 5),$$
  since $189 \cdot 14 = 2646$ and $189 \cdot 5 = 945$. So $s = 14t + 5$, and
  $$y = \frac{nx}{t+2}\,s = 23\,n\,(14t + 5), \qquad z = \frac{nx}{23n}\,s = \frac{x}{23}\,s = (t+2)(14t+5).$$
- *The class $111 \bmod 115$: $n = 115t + 111$.* Take $a = 4$ and $x = 23(t+1)$; then
  $5x = 115t + 115 = n + 4$. Take $d_1 = 1$ and $d_2 = 23$. Both divide $nx$: the first trivially, the
  second because $23 \mid x$. Their sum is $24 = 4 \cdot 6$, so $s = 6$, and
  $$y = 6nx = 138\,n\,(t + 1), \qquad z = \frac{nx}{23} \cdot 6 = 6\,n\,(t + 1).$$
- *The class $66 \bmod 115$: $n = 115t + 66$.* Take $a = 49$ and $x = 23(t+1)$; then
  $5x = 115t + 115 = n + 49$. Take $d_1 = t + 1$ and $d_2 = 23n$. Both divide $nx$: $t + 1$ divides
  $x = 23(t+1)$, and $23n$ divides $nx$ because $23 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 1) + (2645t + 1518) = 2646t + 1519 = 49\,(54t + 31),$$
  since $49 \cdot 54 = 2646$ and $49 \cdot 31 = 1519$. So $s = 54t + 31$, and
  $$y = \frac{nx}{t+1}\,s = 23\,n\,(54t + 31), \qquad z = \frac{nx}{23n}\,s = \frac{x}{23}\,s = (t+1)(54t+31).$$
- *The class $481 \bmod 690$: $n = 690t + 481$.* Take $a = 69$ and $x = 138t + 110 = 2(69t + 55)$; then
  $5x = 690t + 550 = n + 69$. Take $d_1 = 2$ and $d_2 = n$. Both divide $nx$: the first because
  $2 \mid x$, the second trivially. Their sum is
  $$d_1 + d_2 = 690t + 483 = 69\,(10t + 7),$$
  since $69 \cdot 10 = 690$ and $69 \cdot 7 = 483$. So $s = 10t + 7$, and
  $$y = \frac{nx}{2}\,s = n\,(69t + 55)(10t + 7), \qquad z = \frac{nx}{n}\,s = x\,s = (138t + 110)(10t + 7).$$
- *The class $91 \bmod 115$: $n = 115t + 91$.* Take $a = 24$ and $x = 23(t+1)$; then
  $5x = 115t + 115 = n + 24$. Take $d_1 = 1$ and $d_2 = 23$. Both divide $nx$: the first trivially, the
  second because $23 \mid x$. Their sum is $24 = 24 \cdot 1$, so $s = 1$, and
  $$y = nx = 23\,n\,(t + 1), \qquad z = \frac{nx}{23} = n\,(t + 1).$$

The eighteen triples, for $n = Mt + r$ with $t \ge 0$:

| class of $n$ | $a$ | $x$ | $s$ | $y$ | $z$ |
|---|---|---|---|---|---|
| $8581 \bmod 8970$ | 299 | $1794t+1776$ | $t+1$ | $6ns$ | $2n(299t+296)s$ |
| $601 \bmod 690$ | 69 | $138t+134$ | $t+1$ | $n(69t+67)s$ | $2ns$ |
| $51 \bmod 115$ | 294 | $23(t+3)$ | $9t+4$ | $23ns$ | $(t+3)s$ |
| $421 \bmod 690$ | 269 | $138(t+1)$ | $59t+36$ | $138ns$ | $6(t+1)s$ |
| $31 \bmod 345$ | 69 | $69t+20$ | $345t^2+131t+9$ | $nxs$ | $s$ |
| $101 \bmod 115$ | 14 | $23(t+1)$ | $189t+166$ | $23ns$ | $(t+1)s$ |
| $631 \bmod 690$ | 59 | $138(t+1)$ | $269t+246$ | $138ns$ | $6(t+1)s$ |
| $241 \bmod 690$ | 69 | $138t+62$ | $20t+7$ | $nxs$ | $(69t+31)s$ |
| $841 \bmod 2415$ | 69 | $483t+182$ | $2415t^2+1751t+317$ | $n(69t+26)s$ | $7s$ |
| $106 \bmod 115$ | 9 | $23(t+1)$ | $294t+271$ | $23ns$ | $(t+1)s$ |
| $61 \bmod 115$ | 54 | $23(t+1)$ | $49t+26$ | $23ns$ | $(t+1)s$ |
| $361 \bmod 690$ | 69 | $138t+86$ | $690t^2+791t+225$ | $n(69t+43)s$ | $2s$ |
| $86 \bmod 115$ | 29 | $23(t+1)$ | $4t+3$ | $23ns$ | $23(t+1)s$ |
| $41 \bmod 115$ | 189 | $23(t+2)$ | $14t+5$ | $23ns$ | $(t+2)s$ |
| $111 \bmod 115$ | 4 | $23(t+1)$ | $6$ | $138n(t+1)$ | $6n(t+1)$ |
| $66 \bmod 115$ | 49 | $23(t+1)$ | $54t+31$ | $23ns$ | $(t+1)s$ |
| $481 \bmod 690$ | 69 | $138t+110$ | $10t+7$ | $n(69t+55)s$ | $(138t+110)s$ |
| $91 \bmod 115$ | 24 | $23(t+1)$ | $1$ | $23n(t+1)$ | $n(t+1)$ |

**The Lean form.** There are twenty Lean theorems. `layer_23` is the statement itself: for a natural
number $n$ with $2 \le n$, $n \bmod 2730 = 1$ and $n \bmod 23 \notin \{1, 4, 6, 12\}$ (four hypotheses
$n \bmod 23 \ne 1$, $\ne 4$, $\ne 6$, $\ne 12$), the number $n$ is solvable. It is proved as in Step 1, by
reducing to the other nineteen. `mod_23_0` is Step 0: if $2 \le n$ and $n \bmod 23 = 0$, then $n$ is
solvable, by the triple $(5j, 58j, 6670j)$ for $n = 23j$. The remaining eighteen are Step 2, one theorem for
each class, named `mod_8970_8581`, `mod_690_601`, `mod_115_51`, `mod_690_421`, `mod_345_31`, `mod_115_101`,
`mod_690_631`, `mod_690_241`, `mod_2415_841`, `mod_115_106`, `mod_115_61`, `mod_690_361`, `mod_115_86`,
`mod_115_41`, `mod_115_111`, `mod_115_66`, `mod_690_481` and `mod_115_91`: if $2 \le n$ and
$n \bmod M = r$, then $n$ is solvable. Each is proved by giving the triple $x, y, z$ of the table directly,
written in $t = \lfloor n/M \rfloor$, without passing through the divisor-pair lemma.

## Notes
The eighteen classes hold for every $n \ge 2$ in them, not only for $n \equiv 1 \pmod{2730}$; nine of them
are classes modulo $115 = 5 \cdot 23$ and contain even $n$ and multiples of 3 as well (for example
$n = 86$: $\tfrac{5}{86} = \tfrac{1}{23} + \tfrac{1}{5934} + \tfrac{1}{69}$). The hypothesis
$n \equiv 1 \pmod{2730}$ is used through the divisors $5, 15, 30, 105, 390$ of 2730 only. The residue 2
modulo 23 is the one that uses the prime 13: its class is modulo $8970 = 390 \cdot 23$ and the identity has
$a = 299 = 13 \cdot 23$. The residue 13 uses the prime 7 (class modulo $2415 = 105 \cdot 23$). (These are
the classes the search proposed; it is not shown that no identity exists on a class with a smaller modulus.)
The nineteen Lean theorems `mod_M_r` are results in the form the problem asks for.

Where the identities come from. In ten of the classes $a$ does not divide the modulus: there $d_1 = x/c$
and $d_2 = c'n$, so that $5c\,(d_1 + d_2) = (1 + 5cc')\,n + a$, and $a$ is a divisor of $1 + 5cc'$ with
$a \equiv 4 \pmod 5$. The number $1 + 5 \cdot 23 \cdot 23 = 2646 = 2 \cdot 3^3 \cdot 7^2$ has six such
divisors, $9, 14, 49, 54, 189, 294$, and each gives one class modulo 115: the residues
$14, 9, 20, 15, 18, 5$ modulo 23. The number $1 + 5 \cdot 138 \cdot 23 = 15871 = 59 \cdot 269$ gives
$a = 59$ and $a = 269$ (residues 10 and 7), and $1 + 5 \cdot 23 \cdot 1 = 116 = 4 \cdot 29$ gives $a = 29$
(residue 17). In the other eight classes $a$ is $4$, $24$, $69 = 3 \cdot 23$ or $299 = 13 \cdot 23$ and the
divisibility $a \mid d_1 + d_2$ holds because of the residue of $n$ modulo $a$ (for $a = 4$ and $a = 24$:
because $d_1 + d_2 = 24$).

What it leaves. For the residues $4$, $6$ and $12$ modulo 23 the search (`code/explore_layers_next.py`,
exploration: every $a \le 20000$, the class of $n$ taken modulo $6404580 = 278460 \cdot 23$) finds no
identity, and for the residue 1 there is none by Schinzel's theorem (quoted in the notes of the statement on
the class 1 modulo 278460).
Stewart's list, as far as the fragments in `refs/stewart-1964-theory-of-numbers.md` show it, has
$K \equiv 0, 12, 18, 20, 22 \pmod{23}$ resisting for $n = 278460K + 1$; since $278460 \equiv -1 \pmod{23}$
this is $n \equiv 1, 12, 6, 4, 2 \pmod{23}$. So this layer covers one residue more than that list, the
residue 2, by the class $8581 \bmod 8970$.

The table was found by the search in `code/layer23_candidates.py` (for each residue the identities with the
smallest modulus); `code/check_layer23.py` tries to break Step 0, Step 1 and Step 2 by exact arithmetic
(exploration, not part of the proof). Why 23 and not 11 or 19: among the further moduli tried
(`code/explore_layers_next.py`: $25, 49, 11, 19, 23, 29, 31, 37, 41, 43, 47$) it is the one that leaves the
smallest part of the class 1 modulo 278460 to the primes, 4 of 22 classes; 43 leaves 13 of 42, 29 leaves 10
of 28, 19 leaves 7 of 18, and 11 leaves 6 of 10.
