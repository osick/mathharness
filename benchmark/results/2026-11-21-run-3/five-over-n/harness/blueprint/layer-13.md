---
kind: proposition
title: The class 1 modulo 210, outside 0 and 1 modulo 13
lean: [FiveOverN.layer_13, FiveOverN.mod_130_41, FiveOverN.mod_130_81, FiveOverN.mod_65_56, FiveOverN.mod_455_421, FiveOverN.mod_390_331, FiveOverN.mod_130_111, FiveOverN.mod_195_151, FiveOverN.mod_130_61, FiveOverN.mod_65_36, FiveOverN.mod_390_271, FiveOverN.mod_65_51]
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{210}$ and $n \not\equiv 0, 1 \pmod{13}$ is [[solvable]].

## Proof
The proof has two steps. Step 1 shows that every $n$ as in the statement lies in one of the eleven residue
classes

$$41 \bmod 130, \quad 81 \bmod 130, \quad 56 \bmod 65, \quad 421 \bmod 455, \quad 331 \bmod 390, \quad
111 \bmod 130,$$
$$151 \bmod 195, \quad 61 \bmod 130, \quad 36 \bmod 65, \quad 271 \bmod 390, \quad 51 \bmod 65 .$$

Step 2 shows that every integer $n \ge 2$ in one of these eleven classes is solvable (with no further
hypothesis on $n$). The two steps together are the statement.

**Step 1: the eleven classes.** Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{210}$ and
$n \not\equiv 0, 1 \pmod{13}$. Each of $5, 10, 15, 30, 35$ divides $210 = 2 \cdot 3 \cdot 5 \cdot 7$, so
$n \equiv 1$ modulo each of these five numbers; and none of them is divisible by the prime 13, so each is
coprime to 13. The residue $k$ of $n$ modulo 13 is one of $2, 3, \dots, 12$. For each $k$ the table below
names a number $m \in \{5, 10, 15, 30, 35\}$ and a number $r$ with $r \equiv k \pmod{13}$ and
$r \equiv 1 \pmod m$; both congruences are shown by writing $r$ out. Then $n - r$ is divisible by 13
(because $n \equiv k \equiv r$) and by $m$ (because $n \equiv 1 \equiv r$), hence, as $13$ and $m$ are
coprime, by $M = 13m$: so $n \equiv r \pmod M$.

| $k = n \bmod 13$ | $m$ | $r$ | $r \equiv k \pmod{13}$ | $r \equiv 1 \pmod m$ | class of $n$ |
|---|---|---|---|---|---|
| 2 | 10 | 41 | $41 = 3 \cdot 13 + 2$ | $41 = 4 \cdot 10 + 1$ | $41 \bmod 130$ |
| 3 | 10 | 81 | $81 = 6 \cdot 13 + 3$ | $81 = 8 \cdot 10 + 1$ | $81 \bmod 130$ |
| 4 | 5 | 56 | $56 = 4 \cdot 13 + 4$ | $56 = 11 \cdot 5 + 1$ | $56 \bmod 65$ |
| 5 | 35 | 421 | $421 = 32 \cdot 13 + 5$ | $421 = 12 \cdot 35 + 1$ | $421 \bmod 455$ |
| 6 | 30 | 331 | $331 = 25 \cdot 13 + 6$ | $331 = 11 \cdot 30 + 1$ | $331 \bmod 390$ |
| 7 | 10 | 111 | $111 = 8 \cdot 13 + 7$ | $111 = 11 \cdot 10 + 1$ | $111 \bmod 130$ |
| 8 | 15 | 151 | $151 = 11 \cdot 13 + 8$ | $151 = 10 \cdot 15 + 1$ | $151 \bmod 195$ |
| 9 | 10 | 61 | $61 = 4 \cdot 13 + 9$ | $61 = 6 \cdot 10 + 1$ | $61 \bmod 130$ |
| 10 | 5 | 36 | $36 = 2 \cdot 13 + 10$ | $36 = 7 \cdot 5 + 1$ | $36 \bmod 65$ |
| 11 | 30 | 271 | $271 = 20 \cdot 13 + 11$ | $271 = 9 \cdot 30 + 1$ | $271 \bmod 390$ |
| 12 | 5 | 51 | $51 = 3 \cdot 13 + 12$ | $51 = 10 \cdot 5 + 1$ | $51 \bmod 65$ |

**Step 2: each of the eleven classes is solvable.** Let $M$ and $r$ be the modulus and the residue of one
of the eleven classes, and let $n \ge 2$ be an integer with $n \equiv r \pmod M$. Write $n = Mt + r$ with an
integer $t$. Since $0 < r < M$ and $n > 0$, we have $Mt = n - r > -M$, so $t > -1$, that is $t \ge 0$.

In each class we name positive integers $a$ and $x$ with $5x = n + a$ and two positive divisors $d_1, d_2$
of $nx$ with $a \mid d_1 + d_2$. As $n \ge 2$ and $a \ge 1$ are positive, [[divisor-pair]] applies and gives
that $x$, $y = (nx/d_1)\,s$ and $z = (nx/d_2)\,s$, with $s = (d_1 + d_2)/a$, are positive integers with
$5xyz = n\,(yz + xz + xy)$; so $n$ is [[solvable]]. In every class $x$, $d_1$, $d_2$ are positive because
$t \ge 0$ and $n > 0$.

- *The class $41 \bmod 130$: $n = 130t + 41$.* Take $a = 89$ and $x = 26(t+1)$; then
  $5x = 130t + 130 = n + 89$. Take $d_1 = t + 1$ and $d_2 = 13n$. Both divide $nx$: $t + 1$ divides
  $x = 26(t+1)$, and $13n$ divides $nx$ because $13 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 1) + (1690t + 533) = 1691t + 534 = 89\,(19t + 6),$$
  since $89 \cdot 19 = 1691$ and $89 \cdot 6 = 534$. So $s = 19t + 6$, and
  $$y = \frac{nx}{t+1}\,s = 26\,n\,(19t + 6), \qquad z = \frac{nx}{13n}\,s = \frac{x}{13}\,s = 2(t+1)(19t+6).$$
- *The class $81 \bmod 130$: $n = 130t + 81$.* Take $a = 49$ and $x = 26(t+1)$; then
  $5x = 130t + 130 = n + 49$. Take $d_1 = t + 1$ and $d_2 = 26n$. Both divide $nx$: $t + 1$ divides
  $x = 26(t+1)$, and $26n$ divides $nx$ because $26 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 1) + (3380t + 2106) = 3381t + 2107 = 49\,(69t + 43),$$
  since $49 \cdot 69 = 3381$ and $49 \cdot 43 = 2107$. So $s = 69t + 43$, and
  $$y = \frac{nx}{t+1}\,s = 26\,n\,(69t + 43), \qquad z = \frac{nx}{26n}\,s = \frac{x}{26}\,s = (t+1)(69t+43).$$
- *The class $56 \bmod 65$: $n = 65t + 56$.* Take $a = 9$ and $x = 13(t+1)$; then
  $5x = 65t + 65 = n + 9$. Take $d_1 = t + 1$ and $d_2 = 13n$. Both divide $nx$: $t + 1$ divides
  $x = 13(t+1)$, and $13n$ divides $nx$ because $13 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 1) + (845t + 728) = 846t + 729 = 9\,(94t + 81),$$
  since $9 \cdot 94 = 846$ and $9 \cdot 81 = 729$. So $s = 94t + 81$, and
  $$y = \frac{nx}{t+1}\,s = 13\,n\,(94t + 81), \qquad z = \frac{nx}{13n}\,s = \frac{x}{13}\,s = (t+1)(94t+81).$$
- *The class $421 \bmod 455$: $n = 455t + 421$.* Take $a = 34$ and $x = 91(t+1)$; then
  $5x = 455t + 455 = n + 34$. Take $d_1 = t + 1$ and $d_2 = 13n$. Both divide $nx$: $t + 1$ divides
  $x = 91(t+1)$, and $13n$ divides $nx$ because $13 \mid x = 13 \cdot 7(t+1)$. Their sum is
  $$d_1 + d_2 = (t + 1) + (5915t + 5473) = 5916t + 5474 = 34\,(174t + 161),$$
  since $34 \cdot 174 = 5916$ and $34 \cdot 161 = 5474$. So $s = 174t + 161$, and
  $$y = \frac{nx}{t+1}\,s = 91\,n\,(174t + 161), \qquad z = \frac{nx}{13n}\,s = \frac{x}{13}\,s = 7(t+1)(174t+161).$$
- *The class $331 \bmod 390$: $n = 390t + 331$.* Take $a = 39$ and $x = 78t + 74$; then
  $5x = 390t + 370 = n + 39$. Take $d_1 = 1$ and $d_2 = 2n$. Both divide $nx$: the first trivially, and
  $2n$ divides $nx$ because $x = 2(39t + 37)$ is even. Their sum is
  $$d_1 + d_2 = 1 + (780t + 662) = 780t + 663 = 39\,(20t + 17),$$
  since $39 \cdot 20 = 780$ and $39 \cdot 17 = 663$. So $s = 20t + 17$, and
  $$y = nx\,s = n\,(78t + 74)(20t + 17), \qquad z = \frac{nx}{2n}\,s = \frac{x}{2}\,s = (39t+37)(20t+17).$$
- *The class $111 \bmod 130$: $n = 130t + 111$.* Take $a = 19$ and $x = 26(t+1)$; then
  $5x = 130t + 130 = n + 19$. Take $d_1 = t + 1$ and $d_2 = 13n$. Both divide $nx$: $t + 1$ divides
  $x = 26(t+1)$, and $13n$ divides $nx$ because $13 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 1) + (1690t + 1443) = 1691t + 1444 = 19\,(89t + 76),$$
  since $19 \cdot 89 = 1691$ and $19 \cdot 76 = 1444$. So $s = 89t + 76$, and
  $$y = \frac{nx}{t+1}\,s = 26\,n\,(89t + 76), \qquad z = \frac{nx}{13n}\,s = \frac{x}{13}\,s = 2(t+1)(89t+76).$$
- *The class $151 \bmod 195$: $n = 195t + 151$.* Take $a = 39$ and $x = 39t + 38$; then
  $5x = 195t + 190 = n + 39$. Take $d_1 = 1$ and $d_2 = x$, divisors of $nx$. Their sum is
  $$d_1 + d_2 = 39t + 39 = 39\,(t + 1).$$
  So $s = t + 1$, and
  $$y = nx\,s = n\,(39t + 38)(t + 1), \qquad z = \frac{nx}{x}\,s = n\,(t + 1).$$
- *The class $61 \bmod 130$: $n = 130t + 61$.* Take $a = 69$ and $x = 26(t+1)$; then
  $5x = 130t + 130 = n + 69$. Take $d_1 = t + 1$ and $d_2 = 26n$. Both divide $nx$: $t + 1$ divides
  $x = 26(t+1)$, and $26n$ divides $nx$ because $26 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 1) + (3380t + 1586) = 3381t + 1587 = 69\,(49t + 23),$$
  since $69 \cdot 49 = 3381$ and $69 \cdot 23 = 1587$. So $s = 49t + 23$, and
  $$y = \frac{nx}{t+1}\,s = 26\,n\,(49t + 23), \qquad z = \frac{nx}{26n}\,s = \frac{x}{26}\,s = (t+1)(49t+23).$$
- *The class $36 \bmod 65$: $n = 65t + 36$.* Take $a = 94$ and $x = 13(t+2)$; then
  $5x = 65t + 130 = n + 94$. Take $d_1 = t + 2$ and $d_2 = 13n$. Both divide $nx$: $t + 2$ divides
  $x = 13(t+2)$, and $13n$ divides $nx$ because $13 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 2) + (845t + 468) = 846t + 470 = 94\,(9t + 5),$$
  since $94 \cdot 9 = 846$ and $94 \cdot 5 = 470$. So $s = 9t + 5$, and
  $$y = \frac{nx}{t+2}\,s = 13\,n\,(9t + 5), \qquad z = \frac{nx}{13n}\,s = \frac{x}{13}\,s = (t+2)(9t+5).$$
- *The class $271 \bmod 390$: $n = 390t + 271$.* Take $a = 39$ and $x = 78t + 62$; then
  $5x = 390t + 310 = n + 39$. Take $d_1 = n$ and $d_2 = 2$. Both divide $nx$: the first trivially, and
  $2$ divides $nx$ because $x = 2(39t + 31)$ is even. Their sum is
  $$d_1 + d_2 = 390t + 273 = 39\,(10t + 7),$$
  since $39 \cdot 10 = 390$ and $39 \cdot 7 = 273$. So $s = 10t + 7$, and
  $$y = \frac{nx}{n}\,s = x\,s = (78t + 62)(10t + 7), \qquad z = \frac{nx}{2}\,s = n\,(39t + 31)(10t + 7).$$
- *The class $51 \bmod 65$: $n = 65t + 51$.* Take $a = 14$ and $x = 13(t+1)$; then
  $5x = 65t + 65 = n + 14$. Take $d_1 = 1$ and $d_2 = 13$. Both divide $nx$: the first trivially, the
  second because $13 \mid x$. Their sum is $14 = 14 \cdot 1$, so $s = 1$, and
  $$y = nx = 13\,n\,(t + 1), \qquad z = \frac{nx}{13} = n\,(t + 1).$$

The eleven triples, for $n = Mt + r$ with $t \ge 0$:

| class of $n$ | $a$ | $x$ | $s$ | $y$ | $z$ |
|---|---|---|---|---|---|
| $41 \bmod 130$ | 89 | $26(t+1)$ | $19t+6$ | $26ns$ | $2(t+1)s$ |
| $81 \bmod 130$ | 49 | $26(t+1)$ | $69t+43$ | $26ns$ | $(t+1)s$ |
| $56 \bmod 65$ | 9 | $13(t+1)$ | $94t+81$ | $13ns$ | $(t+1)s$ |
| $421 \bmod 455$ | 34 | $91(t+1)$ | $174t+161$ | $91ns$ | $7(t+1)s$ |
| $331 \bmod 390$ | 39 | $78t+74$ | $20t+17$ | $nxs$ | $(39t+37)s$ |
| $111 \bmod 130$ | 19 | $26(t+1)$ | $89t+76$ | $26ns$ | $2(t+1)s$ |
| $151 \bmod 195$ | 39 | $39t+38$ | $t+1$ | $nxs$ | $ns$ |
| $61 \bmod 130$ | 69 | $26(t+1)$ | $49t+23$ | $26ns$ | $(t+1)s$ |
| $36 \bmod 65$ | 94 | $13(t+2)$ | $9t+5$ | $13ns$ | $(t+2)s$ |
| $271 \bmod 390$ | 39 | $78t+62$ | $10t+7$ | $xs$ | $n(39t+31)s$ |
| $51 \bmod 65$ | 14 | $13(t+1)$ | $1$ | $13n(t+1)$ | $n(t+1)$ |

**The Lean form.** There are twelve Lean theorems. `layer_13` is the statement itself: for a natural number
$n$ with $2 \le n$, $n \bmod 210 = 1$, $n \bmod 13 \ne 0$ and $n \bmod 13 \ne 1$, the number $n$ is
solvable. It is proved as in Step 1, by reducing to the other eleven. These are Step 2, one theorem for each
class, named `mod_130_41`, `mod_130_81`, `mod_65_56`, `mod_455_421`, `mod_390_331`, `mod_130_111`,
`mod_195_151`, `mod_130_61`, `mod_65_36`, `mod_390_271` and `mod_65_51`: if $2 \le n$ and $n \bmod M = r$,
then $n$ is solvable. Each is proved by giving the triple $x, y, z$ of the table directly, written in
$t = \lfloor n/M \rfloor$, without passing through the divisor-pair lemma.

## Notes
The eleven classes hold for every $n \ge 2$ in them, not only for $n \equiv 1 \pmod{210}$; the classes
modulo 65 contain even $n$ and multiples of 3 and 7 as well (for example $n = 36$:
$\tfrac{5}{36} = \tfrac{1}{26} + \tfrac{1}{2340} + \tfrac{1}{10}$). The hypothesis $n \equiv 1 \pmod{210}$ is
used through the divisors $5, 10, 15, 30, 35$ of 210 only: the residue 5 modulo 13 is the one that needs
$n \equiv 1 \pmod 7$ (its class is modulo $455 = 5 \cdot 7 \cdot 13$), the residues 6 and 11 need
$n \equiv 1 \pmod{30}$, and the residue 8 needs $n \equiv 1 \pmod{15}$. The eleven Lean theorems `mod_M_r`
are results in the form the problem asks for.

In seven of the classes $a$ does not divide the modulus ($a = 89, 49, 9, 34, 19, 69, 94$ against
$M = 130, 130, 65, 455, 130, 130, 65$): there $d_1 = x/c$ and $d_2 = c'n$, so that
$5c\,(d_1 + d_2) = (1 + 5cc')\,n + a$, and $a$ is a divisor of $1 + 5cc'$. For instance
$1 + 5 \cdot 13 \cdot 13 = 846 = 9 \cdot 94$ gives both $a = 9$ (class $56 \bmod 65$) and $a = 94$ (class
$36 \bmod 65$); $1 + 5 \cdot 26 \cdot 13 = 1691 = 19 \cdot 89$ gives $a = 19$ and $a = 89$;
$1 + 5 \cdot 26 \cdot 26 = 3381 = 49 \cdot 69$ gives $a = 49$ and $a = 69$; and
$1 + 5 \cdot 91 \cdot 13 = 5916 = 34 \cdot 174$ gives $a = 34$.

The table was found by the search in `code/minimal_classes.py`; `code/check_layer13.py` tries to break
Step 1 and Step 2 by exact arithmetic (exploration, not part of the proof). Together with the classes
modulo 5, the multiples of 2, 3, 7 and 13, the class 1 modulo 5 outside 1 modulo 36 and the class 1 modulo 10
outside 0 and 1 modulo 7, this layer leaves the classes of primes with
$n \equiv 1 \pmod{16380}$, where $16380 = 1260 \cdot 13$.
