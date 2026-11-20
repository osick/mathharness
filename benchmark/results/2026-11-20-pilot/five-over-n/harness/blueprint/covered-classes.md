---
kind: theorem
title: Thirty-one residue classes solved by polynomial identities
lean: [FiveOverN.mod_5_0, FiveOverN.mod_2_0, FiveOverN.mod_3_0, FiveOverN.mod_7_0, FiveOverN.mod_11_0, FiveOverN.mod_13_0, FiveOverN.mod_5_2, FiveOverN.mod_5_3, FiveOverN.mod_5_4, FiveOverN.mod_15_11, FiveOverN.mod_20_11, FiveOverN.mod_35_26, FiveOverN.mod_35_31, FiveOverN.mod_45_16, FiveOverN.mod_45_31, FiveOverN.mod_55_41, FiveOverN.mod_55_51, FiveOverN.mod_65_36, FiveOverN.mod_65_51, FiveOverN.mod_65_56, FiveOverN.mod_70_11, FiveOverN.mod_70_41, FiveOverN.mod_70_51, FiveOverN.mod_110_101, FiveOverN.mod_130_41, FiveOverN.mod_130_61, FiveOverN.mod_130_81, FiveOverN.mod_130_111, FiveOverN.mod_195_151, FiveOverN.mod_390_271, FiveOverN.mod_390_331]
---
Let $(M, r)$ be one of the following 31 pairs:

- $(5,0)$, $(2,0)$, $(3,0)$, $(7,0)$, $(11,0)$, $(13,0)$;
- $(5,2)$, $(5,3)$, $(5,4)$;
- $(15,11)$, $(20,11)$, $(35,26)$, $(35,31)$, $(45,16)$, $(45,31)$, $(55,41)$, $(55,51)$, $(65,36)$, $(65,51)$,
  $(65,56)$;
- $(70,11)$, $(70,41)$, $(70,51)$, $(110,101)$, $(130,41)$, $(130,61)$, $(130,81)$, $(130,111)$, $(195,151)$,
  $(390,271)$, $(390,331)$.

Then every integer $n \ge 2$ with $n \equiv r \pmod M$ is solvable in the sense of [[solvable]].

## Proof
Fix a pair $(M, r)$ of the list and an integer $n \ge 2$ with $n \equiv r \pmod M$.

*Parametrisation.* If $r = 0$, then $n = Mk$ with an integer $k \ge 1$ (because $n \ge 2 > 0$). If $r \ne 0$,
then in every pair of the list $2 \le r < M$, and $n = Mq + r$ with the integer $q = (n - r)/M \ge 0$.

*The table.* The row of $(M, r)$ in the table below gives $x, y, z$ as polynomials in $k$ or in $q$.

| $M$ | $r$ | $n$ | $x$ | $y$ | $z$ |
|---|---|---|---|---|---|
| 5 | 0 | $5k$ | $2k$ | $3k$ | $6k$ |
| 2 | 0 | $2k$ | $k$ | $k$ | $2k$ |
| 3 | 0 | $3k$ | $k$ | $2k$ | $6k$ |
| 7 | 0 | $7k$ | $2k$ | $5k$ | $70k$ |
| 11 | 0 | $11k$ | $3k$ | $9k$ | $99k$ |
| 13 | 0 | $13k$ | $3k$ | $20k$ | $780k$ |
| 5 | 2 | $5q + 2$ | $q + 1$ | $10q^2 + 9q + 2$ | $2q^2 + 3q + 1$ |
| 5 | 3 | $5q + 3$ | $q + 1$ | $15q^2 + 19q + 6$ | $3q^2 + 5q + 2$ |
| 5 | 4 | $5q + 4$ | $q + 2$ | $5q^2 + 9q + 4$ | $q^2 + 3q + 2$ |
| 15 | 11 | $15q + 11$ | $3q + 3$ | $180q^2 + 267q + 99$ | $12q^2 + 21q + 9$ |
| 20 | 11 | $20q + 11$ | $4q + 4$ | $720q^2 + 796q + 220$ | $9q^2 + 14q + 5$ |
| 35 | 26 | $35q + 26$ | $7q + 7$ | $980q^2 + 1463q + 546$ | $28q^2 + 49q + 21$ |
| 35 | 31 | $35q + 31$ | $7q + 7$ | $2205q^2 + 3913q + 1736$ | $63q^2 + 119q + 56$ |
| 45 | 16 | $45q + 16$ | $9q + 9$ | $5670q^2 + 4041q + 720$ | $14q^2 + 19q + 5$ |
| 45 | 31 | $45q + 31$ | $9q + 9$ | $11745q^2 + 16191q + 5580$ | $29q^2 + 49q + 20$ |
| 55 | 41 | $55q + 41$ | $11q + 11$ | $2420q^2 + 3619q + 1353$ | $44q^2 + 77q + 33$ |
| 55 | 51 | $55q + 51$ | $11q + 11$ | $8470q^2 + 15719q + 7293$ | $154q^2 + 297q + 143$ |
| 65 | 36 | $65q + 36$ | $13q + 26$ | $7605q^2 + 8437q + 2340$ | $9q^2 + 23q + 10$ |
| 65 | 51 | $65q + 51$ | $13q + 13$ | $845q^2 + 1508q + 663$ | $65q^2 + 116q + 51$ |
| 65 | 56 | $65q + 56$ | $13q + 13$ | $79430q^2 + 136877q + 58968$ | $94q^2 + 175q + 81$ |
| 70 | 11 | $70q + 11$ | $14q + 5$ | $70q^2 + 36q + 4$ | $68600q^4 + 70560q^3 + 25914q^2 + 3996q + 220$ |
| 70 | 41 | $70q + 41$ | $14q + 11$ | $70q^2 + 97q + 33$ | $4900q^3 + 9660q^2 + 6287q + 1353$ |
| 70 | 51 | $70q + 51$ | $14q + 13$ | $70q^2 + 121q + 51$ | $980q^3 + 2604q^2 + 2287q + 663$ |
| 110 | 101 | $110q + 101$ | $22q + 22$ | $650980q^2 + 1195458q + 548834$ | $269q^2 + 516q + 247$ |
| 130 | 41 | $130q + 41$ | $26q + 26$ | $64220q^2 + 40534q + 6396$ | $38q^2 + 50q + 12$ |
| 130 | 61 | $130q + 61$ | $26q + 26$ | $165620q^2 + 155454q + 36478$ | $49q^2 + 72q + 23$ |
| 130 | 81 | $130q + 81$ | $26q + 26$ | $233220q^2 + 290654q + 90558$ | $69q^2 + 112q + 43$ |
| 130 | 111 | $130q + 111$ | $26q + 26$ | $300820q^2 + 513734q + 219336$ | $178q^2 + 330q + 152$ |
| 195 | 151 | $195q + 151$ | $39q + 38$ | $195q^2 + 346q + 151$ | $7605q^3 + 20904q^2 + 19037q + 5738$ |
| 390 | 271 | $390q + 271$ | $78q + 62$ | $780q^2 + 1166q + 434$ | $152100q^3 + 333060q^2 + 242623q + 58807$ |
| 390 | 331 | $390q + 331$ | $78q + 74$ | $780q^2 + 1442q + 662$ | $15210q^3 + 42549q^2 + 39586q + 12247$ |

*Positivity.* In the rows with $r = 0$ the values $x, y, z$ are positive multiples of $k \ge 1$. In the other
rows every coefficient of $x$, $y$ and $z$ is a nonnegative integer and the constant term is positive, so
$x, y, z$ are positive integers for every integer $q \ge 0$.

*The identity.* In every row,

$$5\,x\,y\,z = n\,(y z + x z + x y)$$

holds as an identity of polynomials in $k$, respectively in $q$, with integer coefficients. This is a finite
verification: both sides are expanded and the coefficients compared. It was carried out twice, independently:
by Lean, in the theorems `FiveOverN.mod_M_r` named in the header (the theorem `mod_5_0` in
`lean/FiveOverN/Results.lean`, the other thirty in `lean/FiveOverN/Classes.lean`), each of which substitutes the
parametrisation and gives exactly the $x, y, z$ of its row; and with exact integer arithmetic by
`python3 code/gen.py`, which expands both sides for every row with $r \ne 0$ and stops if they differ. For
the six rows with $r = 0$ it is the numerical identity $5 x_0 y_0 z_0 = p\,(y_0 z_0 + x_0 z_0 + x_0 y_0)$ for
$(p; x_0, y_0, z_0) = (5; 2, 3, 6), (2; 1, 1, 2), (3; 1, 2, 6), (7; 2, 5, 70), (11; 3, 9, 99), (13; 3, 20, 780)$,
multiplied by $k^3$: for instance $5 \cdot 2 \cdot 5 \cdot 70 = 3500 = 7 \cdot (350 + 140 + 10)$.

Hence $x, y, z$ are positive integers with $5xyz = n(yz + xz + xy)$, and $n$ is solvable. $\qquad\blacksquare$

## Notes
How the rows with $r \ne 0$ were found (`code/search.py`); this is not needed for the proof. Take $a > 0$ with
$a \equiv -n \pmod 5$ and $x = (n + a)/5$, so that $\frac5n - \frac1x = \frac{a}{nx}$. If $d\,d' = (nx)^2$ and
$a$ divides both $nx + d$ and $nx + d'$, then $y = (nx + d)/a$ and $z = (nx + d')/a$ satisfy
$(ay - nx)(az - nx) = (nx)^2$, which is $\frac1y + \frac1z = \frac{a}{nx}$. The search takes $d = e\,n^i x_1^j$
with $x = g\,x_1$, $g$ the content of $x$ as a polynomial in $q$, $e \mid g^2$ and $0 \le i, j \le 2$, and keeps
a candidate when $a$ divides every coefficient of $nx + d$ and of $nx + d'$.

Each row is a theorem `mod_M_r` of the form `PROBLEM.md` asks for. Which residue classes these 31 classes
leave uncovered is counted in [[coverage-count]].
