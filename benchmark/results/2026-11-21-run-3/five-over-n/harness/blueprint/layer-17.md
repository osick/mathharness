---
kind: proposition
title: The class 1 modulo 210, outside 0 and 1 modulo 17
lean: [FiveOverN.layer_17, FiveOverN.mod_170_121, FiveOverN.mod_255_241, FiveOverN.mod_1190_701, FiveOverN.mod_510_481, FiveOverN.mod_255_91, FiveOverN.mod_510_211, FiveOverN.mod_85_76, FiveOverN.mod_170_111, FiveOverN.mod_595_316, FiveOverN.mod_3570_2731, FiveOverN.mod_85_46, FiveOverN.mod_1190_421, FiveOverN.mod_1190_1051, FiveOverN.mod_170_151, FiveOverN.mod_85_16]
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{210}$ and $n \not\equiv 0, 1 \pmod{17}$ is [[solvable]].

## Proof
The proof has two steps. Step 1 shows that every $n$ as in the statement lies in one of the fifteen residue
classes

$$121 \bmod 170, \quad 241 \bmod 255, \quad 701 \bmod 1190, \quad 481 \bmod 510, \quad 91 \bmod 255, \quad
211 \bmod 510, \quad 76 \bmod 85, \quad 111 \bmod 170,$$
$$316 \bmod 595, \quad 2731 \bmod 3570, \quad 46 \bmod 85, \quad 421 \bmod 1190, \quad 1051 \bmod 1190, \quad
151 \bmod 170, \quad 16 \bmod 85 .$$

Step 2 shows that every integer $n \ge 2$ in one of these fifteen classes is solvable (with no further
hypothesis on $n$). The two steps together are the statement.

**Step 1: the fifteen classes.** Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{210}$ and
$n \not\equiv 0, 1 \pmod{17}$. Each of $5, 10, 15, 30, 35, 70, 210$ divides
$210 = 2 \cdot 3 \cdot 5 \cdot 7$, so $n \equiv 1$ modulo each of these seven numbers; and none of them is
divisible by the prime 17, so each is coprime to 17. The residue $k$ of $n$ modulo 17 is one of
$2, 3, \dots, 16$. For each $k$ the table below names a number $m \in \{5, 10, 15, 30, 35, 70, 210\}$ and a
number $r$ with $r \equiv k \pmod{17}$ and $r \equiv 1 \pmod m$; both congruences are shown by writing $r$
out. Then $n - r$ is divisible by 17 (because $n \equiv k \equiv r$) and by $m$ (because
$n \equiv 1 \equiv r$), hence, as $17$ and $m$ are coprime, by $M = 17m$: so $n \equiv r \pmod M$.

| $k = n \bmod 17$ | $m$ | $r$ | $r \equiv k \pmod{17}$ | $r \equiv 1 \pmod m$ | class of $n$ |
|---|---|---|---|---|---|
| 2 | 10 | 121 | $121 = 7 \cdot 17 + 2$ | $121 = 12 \cdot 10 + 1$ | $121 \bmod 170$ |
| 3 | 15 | 241 | $241 = 14 \cdot 17 + 3$ | $241 = 16 \cdot 15 + 1$ | $241 \bmod 255$ |
| 4 | 70 | 701 | $701 = 41 \cdot 17 + 4$ | $701 = 10 \cdot 70 + 1$ | $701 \bmod 1190$ |
| 5 | 30 | 481 | $481 = 28 \cdot 17 + 5$ | $481 = 16 \cdot 30 + 1$ | $481 \bmod 510$ |
| 6 | 15 | 91 | $91 = 5 \cdot 17 + 6$ | $91 = 6 \cdot 15 + 1$ | $91 \bmod 255$ |
| 7 | 30 | 211 | $211 = 12 \cdot 17 + 7$ | $211 = 7 \cdot 30 + 1$ | $211 \bmod 510$ |
| 8 | 5 | 76 | $76 = 4 \cdot 17 + 8$ | $76 = 15 \cdot 5 + 1$ | $76 \bmod 85$ |
| 9 | 10 | 111 | $111 = 6 \cdot 17 + 9$ | $111 = 11 \cdot 10 + 1$ | $111 \bmod 170$ |
| 10 | 35 | 316 | $316 = 18 \cdot 17 + 10$ | $316 = 9 \cdot 35 + 1$ | $316 \bmod 595$ |
| 11 | 210 | 2731 | $2731 = 160 \cdot 17 + 11$ | $2731 = 13 \cdot 210 + 1$ | $2731 \bmod 3570$ |
| 12 | 5 | 46 | $46 = 2 \cdot 17 + 12$ | $46 = 9 \cdot 5 + 1$ | $46 \bmod 85$ |
| 13 | 70 | 421 | $421 = 24 \cdot 17 + 13$ | $421 = 6 \cdot 70 + 1$ | $421 \bmod 1190$ |
| 14 | 70 | 1051 | $1051 = 61 \cdot 17 + 14$ | $1051 = 15 \cdot 70 + 1$ | $1051 \bmod 1190$ |
| 15 | 10 | 151 | $151 = 8 \cdot 17 + 15$ | $151 = 15 \cdot 10 + 1$ | $151 \bmod 170$ |
| 16 | 5 | 16 | $16 = 0 \cdot 17 + 16$ | $16 = 3 \cdot 5 + 1$ | $16 \bmod 85$ |

**Step 2: each of the fifteen classes is solvable.** Let $M$ and $r$ be the modulus and the residue of one
of the fifteen classes, and let $n \ge 2$ be an integer with $n \equiv r \pmod M$. Write $n = Mt + r$ with
an integer $t$. Since $0 < r < M$ and $n > 0$, we have $Mt = n - r > -M$, so $t > -1$, that is $t \ge 0$.

In each class we name positive integers $a$ and $x$ with $5x = n + a$ and two positive divisors $d_1, d_2$
of $nx$ with $a \mid d_1 + d_2$. As $n \ge 2$ and $a \ge 1$ are positive, [[divisor-pair]] applies and gives
that $x$, $y = (nx/d_1)\,s$ and $z = (nx/d_2)\,s$, with $s = (d_1 + d_2)/a$, are positive integers with
$5xyz = n\,(yz + xz + xy)$; so $n$ is [[solvable]]. In every class $x$, $d_1$, $d_2$ are positive because
$t \ge 0$ and $n > 0$.

- *The class $121 \bmod 170$: $n = 170t + 121$.* Take $a = 49$ and $x = 34(t+1)$; then
  $5x = 170t + 170 = n + 49$. Take $d_1 = t + 1$ and $d_2 = 17n$. Both divide $nx$: $t + 1$ divides
  $x = 34(t+1)$, and $17n$ divides $nx$ because $17 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 1) + (2890t + 2057) = 2891t + 2058 = 49\,(59t + 42),$$
  since $49 \cdot 59 = 2891$ and $49 \cdot 42 = 2058$. So $s = 59t + 42$, and
  $$y = \frac{nx}{t+1}\,s = 34\,n\,(59t + 42), \qquad z = \frac{nx}{17n}\,s = \frac{x}{17}\,s = 2(t+1)(59t+42).$$
- *The class $241 \bmod 255$: $n = 255t + 241$.* Take $a = 14$ and $x = 51(t+1)$; then
  $5x = 255t + 255 = n + 14$. Take $d_1 = t + 1$ and $d_2 = 51n$. Both divide $nx$: $t + 1$ divides
  $x = 51(t+1)$, and $51n$ divides $nx$ because $51 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 1) + (13005t + 12291) = 13006t + 12292 = 14\,(929t + 878),$$
  since $14 \cdot 929 = 13006$ and $14 \cdot 878 = 12292$. So $s = 929t + 878$, and
  $$y = \frac{nx}{t+1}\,s = 51\,n\,(929t + 878), \qquad z = \frac{nx}{51n}\,s = \frac{x}{51}\,s = (t+1)(929t+878).$$
- *The class $701 \bmod 1190$: $n = 1190t + 701$.* Take $a = 34$ and $x = 238t + 147 = 7(34t + 21)$; then
  $5x = 1190t + 735 = n + 34$. Take $d_1 = 1$ and $d_2 = nx/7 = n(34t + 21)$. Both divide $nx$: the first
  trivially, the second because $nx = 7 \cdot n(34t+21)$. Now
  $$n\,(34t + 21) = (1190t + 701)(34t + 21) = 40460t^2 + 24990t + 23834t + 14721 = 40460t^2 + 48824t + 14721,$$
  so
  $$d_1 + d_2 = 40460t^2 + 48824t + 14722 = 34\,(1190t^2 + 1436t + 433),$$
  since $34 \cdot 1190 = 40460$, $34 \cdot 1436 = 48824$ and $34 \cdot 433 = 14722$. So
  $s = 1190t^2 + 1436t + 433$, and
  $$y = nx\,s = n\,(238t + 147)(1190t^2 + 1436t + 433), \qquad z = \frac{nx}{nx/7}\,s = 7s = 7\,(1190t^2 + 1436t + 433).$$
- *The class $481 \bmod 510$: $n = 510t + 481$.* Take $a = 29$ and $x = 102(t+1)$; then
  $5x = 510t + 510 = n + 29$. Take $d_1 = t + 1$ and $d_2 = 17n$. Both divide $nx$: $t + 1$ divides
  $x = 102(t+1)$, and $17n$ divides $nx$ because $17 \mid x = 17 \cdot 6(t+1)$. Their sum is
  $$d_1 + d_2 = (t + 1) + (8670t + 8177) = 8671t + 8178 = 29\,(299t + 282),$$
  since $29 \cdot 299 = 8671$ and $29 \cdot 282 = 8178$. So $s = 299t + 282$, and
  $$y = \frac{nx}{t+1}\,s = 102\,n\,(299t + 282), \qquad z = \frac{nx}{17n}\,s = \frac{x}{17}\,s = 6(t+1)(299t+282).$$
- *The class $91 \bmod 255$: $n = 255t + 91$.* Take $a = 929$ and $x = 51(t+4)$; then
  $5x = 255t + 1020 = n + 929$. Take $d_1 = t + 4$ and $d_2 = 51n$. Both divide $nx$: $t + 4$ divides
  $x = 51(t+4)$, and $51n$ divides $nx$ because $51 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 4) + (13005t + 4641) = 13006t + 4645 = 929\,(14t + 5),$$
  since $929 \cdot 14 = 13006$ and $929 \cdot 5 = 4645$. So $s = 14t + 5$, and
  $$y = \frac{nx}{t+4}\,s = 51\,n\,(14t + 5), \qquad z = \frac{nx}{51n}\,s = \frac{x}{51}\,s = (t+4)(14t+5).$$
- *The class $211 \bmod 510$: $n = 510t + 211$.* Take $a = 299$ and $x = 102(t+1)$; then
  $5x = 510t + 510 = n + 299$. Take $d_1 = t + 1$ and $d_2 = 17n$. Both divide $nx$: $t + 1$ divides
  $x = 102(t+1)$, and $17n$ divides $nx$ because $17 \mid x = 17 \cdot 6(t+1)$. Their sum is
  $$d_1 + d_2 = (t + 1) + (8670t + 3587) = 8671t + 3588 = 299\,(29t + 12),$$
  since $299 \cdot 29 = 8671$ and $299 \cdot 12 = 3588$. So $s = 29t + 12$, and
  $$y = \frac{nx}{t+1}\,s = 102\,n\,(29t + 12), \qquad z = \frac{nx}{17n}\,s = \frac{x}{17}\,s = 6(t+1)(29t+12).$$
- *The class $76 \bmod 85$: $n = 85t + 76$.* Take $a = 9$ and $x = 17(t+1)$; then
  $5x = 85t + 85 = n + 9$. Take $d_1 = 1$ and $d_2 = 17$. Both divide $nx$: the first trivially, the
  second because $17 \mid x$. Their sum is $18 = 9 \cdot 2$, so $s = 2$, and
  $$y = 2nx = 34\,n\,(t + 1), \qquad z = \frac{nx}{17} \cdot 2 = 2\,n\,(t + 1).$$
- *The class $111 \bmod 170$: $n = 170t + 111$.* Take $a = 59$ and $x = 34(t+1)$; then
  $5x = 170t + 170 = n + 59$. Take $d_1 = t + 1$ and $d_2 = 17n$. Both divide $nx$: $t + 1$ divides
  $x = 34(t+1)$, and $17n$ divides $nx$ because $17 \mid x$. Their sum is
  $$d_1 + d_2 = (t + 1) + (2890t + 1887) = 2891t + 1888 = 59\,(49t + 32),$$
  since $59 \cdot 49 = 2891$ and $59 \cdot 32 = 1888$. So $s = 49t + 32$, and
  $$y = \frac{nx}{t+1}\,s = 34\,n\,(49t + 32), \qquad z = \frac{nx}{17n}\,s = \frac{x}{17}\,s = 2(t+1)(49t+32).$$
- *The class $316 \bmod 595$: $n = 595t + 316$.* Take $a = 34$ and $x = 119t + 70 = 7(17t + 10)$; then
  $5x = 595t + 350 = n + 34$. Take $d_1 = nx/7 = n(17t + 10)$ and $d_2 = x = 7(17t + 10)$. Both divide
  $nx$: the first because $nx = 7 \cdot n(17t + 10)$, the second trivially. Their sum is
  $$d_1 + d_2 = (17t + 10)(n + 7) = (17t + 10)(595t + 323) = 17\,(17t + 10)(35t + 19),$$
  since $17 \cdot 35 = 595$ and $17 \cdot 19 = 323$. The integer $(17t + 10)(35t + 19)$ is even: if $t$ is
  even, then $17t + 10$ is even; if $t$ is odd, then $35t + 19$ is even. So $34 \mid d_1 + d_2$, with
  $s = (17t+10)(35t+19)/2$, a positive integer, and
  $$y = \frac{nx}{nx/7}\,s = 7s = 7\,\frac{(17t+10)(35t+19)}{2}, \qquad
    z = \frac{nx}{x}\,s = ns = n\,\frac{(17t+10)(35t+19)}{2}.$$
- *The class $2731 \bmod 3570$: $n = 3570t + 2731$.* Take $a = 119$ and $x = 714t + 570 = 6(119t + 95)$;
  then $5x = 3570t + 2850 = n + 119$. Take $d_1 = n$ and $d_2 = 6$. Both divide $nx$: the first trivially,
  the second because $6 \mid x$. Their sum is
  $$d_1 + d_2 = 3570t + 2737 = 119\,(30t + 23),$$
  since $119 \cdot 30 = 3570$ and $119 \cdot 23 = 2737$. So $s = 30t + 23$, and
  $$y = \frac{nx}{n}\,s = x\,s = (714t + 570)(30t + 23), \qquad z = \frac{nx}{6}\,s = n\,(119t + 95)(30t + 23).$$
- *The class $46 \bmod 85$: $n = 85t + 46$.* Take $a = 34$ and $x = 17t + 16$; then
  $5x = 85t + 80 = n + 34$. Take $d_1 = n$ and $d_2 = nx$, positive divisors of $nx$. Their sum is
  $$d_1 + d_2 = n\,(1 + x) = n\,(17t + 17) = 17\,n\,(t + 1).$$
  The integer $n(t+1)$ is even: if $t$ is even, then $n = 85t + 46$ is even; if $t$ is odd, then $t + 1$
  is even. So $34 \mid d_1 + d_2$, with $s = n(t+1)/2$, a positive integer, and
  $$y = \frac{nx}{n}\,s = x s = (17t + 16)\,\frac{n(t+1)}{2}, \qquad z = \frac{nx}{nx}\,s = s = \frac{n(t+1)}{2}.$$
- *The class $421 \bmod 1190$: $n = 1190t + 421$.* Take $a = 34$ and $x = 238t + 91 = 7(34t + 13)$; then
  $5x = 1190t + 455 = n + 34$. Take $d_1 = 1$ and $d_2 = nx/7 = n(34t + 13)$. Both divide $nx$: the first
  trivially, the second because $nx = 7 \cdot n(34t+13)$. Now
  $$n\,(34t + 13) = (1190t + 421)(34t + 13) = 40460t^2 + 15470t + 14314t + 5473 = 40460t^2 + 29784t + 5473,$$
  so
  $$d_1 + d_2 = 40460t^2 + 29784t + 5474 = 34\,(1190t^2 + 876t + 161),$$
  since $34 \cdot 1190 = 40460$, $34 \cdot 876 = 29784$ and $34 \cdot 161 = 5474$. So
  $s = 1190t^2 + 876t + 161$, and
  $$y = nx\,s = n\,(238t + 91)(1190t^2 + 876t + 161), \qquad z = \frac{nx}{nx/7}\,s = 7s = 7\,(1190t^2 + 876t + 161).$$
- *The class $1051 \bmod 1190$: $n = 1190t + 1051$.* Take $a = 119$ and $x = 238t + 234 = 2(119t + 117)$;
  then $5x = 1190t + 1170 = n + 119$. Take $d_1 = x/2 = 119t + 117$ and $d_2 = 2$. Both divide $nx$,
  because both divide $x = 2(119t + 117)$. Their sum is
  $$d_1 + d_2 = 119t + 119 = 119\,(t + 1).$$
  So $s = t + 1$, and
  $$y = \frac{nx}{x/2}\,s = 2\,n\,(t + 1), \qquad z = \frac{nx}{2}\,s = n\,(119t + 117)(t + 1).$$
- *The class $151 \bmod 170$: $n = 170t + 151$.* Take $a = 19$ and $x = 34(t+1)$; then
  $5x = 170t + 170 = n + 19$. Take $d_1 = t + 1$ and $d_2 = n$. Both divide $nx$: $t + 1$ divides
  $x = 34(t+1)$, and $n$ divides $nx$ trivially. Their sum is
  $$d_1 + d_2 = (t + 1) + (170t + 151) = 171t + 152 = 19\,(9t + 8),$$
  since $19 \cdot 9 = 171$ and $19 \cdot 8 = 152$. So $s = 9t + 8$, and
  $$y = \frac{nx}{t+1}\,s = 34\,n\,(9t + 8), \qquad z = \frac{nx}{n}\,s = x\,s = 34(t+1)(9t+8).$$
- *The class $16 \bmod 85$: $n = 85t + 16$.* Take $a = 34$ and $x = 17t + 10$; then
  $5x = 85t + 50 = n + 34$. Take $d_1 = x$ and $d_2 = nx$, positive divisors of $nx$. Their sum is
  $$d_1 + d_2 = x\,(1 + n) = x\,(85t + 17) = 17\,x\,(5t + 1).$$
  The integer $x(5t+1) = (17t+10)(5t+1)$ is even: if $t$ is even, then $17t + 10$ is even; if $t$ is odd,
  then $5t + 1$ is even. So $34 \mid d_1 + d_2$, with $s = x(5t+1)/2$, a positive integer, and
  $$y = \frac{nx}{x}\,s = n s = n\,\frac{(17t+10)(5t+1)}{2}, \qquad z = \frac{nx}{nx}\,s = s = \frac{(17t+10)(5t+1)}{2}.$$

The fifteen triples, for $n = Mt + r$ with $t \ge 0$:

| class of $n$ | $a$ | $x$ | $s$ | $y$ | $z$ |
|---|---|---|---|---|---|
| $121 \bmod 170$ | 49 | $34(t+1)$ | $59t+42$ | $34ns$ | $2(t+1)s$ |
| $241 \bmod 255$ | 14 | $51(t+1)$ | $929t+878$ | $51ns$ | $(t+1)s$ |
| $701 \bmod 1190$ | 34 | $238t+147$ | $1190t^2+1436t+433$ | $nxs$ | $7s$ |
| $481 \bmod 510$ | 29 | $102(t+1)$ | $299t+282$ | $102ns$ | $6(t+1)s$ |
| $91 \bmod 255$ | 929 | $51(t+4)$ | $14t+5$ | $51ns$ | $(t+4)s$ |
| $211 \bmod 510$ | 299 | $102(t+1)$ | $29t+12$ | $102ns$ | $6(t+1)s$ |
| $76 \bmod 85$ | 9 | $17(t+1)$ | $2$ | $34n(t+1)$ | $2n(t+1)$ |
| $111 \bmod 170$ | 59 | $34(t+1)$ | $49t+32$ | $34ns$ | $2(t+1)s$ |
| $316 \bmod 595$ | 34 | $119t+70$ | $(17t+10)(35t+19)/2$ | $7s$ | $ns$ |
| $2731 \bmod 3570$ | 119 | $714t+570$ | $30t+23$ | $xs$ | $n(119t+95)s$ |
| $46 \bmod 85$ | 34 | $17t+16$ | $n(t+1)/2$ | $xs$ | $s$ |
| $421 \bmod 1190$ | 34 | $238t+91$ | $1190t^2+876t+161$ | $nxs$ | $7s$ |
| $1051 \bmod 1190$ | 119 | $238t+234$ | $t+1$ | $2n(t+1)$ | $n(119t+117)(t+1)$ |
| $151 \bmod 170$ | 19 | $34(t+1)$ | $9t+8$ | $34ns$ | $34(t+1)s$ |
| $16 \bmod 85$ | 34 | $17t+10$ | $(17t+10)(5t+1)/2$ | $ns$ | $s$ |

**The Lean form.** There are sixteen Lean theorems. `layer_17` is the statement itself: for a natural
number $n$ with $2 \le n$, $n \bmod 210 = 1$, $n \bmod 17 \ne 0$ and $n \bmod 17 \ne 1$, the number $n$ is
solvable. It is proved as in Step 1, by reducing to the other fifteen. These are Step 2, one theorem for
each class, named `mod_170_121`, `mod_255_241`, `mod_1190_701`, `mod_510_481`, `mod_255_91`, `mod_510_211`,
`mod_85_76`, `mod_170_111`, `mod_595_316`, `mod_3570_2731`, `mod_85_46`, `mod_1190_421`, `mod_1190_1051`,
`mod_170_151` and `mod_85_16`: if $2 \le n$ and $n \bmod M = r$, then $n$ is solvable. Each is proved by
giving the triple $x, y, z$ of the table directly, without passing through the divisor-pair lemma. For
twelve of the classes the triple is written in $t = \lfloor n/M \rfloor$. For the three classes with a
division by 2 the Lean proof splits by the parity of $t$, that is by the residue of $n$ modulo $2M$, and
writes the triple in $u = \lfloor n/(2M) \rfloor$:

| class of $n$ | $t$ | $n$ | $x$ | $s$ |
|---|---|---|---|---|
| $316 \bmod 595$ | $2u$ | $1190u+316$ | $238u+70$ | $(17u+5)(70u+19)$ |
| $316 \bmod 595$ | $2u+1$ | $1190u+911$ | $238u+189$ | $(34u+27)(35u+27)$ |
| $46 \bmod 85$ | $2u$ | $170u+46$ | $34u+16$ | $(85u+23)(2u+1)$ |
| $46 \bmod 85$ | $2u+1$ | $170u+131$ | $34u+33$ | $(170u+131)(u+1)$ |
| $16 \bmod 85$ | $2u$ | $170u+16$ | $34u+10$ | $(17u+5)(10u+1)$ |
| $16 \bmod 85$ | $2u+1$ | $170u+101$ | $34u+27$ | $(34u+27)(5u+3)$ |

with $y = 7s$, $z = ns$ in the class $316 \bmod 595$, with $y = xs$, $z = s$ in the class $46 \bmod 85$, and
with $y = ns$, $z = s$ in the class $16 \bmod 85$.

## Notes
The fifteen classes hold for every $n \ge 2$ in them, not only for $n \equiv 1 \pmod{210}$; the classes
with an odd modulus contain even $n$ as well (for example $n = 16$:
$\tfrac{5}{16} = \tfrac{1}{10} + \tfrac{1}{80} + \tfrac{1}{5}$). The hypothesis $n \equiv 1 \pmod{210}$ is
used through the divisors $5, 10, 15, 30, 35, 70, 210$ of 210 only. In this table the residue 11 modulo 17
is the one that uses all of it: its class is modulo $3570 = 210 \cdot 17$, and the identity uses $6 \mid x$
and $119 \mid n + 6$. The classes for the residues 4, 13 and 14 use $n \equiv 1 \pmod{70}$, the class for the
residue 10 uses $n \equiv 1 \pmod{35}$, those for the residues 5 and 7 use $n \equiv 1 \pmod{30}$, and those
for the residues 3 and 6 use $n \equiv 1 \pmod{15}$. (These are the classes the search proposed; it is not shown
that no identity exists on a class with a smaller modulus.) The fifteen Lean theorems `mod_M_r` are results
in the form the problem asks for.

In seven of the classes $a$ does not divide the modulus ($a = 49, 14, 29, 929, 299, 59, 19$ against
$M = 170, 255, 510, 255, 510, 170, 170$): there $d_1 = x/c$ and $d_2 = c'n$, so that
$5c\,(d_1 + d_2) = (1 + 5cc')\,n + a$, and $a$ is a divisor of $1 + 5cc'$. For instance
$1 + 5 \cdot 34 \cdot 17 = 2891 = 49 \cdot 59$ gives both $a = 49$ (class $121 \bmod 170$) and $a = 59$
(class $111 \bmod 170$); $1 + 5 \cdot 102 \cdot 17 = 8671 = 29 \cdot 299$ gives $a = 29$ and $a = 299$;
$1 + 5 \cdot 51 \cdot 51 = 13006 = 14 \cdot 929$ gives $a = 14$ and $a = 929$; and
$1 + 5 \cdot 34 \cdot 1 = 171 = 9 \cdot 19$ gives $a = 19$. The residue 6 modulo 17 is the one that resisted
longest in the search: it needs the large cofactor $a = 929$, a prime, where the other classes get by with
$a \le 299$.

In the two classes modulo 1190 with $a = 34$, $d_1 = 1$ and $d_2 = nx/7$, the divisibility
$34 \mid 1 + n\,(x/7)$ is the congruence $n \cdot (x/7) \equiv -1 \pmod{34}$: for $n \equiv 701 \pmod{1190}$
both $n$ and $x/7 = 34t + 21$ are $\equiv 21 \pmod{34}$ and $21^2 = 441 = 13 \cdot 34 - 1$; for
$n \equiv 421 \pmod{1190}$ both are $\equiv 13 \pmod{34}$ and $13^2 = 169 = 5 \cdot 34 - 1$.

The table was found by the search in `code/minimal_classes.py` and `code/check_layers.py`;
`code/check_layer17.py` tries to break Step 1 and Step 2 by exact arithmetic (exploration, not part of the
proof). Together with the classes modulo 5, the multiples of 2, 3, 7, 13 and 17, the class 1 modulo 5
outside 1 modulo 36, the class 1 modulo 10 outside 0 and 1 modulo 7 and the class 1 modulo 210 outside 0 and
1 modulo 13, this layer leaves the classes of primes with $n \equiv 1 \pmod{278460}$, where
$278460 = 16380 \cdot 17$.
