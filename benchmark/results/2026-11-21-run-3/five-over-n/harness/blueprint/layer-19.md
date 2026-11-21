---
kind: proposition
title: The class 1 modulo 278460, twelve residues modulo 19 and ten pairs of residues modulo 23 and 19
lean: [FiveOverN.layer_19, FiveOverN.mod_19_0, FiveOverN.mod_190_41, FiveOverN.mod_95_61, FiveOverN.mod_95_81, FiveOverN.mod_380_101, FiveOverN.mod_190_161, FiveOverN.mod_380_241, FiveOverN.mod_95_71, FiveOverN.mod_95_91, FiveOverN.mod_190_111, FiveOverN.mod_190_131, FiveOverN.mod_95_56, FiveOverN.mod_4370_2971, FiveOverN.mod_15295_9871, FiveOverN.mod_4370_3431, FiveOverN.mod_8740_1361, FiveOverN.mod_15295_14841, FiveOverN.mod_91770_13231, FiveOverN.mod_170430_67471, FiveOverN.mod_6555_4681, FiveOverN.mod_511290_273781, FiveOverN.mod_8740_7441]
---
Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{278460}$, let $k$ be the residue of $n$ modulo 23 and
let $\rho$ be the residue of $n$ modulo 19. If

- (A) $\rho$ is one of the twelve numbers $0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18$, or
- (B) $(k, \rho)$ is one of the ten pairs
  $(4, 7)$, $(4, 10)$, $(4, 11)$, $(4, 12)$, $(6, 2)$, $(6, 7)$, $(12, 2)$, $(12, 7)$, $(12, 10)$, $(12, 12)$,

then $n$ is [[solvable]]. Here $278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$.

## Proof
Let $n$, $k$, $\rho$ be as in the statement, and let (A) or (B) hold. The proof has three steps. Step 0
treats $\rho = 0$. Step 1 shows that otherwise $n$ lies in one of twenty-one residue classes: eleven for the
residues $\rho \ne 0$ of (A),

$$41 \bmod 190, \quad 61 \bmod 95, \quad 81 \bmod 95, \quad 101 \bmod 380, \quad 161 \bmod 190, \quad
241 \bmod 380,$$
$$71 \bmod 95, \quad 91 \bmod 95, \quad 111 \bmod 190, \quad 131 \bmod 190, \quad 56 \bmod 95,$$

and ten for the pairs of (B),

$$2971 \bmod 4370, \quad 9871 \bmod 15295, \quad 3431 \bmod 4370, \quad 1361 \bmod 8740, \quad
14841 \bmod 15295,$$
$$13231 \bmod 91770, \quad 67471 \bmod 170430, \quad 4681 \bmod 6555, \quad 273781 \bmod 511290, \quad
7441 \bmod 8740 .$$

Step 2 shows that every integer $n \ge 2$ in one of these twenty-one classes is solvable (with no further
hypothesis on $n$). The three steps together are the statement.

**Step 0: the multiples of 19.** Let $\rho = 0$, that is $n = 19j$ with an integer $j$; since $n > 0$, we
have $j \ge 1$. First, $19$ itself is solvable by the triple $(4, 152, 152)$:

$$5 \cdot 4 \cdot 152 \cdot 152 = 20 \cdot 23104 = 462080, \qquad
19 \cdot (152 \cdot 152 + 4 \cdot 152 + 4 \cdot 152) = 19 \cdot (23104 + 608 + 608) = 19 \cdot 24320 = 462080 .$$

Now put $X = 4j$, $Y = 152j$, $Z = 152j$. These are positive integers, because $j \ge 1$. Each of the
products $YZ$, $XZ$, $XY$ carries the factor $j^2$, and $XYZ$ carries the factor $j^3$, so

$$5XYZ = j^3 \cdot 462080 = j^3 \cdot 19 \cdot 24320 = 19j \cdot j^2 \cdot 24320 = n\,(YZ + XZ + XY) .$$

So $n$ is [[solvable]]. (This step uses neither $n \equiv 1 \pmod{278460}$ nor $n \ge 2$ beyond $n > 0$.)

**Step 1: the twenty-one classes.** Each of the eight numbers $5, 10, 15, 20, 35, 210, 390, 1170$ divides

$$278460 = 5 \cdot 55692 = 10 \cdot 27846 = 15 \cdot 18564 = 20 \cdot 13923 = 35 \cdot 7956 = 210 \cdot 1326
= 390 \cdot 714 = 1170 \cdot 238 ,$$

so $n \equiv 1$ modulo each of these eight numbers. Their prime factors are among $2, 3, 5, 7, 13$
($1170 = 2 \cdot 3^2 \cdot 5 \cdot 13$, $390 = 2 \cdot 3 \cdot 5 \cdot 13$, $210 = 2 \cdot 3 \cdot 5 \cdot 7$),
so each of them is coprime to the prime 19 and to the prime 23; and $19$ and $23$ are coprime.

*Case (A) with $\rho \ne 0$.* For each of the eleven values of $\rho$ the table below names a number
$m \in \{5, 10, 20\}$ and a number $r$ with $r \equiv \rho \pmod{19}$ and $r \equiv 1 \pmod m$; both
congruences are shown by writing $r$ out. Then $n - r$ is divisible by 19 (because
$n \equiv \rho \equiv r$) and by $m$ (because $n \equiv 1 \equiv r$), hence, as $19$ and $m$ are coprime, by
$M = 19m$: so $n \equiv r \pmod M$.

| $\rho = n \bmod 19$ | $m$ | $r$ | $r \equiv \rho \pmod{19}$ | $r \equiv 1 \pmod m$ | class of $n$ |
|---|---|---|---|---|---|
| 3 | 10 | 41 | $41 = 2 \cdot 19 + 3$ | $41 = 4 \cdot 10 + 1$ | $41 \bmod 190$ |
| 4 | 5 | 61 | $61 = 3 \cdot 19 + 4$ | $61 = 12 \cdot 5 + 1$ | $61 \bmod 95$ |
| 5 | 5 | 81 | $81 = 4 \cdot 19 + 5$ | $81 = 16 \cdot 5 + 1$ | $81 \bmod 95$ |
| 6 | 20 | 101 | $101 = 5 \cdot 19 + 6$ | $101 = 5 \cdot 20 + 1$ | $101 \bmod 380$ |
| 9 | 10 | 161 | $161 = 8 \cdot 19 + 9$ | $161 = 16 \cdot 10 + 1$ | $161 \bmod 190$ |
| 13 | 20 | 241 | $241 = 12 \cdot 19 + 13$ | $241 = 12 \cdot 20 + 1$ | $241 \bmod 380$ |
| 14 | 5 | 71 | $71 = 3 \cdot 19 + 14$ | $71 = 14 \cdot 5 + 1$ | $71 \bmod 95$ |
| 15 | 5 | 91 | $91 = 4 \cdot 19 + 15$ | $91 = 18 \cdot 5 + 1$ | $91 \bmod 95$ |
| 16 | 10 | 111 | $111 = 5 \cdot 19 + 16$ | $111 = 11 \cdot 10 + 1$ | $111 \bmod 190$ |
| 17 | 10 | 131 | $131 = 6 \cdot 19 + 17$ | $131 = 13 \cdot 10 + 1$ | $131 \bmod 190$ |
| 18 | 5 | 56 | $56 = 2 \cdot 19 + 18$ | $56 = 11 \cdot 5 + 1$ | $56 \bmod 95$ |

In every row $M = 19m$: $95 = 19 \cdot 5$, $190 = 19 \cdot 10$ and $380 = 19 \cdot 20$.

*Case (B).* For each of the ten pairs $(k, \rho)$ the table below names a number
$m \in \{10, 15, 20, 35, 210, 390, 1170\}$ and a number $r$ with $r \equiv k \pmod{23}$,
$r \equiv \rho \pmod{19}$ and $r \equiv 1 \pmod m$; the three congruences are shown by writing $r$ out. Then
$n - r$ is divisible by 23 (because $n \equiv k \equiv r$), by 19 (because $n \equiv \rho \equiv r$) and by
$m$ (because $n \equiv 1 \equiv r$), hence, as $23$, $19$ and $m$ are pairwise coprime, by
$M = 23 \cdot 19 \cdot m = 437m$: so $n \equiv r \pmod M$.

| $(k, \rho)$ | $m$ | $r$ | $r \equiv k \pmod{23}$ | $r \equiv \rho \pmod{19}$ | $r \equiv 1 \pmod m$ | class of $n$ |
|---|---|---|---|---|---|---|
| $(4, 7)$ | 10 | 2971 | $2971 = 129 \cdot 23 + 4$ | $2971 = 156 \cdot 19 + 7$ | $2971 = 297 \cdot 10 + 1$ | $2971 \bmod 4370$ |
| $(4, 10)$ | 35 | 9871 | $9871 = 429 \cdot 23 + 4$ | $9871 = 519 \cdot 19 + 10$ | $9871 = 282 \cdot 35 + 1$ | $9871 \bmod 15295$ |
| $(4, 11)$ | 10 | 3431 | $3431 = 149 \cdot 23 + 4$ | $3431 = 180 \cdot 19 + 11$ | $3431 = 343 \cdot 10 + 1$ | $3431 \bmod 4370$ |
| $(4, 12)$ | 20 | 1361 | $1361 = 59 \cdot 23 + 4$ | $1361 = 71 \cdot 19 + 12$ | $1361 = 68 \cdot 20 + 1$ | $1361 \bmod 8740$ |
| $(6, 2)$ | 35 | 14841 | $14841 = 645 \cdot 23 + 6$ | $14841 = 781 \cdot 19 + 2$ | $14841 = 424 \cdot 35 + 1$ | $14841 \bmod 15295$ |
| $(6, 7)$ | 210 | 13231 | $13231 = 575 \cdot 23 + 6$ | $13231 = 696 \cdot 19 + 7$ | $13231 = 63 \cdot 210 + 1$ | $13231 \bmod 91770$ |
| $(12, 2)$ | 390 | 67471 | $67471 = 2933 \cdot 23 + 12$ | $67471 = 3551 \cdot 19 + 2$ | $67471 = 173 \cdot 390 + 1$ | $67471 \bmod 170430$ |
| $(12, 7)$ | 15 | 4681 | $4681 = 203 \cdot 23 + 12$ | $4681 = 246 \cdot 19 + 7$ | $4681 = 312 \cdot 15 + 1$ | $4681 \bmod 6555$ |
| $(12, 10)$ | 1170 | 273781 | $273781 = 11903 \cdot 23 + 12$ | $273781 = 14409 \cdot 19 + 10$ | $273781 = 234 \cdot 1170 + 1$ | $273781 \bmod 511290$ |
| $(12, 12)$ | 20 | 7441 | $7441 = 323 \cdot 23 + 12$ | $7441 = 391 \cdot 19 + 12$ | $7441 = 372 \cdot 20 + 1$ | $7441 \bmod 8740$ |

In every row $M = 437m$, where $437 = 23 \cdot 19$: $4370 = 437 \cdot 10$, $6555 = 437 \cdot 15$,
$8740 = 437 \cdot 20$, $15295 = 437 \cdot 35$, $91770 = 437 \cdot 210$, $170430 = 437 \cdot 390$ and
$511290 = 437 \cdot 1170$.

**Step 2: each of the twenty-one classes is solvable.** Let $M$ and $r$ be the modulus and the residue of
one of the twenty-one classes, and let $n \ge 2$ be an integer with $n \equiv r \pmod M$. Write $n = Mt + r$
with an integer $t$. Since $0 < r < M$ and $n > 0$, we have $Mt = n - r > -M$, so $t > -1$, that is
$t \ge 0$.

In each class we name positive integers $a$ and $x$ with $5x = n + a$ and two positive divisors $d_1, d_2$
of $nx$ with $a \mid d_1 + d_2$; the divisibility $d_i \mid nx$ is shown by naming the cofactor $e_i$ with
$nx = d_i e_i$, which is read off from the factorisation of $x$ given with it. As $n \ge 2$ and $a \ge 1$
are positive, [[divisor-pair]] applies and gives that $x$, $y = (nx/d_1)\,s = e_1 s$ and
$z = (nx/d_2)\,s = e_2 s$, with $s = (d_1 + d_2)/a$, are positive integers with
$5xyz = n\,(yz + xz + xy)$; so $n$ is [[solvable]]. In every class $x$, $d_1$, $d_2$ are positive because
$t \ge 0$ and $n > 0$: they are products of positive constants, of $n$, and of polynomials in $t$ with
positive coefficients.

The eleven classes of case (A):

- *The residue $3$, class $41 \bmod 190$: $n = 190t + 41$.*
  Take $a = 19$ and $x = 38t + 12 = 2(19t + 6)$; then $5x = 190t + 60 = n + 19$.
  Take $d_1 = 1$ and $d_2 = nx/2 = n(19t + 6) = 3610t^2 + 1919t + 246$. Both divide
  $nx = 2\,n\,(19t + 6)$: $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 2n(19t + 6)$ and $e_2 = 2$.
  Their sum is $d_1 + d_2 = 3610t^2 + 1919t + 247 = 19\,(190t^2 + 101t + 13)$, since $19 \cdot 190 = 3610$,
  $19 \cdot 101 = 1919$ and $19 \cdot 13 = 247$. So $s = 190t^2 + 101t + 13$, and
  $$y = e_1 s = 2n(19t + 6)(190t^2 + 101t + 13), \qquad z = e_2 s = 2(190t^2 + 101t + 13).$$
- *The residue $4$, class $61 \bmod 95$: $n = 95t + 61$.*
  Take $a = 129$ and $x = 19t + 38 = 19(t + 2)$; then $5x = 95t + 190 = n + 129$.
  Take $d_1 = 19n = 1805t + 1159$ and $d_2 = x/19 = t + 2$. Both divide $nx = 19\,n\,(t + 2)$:
  $nx = d_1 e_1 = d_2 e_2$ with $e_1 = t + 2$ and $e_2 = 19n$.
  Their sum is $d_1 + d_2 = 1806t + 1161 = 129\,(14t + 9)$, since $129 \cdot 14 = 1806$ and
  $129 \cdot 9 = 1161$. So $s = 14t + 9$, and
  $$y = e_1 s = (t + 2)(14t + 9), \qquad z = e_2 s = 19n(14t + 9).$$
- *The residue $5$, class $81 \bmod 95$: $n = 95t + 81$.*
  Take $a = 14$ and $x = 19t + 19 = 19(t + 1)$; then $5x = 95t + 95 = n + 14$.
  Take $d_1 = 19n = 1805t + 1539$ and $d_2 = x/19 = t + 1$. Both divide $nx = 19\,n\,(t + 1)$:
  $nx = d_1 e_1 = d_2 e_2$ with $e_1 = t + 1$ and $e_2 = 19n$.
  Their sum is $d_1 + d_2 = 1806t + 1540 = 14\,(129t + 110)$, since $14 \cdot 129 = 1806$ and
  $14 \cdot 110 = 1540$. So $s = 129t + 110$, and
  $$y = e_1 s = (t + 1)(129t + 110), \qquad z = e_2 s = 19n(129t + 110).$$
- *The residue $6$, class $101 \bmod 380$: $n = 380t + 101$.*
  Take $a = 19$ and $x = 76t + 24 = 4(19t + 6)$; then $5x = 380t + 120 = n + 19$.
  Take $d_1 = 2$ and $d_2 = nx/4 = n(19t + 6) = 7220t^2 + 4199t + 606$. Both divide
  $nx = 4\,n\,(19t + 6)$: $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 2n(19t + 6)$ and $e_2 = 4$.
  Their sum is $d_1 + d_2 = 7220t^2 + 4199t + 608 = 19\,(380t^2 + 221t + 32)$, since $19 \cdot 380 = 7220$,
  $19 \cdot 221 = 4199$ and $19 \cdot 32 = 608$. So $s = 380t^2 + 221t + 32$, and
  $$y = e_1 s = 2n(19t + 6)(380t^2 + 221t + 32), \qquad z = e_2 s = 4(380t^2 + 221t + 32).$$
- *The residue $9$, class $161 \bmod 190$: $n = 190t + 161$.*
  Take $a = 29$ and $x = 38t + 38 = 38(t + 1)$; then $5x = 190t + 190 = n + 29$.
  Take $d_1 = x/38 = t + 1$ and $d_2 = 38n = 7220t + 6118$. Both divide $nx = 38\,n\,(t + 1)$:
  $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 38n$ and $e_2 = t + 1$.
  Their sum is $d_1 + d_2 = 7221t + 6119 = 29\,(249t + 211)$, since $29 \cdot 249 = 7221$ and
  $29 \cdot 211 = 6119$. So $s = 249t + 211$, and
  $$y = e_1 s = 38n(249t + 211), \qquad z = e_2 s = (t + 1)(249t + 211).$$
- *The residue $13$, class $241 \bmod 380$: $n = 380t + 241$.*
  Take $a = 19$ and $x = 76t + 52 = 4(19t + 13)$; then $5x = 380t + 260 = n + 19$.
  Take $d_1 = 2$ and $d_2 = nx/4 = n(19t + 13) = 7220t^2 + 9519t + 3133$. Both divide
  $nx = 4\,n\,(19t + 13)$: $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 2n(19t + 13)$ and $e_2 = 4$.
  Their sum is $d_1 + d_2 = 7220t^2 + 9519t + 3135 = 19\,(380t^2 + 501t + 165)$, since
  $19 \cdot 380 = 7220$, $19 \cdot 501 = 9519$ and $19 \cdot 165 = 3135$. So $s = 380t^2 + 501t + 165$, and
  $$y = e_1 s = 2n(19t + 13)(380t^2 + 501t + 165), \qquad z = e_2 s = 4(380t^2 + 501t + 165).$$
- *The residue $14$, class $71 \bmod 95$: $n = 95t + 71$.*
  Take $a = 24$ and $x = 19t + 19 = 19(t + 1)$; then $5x = 95t + 95 = n + 24$.
  Take $d_1 = x/19 = t + 1$ and $d_2 = n$. Both divide $nx = 19\,n\,(t + 1)$: $nx = d_1 e_1 = d_2 e_2$ with
  $e_1 = 19n$ and $e_2 = 19(t + 1)$.
  Their sum is $d_1 + d_2 = 96t + 72 = 24\,(4t + 3)$, since $24 \cdot 4 = 96$ and $24 \cdot 3 = 72$. So
  $s = 4t + 3$, and
  $$y = e_1 s = 19n(4t + 3), \qquad z = e_2 s = 19(t + 1)(4t + 3).$$
- *The residue $15$, class $91 \bmod 95$: $n = 95t + 91$.*
  Take $a = 4$ and $x = 19t + 19 = 19(t + 1)$; then $5x = 95t + 95 = n + 4$.
  Take $d_1 = 1$ and $d_2 = 19$. Both divide $nx = 19\,n\,(t + 1)$: $nx = d_1 e_1 = d_2 e_2$ with
  $e_1 = 19n(t + 1)$ and $e_2 = n(t + 1)$.
  Their sum is $d_1 + d_2 = 20 = 4 \cdot 5$, so $s = 5$, and
  $$y = e_1 s = 95n(t + 1), \qquad z = e_2 s = 5n(t + 1).$$
- *The residue $16$, class $111 \bmod 190$: $n = 190t + 111$.*
  Take $a = 19$ and $x = 38t + 26 = 2(19t + 13)$; then $5x = 190t + 130 = n + 19$.
  Take $d_1 = 1$ and $d_2 = nx/2 = n(19t + 13) = 3610t^2 + 4579t + 1443$. Both divide
  $nx = 2\,n\,(19t + 13)$: $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 2n(19t + 13)$ and $e_2 = 2$.
  Their sum is $d_1 + d_2 = 3610t^2 + 4579t + 1444 = 19\,(190t^2 + 241t + 76)$, since $19 \cdot 190 = 3610$,
  $19 \cdot 241 = 4579$ and $19 \cdot 76 = 1444$. So $s = 190t^2 + 241t + 76$, and
  $$y = e_1 s = 2n(19t + 13)(190t^2 + 241t + 76), \qquad z = e_2 s = 2(190t^2 + 241t + 76).$$
- *The residue $17$, class $131 \bmod 190$: $n = 190t + 131$.*
  Take $a = 249$ and $x = 38t + 76 = 38(t + 2)$; then $5x = 190t + 380 = n + 249$.
  Take $d_1 = x/38 = t + 2$ and $d_2 = 38n = 7220t + 4978$. Both divide $nx = 38\,n\,(t + 2)$:
  $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 38n$ and $e_2 = t + 2$.
  Their sum is $d_1 + d_2 = 7221t + 4980 = 249\,(29t + 20)$, since $249 \cdot 29 = 7221$ and
  $249 \cdot 20 = 4980$. So $s = 29t + 20$, and
  $$y = e_1 s = 38n(29t + 20), \qquad z = e_2 s = (t + 2)(29t + 20).$$
- *The residue $18$, class $56 \bmod 95$: $n = 95t + 56$.*
  Take $a = 19$ and $x = 19t + 15$; then $5x = 95t + 75 = n + 19$.
  Take $d_1 = 1$ and $d_2 = n$. Both divide $nx$: $nx = d_1 e_1 = d_2 e_2$ with $e_1 = nx = n(19t + 15)$ and
  $e_2 = x = 19t + 15$.
  Their sum is $d_1 + d_2 = 95t + 57 = 19\,(5t + 3)$, since $19 \cdot 5 = 95$ and $19 \cdot 3 = 57$. So
  $s = 5t + 3$, and
  $$y = e_1 s = n(19t + 15)(5t + 3), \qquad z = e_2 s = (19t + 15)(5t + 3).$$

The ten classes of case (B):

- *The pair $(4, 7)$, class $2971 \bmod 4370$: $n = 4370t + 2971$.*
  Take $a = 19$ and $x = 874t + 598 = 46(19t + 13)$; then $5x = 4370t + 2990 = n + 19$.
  Take $d_1 = 1$ and $d_2 = 46n = 201020t + 136666$. Both divide $nx = 46\,n\,(19t + 13)$:
  $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 46n(19t + 13)$ and $e_2 = 19t + 13$.
  Their sum is $d_1 + d_2 = 201020t + 136667 = 19\,(10580t + 7193)$, since $19 \cdot 10580 = 201020$ and
  $19 \cdot 7193 = 136667$. So $s = 10580t + 7193$, and
  $$y = e_1 s = 46n(19t + 13)(10580t + 7193), \qquad z = e_2 s = (19t + 13)(10580t + 7193).$$
- *The pair $(4, 10)$, class $9871 \bmod 15295$: $n = 15295t + 9871$.*
  Take $a = 5424$ and $x = 3059t + 3059 = 3059(t + 1)$, where $3059 = 161 \cdot 19$; then
  $5x = 15295t + 15295 = n + 5424$.
  Take $d_1 = x/3059 = t + 1$ and $d_2 = 161n = 2462495t + 1589231$. Both divide $nx = 3059\,n\,(t + 1)$:
  $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 3059n$ and $e_2 = 19(t + 1)$.
  Their sum is $d_1 + d_2 = 2462496t + 1589232 = 5424\,(454t + 293)$, since $5424 \cdot 454 = 2462496$ and
  $5424 \cdot 293 = 1589232$. So $s = 454t + 293$, and
  $$y = e_1 s = 3059n(454t + 293), \qquad z = e_2 s = 19(t + 1)(454t + 293).$$
- *The pair $(4, 11)$, class $3431 \bmod 4370$: $n = 4370t + 3431$.*
  Take $a = 19$ and $x = 874t + 690 = 46(19t + 15)$; then $5x = 4370t + 3450 = n + 19$.
  Take $d_1 = 23$ and $d_2 = x/46 = 19t + 15$. Both divide $nx = 46\,n\,(19t + 15)$:
  $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 2n(19t + 15)$ and $e_2 = 46n$.
  Their sum is $d_1 + d_2 = 19t + 38 = 19\,(t + 2)$. So $s = t + 2$, and
  $$y = e_1 s = 2n(19t + 15)(t + 2), \qquad z = e_2 s = 46n(t + 2).$$
- *The pair $(4, 12)$, class $1361 \bmod 8740$: $n = 8740t + 1361$.*
  Take $a = 19$ and $x = 1748t + 276 = 92(19t + 3)$; then $5x = 8740t + 1380 = n + 19$.
  Take $d_1 = x/92 = 19t + 3$ and $d_2 = 92$. Both divide $nx = 92\,n\,(19t + 3)$:
  $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 92n$ and $e_2 = n(19t + 3)$.
  Their sum is $d_1 + d_2 = 19t + 95 = 19\,(t + 5)$. So $s = t + 5$, and
  $$y = e_1 s = 92n(t + 5), \qquad z = e_2 s = n(19t + 3)(t + 5).$$
- *The pair $(6, 2)$, class $14841 \bmod 15295$: $n = 15295t + 14841$.*
  Take $a = 454$ and $x = 3059t + 3059 = 3059(t + 1)$, where $3059 = 161 \cdot 19$; then
  $5x = 15295t + 15295 = n + 454$.
  Take $d_1 = x/3059 = t + 1$ and $d_2 = 161n = 2462495t + 2389401$. Both divide $nx = 3059\,n\,(t + 1)$:
  $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 3059n$ and $e_2 = 19(t + 1)$.
  Their sum is $d_1 + d_2 = 2462496t + 2389402 = 454\,(5424t + 5263)$, since $454 \cdot 5424 = 2462496$ and
  $454 \cdot 5263 = 2389402$. So $s = 5424t + 5263$, and
  $$y = e_1 s = 3059n(5424t + 5263), \qquad z = e_2 s = 19(t + 1)(5424t + 5263).$$
- *The pair $(6, 7)$, class $13231 \bmod 91770$: $n = 91770t + 13231$.*
  Take $a = 69$ and $x = 18354t + 2660 = 266(69t + 10)$; then $5x = 91770t + 13300 = n + 69$.
  Take $d_1 = x/266 = 69t + 10$ and $d_2 = 266$. Both divide $nx = 266\,n\,(69t + 10)$:
  $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 266n$ and $e_2 = n(69t + 10)$.
  Their sum is $d_1 + d_2 = 69t + 276 = 69\,(t + 4)$, since $69 \cdot 4 = 276$. So $s = t + 4$, and
  $$y = e_1 s = 266n(t + 4), \qquad z = e_2 s = n(69t + 10)(t + 4).$$
- *The pair $(12, 2)$, class $67471 \bmod 170430$: $n = 170430t + 67471$.*
  Take $a = 2488979$ and $x = 34086t + 511290 = 34086(t + 15)$, where $34086 = 2 \cdot 17043 = 3 \cdot 11362$;
  then $5x = 170430t + 2556450 = n + 2488979$.
  Take $d_1 = x/17043 = 2(t + 15)$ and $d_2 = 11362n = 1936425660t + 766605502$. Both divide
  $nx = 34086\,n\,(t + 15)$: $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 17043n$ and $e_2 = 3(t + 15)$.
  Their sum is $d_1 + d_2 = 1936425662t + 766605532 = 2488979\,(778t + 308)$, since
  $2488979 \cdot 778 = 1936425662$ and $2488979 \cdot 308 = 766605532$. So $s = 778t + 308$, and
  $$y = e_1 s = 17043n(778t + 308), \qquad z = e_2 s = 3(t + 15)(778t + 308).$$
- *The pair $(12, 7)$, class $4681 \bmod 6555$: $n = 6555t + 4681$.*
  Take $a = 69$ and $x = 1311t + 950 = 19(69t + 50)$; then $5x = 6555t + 4750 = n + 69$.
  Take $d_1 = 19$ and $d_2 = x/19 = 69t + 50$. Both divide $nx = 19\,n\,(69t + 50)$:
  $nx = d_1 e_1 = d_2 e_2$ with $e_1 = n(69t + 50)$ and $e_2 = 19n$.
  Their sum is $d_1 + d_2 = 69t + 69 = 69\,(t + 1)$. So $s = t + 1$, and
  $$y = e_1 s = n(69t + 50)(t + 1), \qquad z = e_2 s = 19n(t + 1).$$
- *The pair $(12, 10)$, class $273781 \bmod 511290$: $n = 511290t + 273781$.*
  Take $a = 494$ and $x = 102258t + 54855 = 207(494t + 265)$; then $5x = 511290t + 274275 = n + 494$.
  Take $d_1 = 1$ and $d_2 = 207n = 105837030t + 56672667$. Both divide $nx = 207\,n\,(494t + 265)$:
  $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 207n(494t + 265)$ and $e_2 = 494t + 265$.
  Their sum is $d_1 + d_2 = 105837030t + 56672668 = 494\,(214245t + 114722)$, since
  $494 \cdot 214245 = 105837030$ and $494 \cdot 114722 = 56672668$. So $s = 214245t + 114722$, and
  $$y = e_1 s = 207n(494t + 265)(214245t + 114722), \qquad z = e_2 s = (494t + 265)(214245t + 114722).$$
- *The pair $(12, 12)$, class $7441 \bmod 8740$: $n = 8740t + 7441$.*
  Take $a = 1299$ and $x = 1748t + 1748 = 1748(t + 1)$, where $1748 = 92 \cdot 19$; then
  $5x = 8740t + 8740 = n + 1299$.
  Take $d_1 = x/1748 = t + 1$ and $d_2 = 92n = 804080t + 684572$. Both divide $nx = 1748\,n\,(t + 1)$:
  $nx = d_1 e_1 = d_2 e_2$ with $e_1 = 1748n$ and $e_2 = 19(t + 1)$.
  Their sum is $d_1 + d_2 = 804081t + 684573 = 1299\,(619t + 527)$, since $1299 \cdot 619 = 804081$ and
  $1299 \cdot 527 = 684573$. So $s = 619t + 527$, and
  $$y = e_1 s = 1748n(619t + 527), \qquad z = e_2 s = 19(t + 1)(619t + 527).$$

The twenty-one triples, for $n = Mt + r$ with $t \ge 0$:

| class of $n$ | $a$ | $x$ | $d_1$ | $d_2$ | $s$ | $y$ | $z$ |
|---|---|---|---|---|---|---|---|
| $41 \bmod 190$ | 19 | $38t + 12$ | $1$ | $nx/2$ | $190t^2 + 101t + 13$ | $2n(19t + 6)s$ | $2s$ |
| $61 \bmod 95$ | 129 | $19t + 38$ | $19n$ | $x/19$ | $14t + 9$ | $(t + 2)s$ | $19ns$ |
| $81 \bmod 95$ | 14 | $19t + 19$ | $19n$ | $x/19$ | $129t + 110$ | $(t + 1)s$ | $19ns$ |
| $101 \bmod 380$ | 19 | $76t + 24$ | $2$ | $nx/4$ | $380t^2 + 221t + 32$ | $2n(19t + 6)s$ | $4s$ |
| $161 \bmod 190$ | 29 | $38t + 38$ | $x/38$ | $38n$ | $249t + 211$ | $38ns$ | $(t + 1)s$ |
| $241 \bmod 380$ | 19 | $76t + 52$ | $2$ | $nx/4$ | $380t^2 + 501t + 165$ | $2n(19t + 13)s$ | $4s$ |
| $71 \bmod 95$ | 24 | $19t + 19$ | $x/19$ | $n$ | $4t + 3$ | $19ns$ | $19(t + 1)s$ |
| $91 \bmod 95$ | 4 | $19t + 19$ | $1$ | $19$ | $5$ | $95n(t + 1)$ | $5n(t + 1)$ |
| $111 \bmod 190$ | 19 | $38t + 26$ | $1$ | $nx/2$ | $190t^2 + 241t + 76$ | $2n(19t + 13)s$ | $2s$ |
| $131 \bmod 190$ | 249 | $38t + 76$ | $x/38$ | $38n$ | $29t + 20$ | $38ns$ | $(t + 2)s$ |
| $56 \bmod 95$ | 19 | $19t + 15$ | $1$ | $n$ | $5t + 3$ | $n(19t + 15)s$ | $(19t + 15)s$ |
| $2971 \bmod 4370$ | 19 | $874t + 598$ | $1$ | $46n$ | $10580t + 7193$ | $46n(19t + 13)s$ | $(19t + 13)s$ |
| $9871 \bmod 15295$ | 5424 | $3059t + 3059$ | $x/3059$ | $161n$ | $454t + 293$ | $3059ns$ | $19(t + 1)s$ |
| $3431 \bmod 4370$ | 19 | $874t + 690$ | $23$ | $x/46$ | $t + 2$ | $2n(19t + 15)s$ | $46ns$ |
| $1361 \bmod 8740$ | 19 | $1748t + 276$ | $x/92$ | $92$ | $t + 5$ | $92ns$ | $n(19t + 3)s$ |
| $14841 \bmod 15295$ | 454 | $3059t + 3059$ | $x/3059$ | $161n$ | $5424t + 5263$ | $3059ns$ | $19(t + 1)s$ |
| $13231 \bmod 91770$ | 69 | $18354t + 2660$ | $x/266$ | $266$ | $t + 4$ | $266ns$ | $n(69t + 10)s$ |
| $67471 \bmod 170430$ | 2488979 | $34086t + 511290$ | $x/17043$ | $11362n$ | $778t + 308$ | $17043ns$ | $3(t + 15)s$ |
| $4681 \bmod 6555$ | 69 | $1311t + 950$ | $19$ | $x/19$ | $t + 1$ | $n(69t + 50)s$ | $19ns$ |
| $273781 \bmod 511290$ | 494 | $102258t + 54855$ | $1$ | $207n$ | $214245t + 114722$ | $207n(494t + 265)s$ | $(494t + 265)s$ |
| $7441 \bmod 8740$ | 1299 | $1748t + 1748$ | $x/1748$ | $92n$ | $619t + 527$ | $1748ns$ | $19(t + 1)s$ |

**The Lean form.** `layer_19` is the statement itself: for a natural number $n$ with $2 \le n$ and
$n \bmod 278460 = 1$ that satisfies the disjunction of twenty-two conditions - the twelve conditions
$n \bmod 19 = \rho$ for $\rho = 0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18$ and the ten conditions
"$n \bmod 23 = k$ and $n \bmod 19 = \rho$" for the ten pairs $(k, \rho)$ of (B) - the number $n$ is
solvable. `mod_19_0` is Step 0: if $2 \le n$ and $n \bmod 19 = 0$, then $n$ is solvable, by the triple
$(4j, 152j, 152j)$ for $n = 19j$. The remaining twenty-one are Step 2, one theorem for each class, named
`mod_190_41`, `mod_95_61`, `mod_95_81`, `mod_380_101`, `mod_190_161`, `mod_380_241`, `mod_95_71`,
`mod_95_91`, `mod_190_111`, `mod_190_131`, `mod_95_56`, `mod_4370_2971`, `mod_15295_9871`, `mod_4370_3431`,
`mod_8740_1361`, `mod_15295_14841`, `mod_91770_13231`, `mod_170430_67471`, `mod_6555_4681`,
`mod_511290_273781` and `mod_8740_7441`: if $2 \le n$ and $n \bmod M = r$, then $n$ is solvable. Each is
proved by giving the triple $x, y, z$ of the table directly, written in $t = \lfloor n/M \rfloor$, without
passing through the divisor-pair lemma. Step 1 is in twenty-one auxiliary lemmas `layer_19_class_M_r`, one
for each class: from $n \bmod 278460 = 1$ and the condition on the residues, $n \bmod M = r$.

## Notes
The twenty-one classes hold for every $n \ge 2$ in them, not only for $n \equiv 1 \pmod{278460}$. The
hypothesis $n \equiv 1 \pmod{278460}$ is used through the divisors $5, 10, 15, 20, 35, 210, 390, 1170$ of
$278460$ only; the prime 17 is not used, and the least common multiple of the twenty-one moduli is
$7158060 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 19 \cdot 23$. The twenty-two Lean theorems
`mod_M_r` are results in the form the problem asks for. With them the least common multiple of the moduli
of all results is $121687020 = 278460 \cdot 23 \cdot 19$, and the classes without a result are exactly
eighteen, all coprime to the modulus, of $\varphi(121687020) = 21897216$ (`code/score_results.py`, which
reads the names of the theorems only): the eighteen pairs of the conjecture on what is left
([[residual-19]] states them; this statement does not use it).

Part (A) says nothing about the residue of $n$ modulo 23: it removes twelve of the nineteen residues modulo
19 from the whole class 1 modulo 278460. Part (B) is where the two primes work together: in each of the ten
classes $x$ is divisible by 23 or by 19 through one prime and the divisibility $a \mid d_1 + d_2$ comes
from the other, or $a$ is a divisor of a number $1 + 5cc'$ in which $c, c'$ contain both primes.

Where the identities come from. Up to a common factor, a pair of divisors of $nx$ that are polynomials in
$n$ is of one of five types, with constants $c_1, c_2$ dividing $x$ on the whole class:
$(c_1, c_2)$ with $a \mid c_1 + c_2$; $(c_1 n, x/c_2)$ with $a \mid 1 + 5c_1c_2$, because
$5c_2\,(c_1 n + x/c_2) = (1 + 5c_1c_2)\,n + a$; and $(c_1, c_2 n)$, $(c_1, x/c_2)$, $(c_1, nx/c_2)$, where
$a$ restricts the residue of $n$ modulo $a$ and therefore divides (a small multiple of) the modulus. In the
table: $a = 4$ is of the first type ($1 + 19 = 20$); $a = 129, 14$ come from
$1 + 5 \cdot 19 \cdot 19 = 1806 = 14 \cdot 129$; $a = 29, 249$ from $1 + 5 \cdot 38 \cdot 38 = 7221 = 29 \cdot 249$;
$a = 24$ from $1 + 5 \cdot 19 = 96$; $a = 5424, 454$ from
$1 + 5 \cdot 161 \cdot 3059 = 2462496 = 454 \cdot 5424$; $a = 1299$ from
$1 + 5 \cdot 92 \cdot 1748 = 804081 = 619 \cdot 1299$; $a = 2488979$ from
$1 + 5 \cdot 11362 \cdot 17043 = 968212831 = 389 \cdot 2488979$; and $a = 19$, $69 = 3 \cdot 23$,
$494 = 2 \cdot 13 \cdot 19$ are divisors of the modulus.

The search and what it leaves (exploration, not a checked statement). The earlier searches bounded $a$
(by 5000 or 20000). `code/explore_complete.py` does not: by the classification above the candidates for
$a$ on a class modulo $L = 278460 \cdot 23 \cdot 19$ are the divisors $\equiv 4 \pmod 5$ of $8L$ and of the
numbers $c_1 + c_2$ and $1 + 5c_1c_2$ with $c_1, c_2 \mid L/5$ - 207 numbers, the largest $64899744$ - and
each is tested exactly. (The classification was argued, not written up as a proof; as a test, every $a \le 8000$
with an identity on one of the 72 classes, found by trying all $a$, is among the candidates.) Result: of the
72 classes coprime to 437 inside "$n \equiv 1 \pmod{278460}$, $n \equiv 1, 4, 6, 12 \pmod{23}$", 54 have an
identity - the 44 of part (A) and the 10 of part (B) - and 18 have none: the pairs $(1, \rho)$ with
$\rho \in \{1, 2, 7, 8, 10, 11, 12\}$, and $(4, 1), (4, 2), (4, 8)$, $(6, 1), (6, 8), (6, 10), (6, 11), (6, 12)$,
$(12, 1), (12, 8), (12, 11)$. The pair $(4, 10)$ is the one the search bounded by 5000 had missed
($a = 5424$). (The pair $(12, 2)$ also has an identity with a small $a$ on a larger modulus: $a = 494$,
$d_1 = n$, $d_2 = 207$ on the class $408331 \bmod 511290$; the table takes the one with the smaller
modulus.) The same search for 23 alone confirms that the residues $4, 6, 12$ modulo 23 have no identity of
the two unbounded types on the class 1 modulo 278460 (`code/explore_structural.py 23`).

The table was chosen by `code/layer_candidates.py` (for each target the identities with the smallest
modulus and with $s$ a polynomial with integer coefficients); `code/gen_layer19.py` checks every row by
exact arithmetic (the polynomial identities, positivity, the equation for $t \le 300$, and the bookkeeping
of the statement for the first 6000 members of the class 1 modulo 278460) and writes the Lean file from the
same table.
