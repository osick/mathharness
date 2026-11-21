# What the harness presents as proved

Every statement that `mh status` shows as reviewed or verified, in the order of the argument.

## The divisor-pair lemma [divisor-pair] - verified (Lean)

Let $n$ and $a$ be positive integers and let $x$ be an integer with $5x = n + a$. Let $d_1$ and $d_2$ be
positive divisors of $nx$ such that $a$ divides $d_1 + d_2$. Put

$$s = \frac{d_1 + d_2}{a}, \qquad y = \frac{nx}{d_1}\, s, \qquad z = \frac{nx}{d_2}\, s .$$

Then $x, y, z$ are positive integers and $5xyz = n\,(yz + xz + xy)$. In particular $n$ is [[solvable]].

(The Lean form states the three divisibility hypotheses by witnesses: natural numbers $e_1, e_2, s$ with
$nx = d_1 e_1$, $nx = d_2 e_2$ and $d_1 + d_2 = a s$; its conclusion is that $n$ is solvable.)

**Proof.** Since $n$ and $a$ are positive, $5x = n + a > 0$, so $x$ is a positive integer and $nx$ is a positive
integer. Put $e_1 = nx/d_1$ and $e_2 = nx/d_2$. These are positive integers, because $d_1$ and $d_2$ are
positive divisors of the positive integer $nx$, and

$$nx = d_1 e_1 = d_2 e_2 .$$

The number $s$ is an integer because $a$ divides $d_1 + d_2$, and it is positive because $d_1 + d_2 > 0$ and
$a > 0$; by its definition $d_1 + d_2 = a s$. Hence $y = e_1 s$ and $z = e_2 s$ are positive integers.

It remains to check the equation. First,

$$yz + xz + xy = e_1 e_2 s^2 + x s\,(e_1 + e_2),$$

so

$$n\,(yz + xz + xy) = n e_1 e_2 s^2 + s\,(nx \cdot e_1 + nx \cdot e_2).$$

In the bracket, replace $nx$ by $d_2 e_2$ in the first product and by $d_1 e_1$ in the second:

$$nx \cdot e_1 + nx \cdot e_2 = d_2 e_2 e_1 + d_1 e_1 e_2 = (d_1 + d_2)\, e_1 e_2 = a s\, e_1 e_2 .$$

Therefore

$$n\,(yz + xz + xy) = n e_1 e_2 s^2 + a e_1 e_2 s^2 = (n + a)\, e_1 e_2 s^2 = 5x\, e_1 e_2 s^2
  = 5x \cdot (e_1 s)(e_2 s) = 5xyz .$$

So $x, y, z$ are positive integers with $5xyz = n(yz + xz + xy)$, which is the definition of $n$ being
[[solvable]].

## The classes 0, 2, 3, 4 modulo 5 [classes-mod-5] - verified (Lean)

Every integer $n \ge 2$ with $n \not\equiv 1 \pmod 5$ is [[solvable]].

Explicitly: write $n = 5k + r$ with integers $k \ge 0$ and $r \in \{0, 2, 3, 4\}$. Then the following
$x, y, z$ are positive integers with $5xyz = n\,(yz + xz + xy)$:

| $r$ | $x$ | $y$ | $z$ |
|---|---|---|---|
| $0$ | $2k$ | $3k$ | $6k$ |
| $2$ | $k+1$ | $(k+1)(2k+1)$ | $n(2k+1)$ |
| $3$ | $k+1$ | $n(k+1)$ | $n(k+1)$ |
| $4$ | $k+1$ | $2n(k+1)$ | $2n(k+1)$ |

(The four Lean theorems state the first sentence, one theorem for each residue $r \in \{0, 2, 3, 4\}$:
if $n \ge 2$ and $n \bmod 5 = r$, then $n$ is solvable.)

**Proof.** Let $n \ge 2$ with $n \not\equiv 1 \pmod 5$, and write $n = 5k + r$ with $k \ge 0$ an integer and
$r \in \{0, 2, 3, 4\}$ the remainder of $n$ modulo 5. It is enough to prove the explicit claim for each $r$:
positive integers $x, y, z$ with $5xyz = n(yz + xz + xy)$ show that $n$ is [[solvable]].

**The case $r = 0$.** Here $n = 5k$, and $k \ge 1$ because $n \ge 2$. The numbers $x = 2k$, $y = 3k$, $z = 6k$
are positive integers, and

$$5xyz = 5 \cdot 36 k^3 = 180 k^3, \qquad n\,(yz + xz + xy) = 5k\,(18k^2 + 12k^2 + 6k^2) = 5k \cdot 36 k^2 = 180k^3 .$$

**The cases $r = 2, 3, 4$.** Put $x = k + 1$ and $a = 5 - r \in \{3, 2, 1\}$. Then $n \ge 2$ and $a \ge 1$ are
positive integers and $5x = 5k + 5 = n + a$, so [[divisor-pair]] applies to any two positive divisors
$d_1, d_2$ of $nx$ with $a \mid d_1 + d_2$, and gives positive integers $x$, $y = (nx/d_1)s$, $z = (nx/d_2)s$
with $s = (d_1 + d_2)/a$ and $5xyz = n(yz + xz + xy)$.

- $r = 4$, $a = 1$: take $d_1 = d_2 = 1$. Both divide $nx$, and $a = 1$ divides $d_1 + d_2 = 2$, with
  $s = 2$. The lemma gives $y = z = 2nx = 2n(k+1)$.
- $r = 3$, $a = 2$: take $d_1 = d_2 = 1$. Both divide $nx$, and $a = 2$ divides $d_1 + d_2 = 2$, with
  $s = 1$. The lemma gives $y = z = nx = n(k+1)$.
- $r = 2$, $a = 3$: take $d_1 = n$ and $d_2 = x$. Both are positive divisors of $nx$, and
  $d_1 + d_2 = (5k + 2) + (k + 1) = 6k + 3 = 3(2k+1)$ is divisible by $a = 3$, with $s = 2k + 1$. The lemma
  gives $y = (nx/n)\,s = x(2k+1) = (k+1)(2k+1)$ and $z = (nx/x)\,s = n(2k+1)$.

In each case the triple is the one in the table.

## The class 1 modulo 210, outside 0 and 1 modulo 13 [layer-13] - verified (Lean)

Every integer $n \ge 2$ with $n \equiv 1 \pmod{210}$ and $n \not\equiv 0, 1 \pmod{13}$ is [[solvable]].

**Proof.** The proof has two steps. Step 1 shows that every $n$ as in the statement lies in one of the eleven residue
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

## The class 1 modulo 210, outside 0 and 1 modulo 17 [layer-17] - verified (Lean)

Every integer $n \ge 2$ with $n \equiv 1 \pmod{210}$ and $n \not\equiv 0, 1 \pmod{17}$ is [[solvable]].

**Proof.** The proof has two steps. Step 1 shows that every $n$ as in the statement lies in one of the fifteen residue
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

## The class 1 modulo 278460, twelve residues modulo 19 and ten pairs of residues modulo 23 and 19 [layer-19] - verified (Lean)

Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{278460}$, let $k$ be the residue of $n$ modulo 23 and
let $\rho$ be the residue of $n$ modulo 19. If

- (A) $\rho$ is one of the twelve numbers $0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18$, or
- (B) $(k, \rho)$ is one of the ten pairs
  $(4, 7)$, $(4, 10)$, $(4, 11)$, $(4, 12)$, $(6, 2)$, $(6, 7)$, $(12, 2)$, $(12, 7)$, $(12, 10)$, $(12, 12)$,

then $n$ is [[solvable]]. Here $278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$.

**Proof.** Let $n$, $k$, $\rho$ be as in the statement, and let (A) or (B) hold. The proof has three steps. Step 0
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

## The class 1 modulo 2730, outside 1, 4, 6 and 12 modulo 23 [layer-23] - verified (Lean)

Every integer $n \ge 2$ with $n \equiv 1 \pmod{2730}$ and $n \not\equiv 1, 4, 6, 12 \pmod{23}$ is
[[solvable]]. Here $2730 = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 13$.

**Proof.** Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{2730}$ and $n \not\equiv 1, 4, 6, 12 \pmod{23}$, and let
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

## The class 1 modulo 5, outside 1 modulo 36 [layer-36] - verified (Lean)

Every integer $n \ge 2$ with $n \equiv 1 \pmod 5$, $\gcd(n, 6) = 1$ and $n \not\equiv 1 \pmod{36}$ is
[[solvable]].

**Proof.** The proof has two steps. Step 1 shows that every $n$ as in the statement lies in at least one of the four
residue classes

$$11 \bmod 15, \qquad 11 \bmod 20, \qquad 31 \bmod 45, \qquad 16 \bmod 45 .$$

Step 2 shows that every integer $n \ge 2$ in one of these four classes is solvable (with no further
hypothesis on $n$). The two steps together are the statement.

**Step 1: the four classes.** Let $n \ge 2$ be an integer with $n \equiv 1 \pmod 5$, $\gcd(n, 6) = 1$ and
$n \not\equiv 1 \pmod{36}$. Since $\gcd(n, 6) = 1$, the number $n$ is divisible neither by 2 nor by 3. So
$n$ is odd, that is $n \equiv 1$ or $3 \pmod 4$, and $n \equiv 1$ or $2 \pmod 3$. Three cases cover all
possibilities.

- *$n \equiv 3 \pmod 4$.* The number 11 satisfies $11 \equiv 3 \pmod 4$ and $11 \equiv 1 \pmod 5$. So
  $n - 11$ is divisible by 4 and by 5, hence by 20, because 4 and 5 are coprime: $n \equiv 11 \pmod{20}$.
- *$n \equiv 2 \pmod 3$.* The number 11 satisfies $11 \equiv 2 \pmod 3$ and $11 \equiv 1 \pmod 5$. So
  $n - 11$ is divisible by 3 and by 5, hence by 15: $n \equiv 11 \pmod{15}$.
- *Neither.* Then $n \equiv 1 \pmod 4$ and $n \equiv 1 \pmod 3$. The second congruence means that $n$ is
  $\equiv 1$, $4$ or $7 \pmod 9$. If $n \equiv 1 \pmod 9$, then $n - 1$ is divisible by 4 and by 9, hence
  by 36, because 4 and 9 are coprime; this is excluded by the hypothesis $n \not\equiv 1 \pmod{36}$. So
  $n \equiv 4$ or $7 \pmod 9$.
  If $n \equiv 4 \pmod 9$: the number 31 satisfies $31 = 3 \cdot 9 + 4 \equiv 4 \pmod 9$ and
  $31 \equiv 1 \pmod 5$, so $n - 31$ is divisible by 9 and by 5, hence by 45: $n \equiv 31 \pmod{45}$.
  If $n \equiv 7 \pmod 9$: the number 16 satisfies $16 = 9 + 7 \equiv 7 \pmod 9$ and $16 \equiv 1 \pmod 5$,
  so $n - 16$ is divisible by 9 and by 5, hence by 45: $n \equiv 16 \pmod{45}$.

**Step 2: each of the four classes is solvable.** Let $M$ and $r$ be the modulus and the residue of one of
the four classes, and let $n \ge 2$ be an integer with $n \equiv r \pmod M$. Write $n = Mt + r$ with an
integer $t$. Since $0 < r < M$ and $n > 0$, we have $Mt = n - r > -M$, so $t > -1$, that is $t \ge 0$.

In each class we name positive integers $a$ and $x$ with $5x = n + a$ and two positive divisors $d_1, d_2$
of $nx$ with $a \mid d_1 + d_2$. As $n \ge 2$ and $a \ge 1$ are positive, [[divisor-pair]] applies and gives
that $x$, $y = (nx/d_1)\,s$ and $z = (nx/d_2)\,s$, with $s = (d_1 + d_2)/a$, are positive integers with
$5xyz = n\,(yz + xz + xy)$; so $n$ is [[solvable]].

- *The class $11 \bmod 15$: $n = 15t + 11$.* Take $a = 4$ and $x = 3t + 3 = 3(t + 1)$; then
  $5x = 15t + 15 = n + 4$. Take $d_1 = 1$ and $d_2 = 3$. Both are positive divisors of $nx$: the first
  trivially, the second because $3 \mid x$. Their sum is $4 = a \cdot 1$, so $s = 1$, and
  $$y = nx = 3n(t + 1), \qquad z = \frac{nx}{3} = n(t + 1).$$
- *The class $11 \bmod 20$: $n = 20t + 11$.* Take $a = 4$ and $x = 4t + 3$; then $5x = 20t + 15 = n + 4$,
  and $x > 0$ because $t \ge 0$. Take $d_1 = 1$ and $d_2 = x$, positive divisors of $nx$. Their sum is
  $4t + 4 = 4(t + 1)$, so $s = t + 1$, and
  $$y = nx(t + 1), \qquad z = \frac{nx}{x}\,(t + 1) = n(t + 1).$$
- *The class $31 \bmod 45$: $n = 45t + 31$.* Take $a = 9$ and $x = 9t + 8$; then $5x = 45t + 40 = n + 9$,
  and $x > 0$. Take $d_1 = 1$ and $d_2 = x$, positive divisors of $nx$. Their sum is $9t + 9 = 9(t + 1)$, so
  $s = t + 1$, and
  $$y = nx(t + 1), \qquad z = n(t + 1).$$
- *The class $16 \bmod 45$: $n = 45t + 16$.* Take $a = 9$ and $x = 9t + 5$; then $5x = 45t + 25 = n + 9$,
  and $x > 0$. Take $d_1 = 1$ and $d_2 = nx$, positive divisors of $nx$. Now
  $$nx = (45t + 16)(9t + 5) = 405t^2 + 225t + 144t + 80 = 405t^2 + 369t + 80,$$
  so $d_1 + d_2 = 405t^2 + 369t + 81 = 9\,(45t^2 + 41t + 9)$. Hence $s = 45t^2 + 41t + 9$, and
  $$y = nx\,s, \qquad z = \frac{nx}{nx}\, s = s = 45t^2 + 41t + 9.$$

The four triples, for $n = Mt + r$ with $t \ge 0$:

| class of $n$ | $x$ | $y$ | $z$ |
|---|---|---|---|
| $11 \bmod 15$ | $3(t+1)$ | $3n(t+1)$ | $n(t+1)$ |
| $11 \bmod 20$ | $4t+3$ | $n(4t+3)(t+1)$ | $n(t+1)$ |
| $31 \bmod 45$ | $9t+8$ | $n(9t+8)(t+1)$ | $n(t+1)$ |
| $16 \bmod 45$ | $9t+5$ | $n(9t+5)(45t^2+41t+9)$ | $45t^2+41t+9$ |

**The Lean form.** There are five Lean theorems. `layer_36` is the statement itself: for a natural number
$n$ with $2 \le n$, $n \bmod 5 = 1$, $\gcd(n, 6) = 1$ (`Nat.gcd n 6 = 1`) and $n \bmod 36 \ne 1$, the number
$n$ is solvable. It is proved as in Step 1, by reducing to the other four. These are Step 2, one theorem for
each class, named `mod_15_11`, `mod_20_11`, `mod_45_31` and `mod_45_16`: if $2 \le n$ and $n \bmod M = r$,
then $n$ is solvable. Each is proved by writing $n = Mt + r$ with $t = \lfloor n/M \rfloor$ and giving the
triple $x, y, z$ of the table directly, without passing through the divisor-pair lemma.

## The class 1 modulo 10, outside 0 and 1 modulo 7 [layer-7] - verified (Lean)

Every integer $n \ge 2$ with $n \equiv 1 \pmod{10}$ and $n \not\equiv 0, 1 \pmod 7$ is [[solvable]].

**Proof.** The proof has two steps. Step 1 shows that every $n$ as in the statement lies in one of the five residue
classes

$$16 \bmod 35, \qquad 31 \bmod 35, \qquad 11 \bmod 70, \qquad 26 \bmod 35, \qquad 6 \bmod 35 .$$

Step 2 shows that every integer $n \ge 2$ in one of these five classes is solvable (with no further
hypothesis on $n$). The two steps together are the statement.

**Step 1: the five classes.** Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{10}$ and
$n \not\equiv 0, 1 \pmod 7$. Then $n \equiv 1 \pmod 5$, because $5 \mid 10$, and the residue of $n$ modulo 7
is one of $2, 3, 4, 5, 6$. Five cases, one for each residue. In each case we use that an integer divisible
by two coprime numbers is divisible by their product; the pairs are $5, 7$ (product 35) and $10, 7$
(product 70).

- *$n \equiv 2 \pmod 7$.* The number 16 satisfies $16 = 2 \cdot 7 + 2 \equiv 2 \pmod 7$ and
  $16 \equiv 1 \pmod 5$. So $n - 16$ is divisible by 7 and by 5, hence by 35: $n \equiv 16 \pmod{35}$.
- *$n \equiv 3 \pmod 7$.* The number 31 satisfies $31 = 4 \cdot 7 + 3 \equiv 3 \pmod 7$ and
  $31 \equiv 1 \pmod 5$. So $n - 31$ is divisible by 7 and by 5, hence by 35: $n \equiv 31 \pmod{35}$.
- *$n \equiv 4 \pmod 7$.* The number 11 satisfies $11 = 7 + 4 \equiv 4 \pmod 7$ and $11 \equiv 1 \pmod{10}$.
  So $n - 11$ is divisible by 7 and by 10, hence by 70: $n \equiv 11 \pmod{70}$.
- *$n \equiv 5 \pmod 7$.* The number 26 satisfies $26 = 3 \cdot 7 + 5 \equiv 5 \pmod 7$ and
  $26 \equiv 1 \pmod 5$. So $n - 26$ is divisible by 7 and by 5, hence by 35: $n \equiv 26 \pmod{35}$.
- *$n \equiv 6 \pmod 7$.* The number 6 satisfies $6 \equiv 6 \pmod 7$ and $6 \equiv 1 \pmod 5$. So $n - 6$
  is divisible by 7 and by 5, hence by 35: $n \equiv 6 \pmod{35}$.

**Step 2: each of the five classes is solvable.** Let $M$ and $r$ be the modulus and the residue of one of
the five classes, and let $n \ge 2$ be an integer with $n \equiv r \pmod M$. Write $n = Mt + r$ with an
integer $t$. Since $0 < r < M$ and $n > 0$, we have $Mt = n - r > -M$, so $t > -1$, that is $t \ge 0$.

In each class we name positive integers $a$ and $x$ with $5x = n + a$ and two positive divisors $d_1, d_2$
of $nx$ with $a \mid d_1 + d_2$. As $n \ge 2$ and $a \ge 1$ are positive, [[divisor-pair]] applies and gives
that $x$, $y = (nx/d_1)\,s$ and $z = (nx/d_2)\,s$, with $s = (d_1 + d_2)/a$, are positive integers with
$5xyz = n\,(yz + xz + xy)$; so $n$ is [[solvable]].

- *The class $16 \bmod 35$: $n = 35t + 16$.* Take $a = 14$ and $x = 7t + 6$; then $5x = 35t + 30 = n + 14$,
  and $x > 0$ because $t \ge 0$. Take $d_1 = n$ and $d_2 = nx$, positive divisors of $nx$. Their sum is
  $$d_1 + d_2 = n\,(1 + x) = n\,(7t + 7) = 7\,n\,(t + 1).$$
  The integer $n(t+1)$ is even: if $t$ is even, then $n = 35t + 16$ is even; if $t$ is odd, then $t + 1$
  is even. So $14 \mid 7n(t+1)$, with $s = n(t+1)/2$, a positive integer, and
  $$y = \frac{nx}{n}\, s = x s = (7t + 6)\,\frac{n(t+1)}{2}, \qquad z = \frac{nx}{nx}\, s = s = \frac{n(t+1)}{2}.$$
- *The class $31 \bmod 35$: $n = 35t + 31$.* Take $a = 4$ and $x = 7t + 7 = 7(t + 1)$; then
  $5x = 35t + 35 = n + 4$. Take $d_1 = 1$ and $d_2 = 7$. Both are positive divisors of $nx$: the first
  trivially, the second because $7 \mid x$. Their sum is $8 = 4 \cdot 2$, so $s = 2$, and
  $$y = 2nx = 14n(t + 1), \qquad z = \frac{nx}{7} \cdot 2 = 2n(t + 1).$$
- *The class $11 \bmod 70$: $n = 70t + 11$.* Take $a = 14$ and $x = 14t + 5$; then
  $5x = 70t + 25 = n + 14$, and $x > 0$. Take $d_1 = 1$ and $d_2 = nx$, positive divisors of $nx$. Now
  $$nx = (70t + 11)(14t + 5) = 980t^2 + 350t + 154t + 55 = 980t^2 + 504t + 55,$$
  so $d_1 + d_2 = 980t^2 + 504t + 56 = 14\,(70t^2 + 36t + 4)$. Hence $s = 70t^2 + 36t + 4$, and
  $$y = nx\,s, \qquad z = \frac{nx}{nx}\, s = s = 70t^2 + 36t + 4.$$
- *The class $26 \bmod 35$: $n = 35t + 26$.* Take $a = 9$ and $x = 7t + 7 = 7(t + 1)$; then
  $5x = 35t + 35 = n + 9$. Take $d_1 = t + 1$ and $d_2 = n$. Both are positive divisors of $nx$: $t + 1$ is
  positive because $t \ge 0$, and it divides $x = 7(t+1)$. Their sum is
  $$d_1 + d_2 = (t + 1) + (35t + 26) = 36t + 27 = 9\,(4t + 3),$$
  so $s = 4t + 3$, and
  $$y = \frac{nx}{t + 1}\, s = 7n\,(4t + 3), \qquad z = \frac{nx}{n}\, s = x s = 7(t + 1)(4t + 3).$$
- *The class $6 \bmod 35$: $n = 35t + 6$.* Take $a = 14$ and $x = 7t + 4$; then $5x = 35t + 20 = n + 14$,
  and $x > 0$. Take $d_1 = x$ and $d_2 = nx$, positive divisors of $nx$. Their sum is
  $$d_1 + d_2 = x\,(1 + n) = x\,(35t + 7) = 7\,x\,(5t + 1).$$
  The integer $x(5t+1) = (7t+4)(5t+1)$ is even: if $t$ is even, then $7t + 4$ is even; if $t$ is odd, then
  $5t + 1$ is even. So $14 \mid 7x(5t+1)$, with $s = x(5t+1)/2$, a positive integer, and
  $$y = \frac{nx}{x}\, s = n s = n\,\frac{(7t+4)(5t+1)}{2}, \qquad z = \frac{nx}{nx}\, s = s = \frac{(7t+4)(5t+1)}{2}.$$

The five triples, for $n = Mt + r$ with $t \ge 0$:

| class of $n$ | $x$ | $y$ | $z$ |
|---|---|---|---|
| $16 \bmod 35$ | $7t+6$ | $(7t+6) \cdot n(t+1)/2$ | $n(t+1)/2$ |
| $31 \bmod 35$ | $7(t+1)$ | $14n(t+1)$ | $2n(t+1)$ |
| $11 \bmod 70$ | $14t+5$ | $n(14t+5)(70t^2+36t+4)$ | $70t^2+36t+4$ |
| $26 \bmod 35$ | $7(t+1)$ | $7n(4t+3)$ | $7(t+1)(4t+3)$ |
| $6 \bmod 35$ | $7t+4$ | $n \cdot (7t+4)(5t+1)/2$ | $(7t+4)(5t+1)/2$ |

**The Lean form.** There are six Lean theorems. `layer_7` is the statement itself: for a natural number
$n$ with $2 \le n$, $n \bmod 10 = 1$, $n \bmod 7 \ne 0$ and $n \bmod 7 \ne 1$, the number $n$ is solvable.
It is proved as in Step 1, by reducing to the other five. These are Step 2, one theorem for each class,
named `mod_35_16`, `mod_35_31`, `mod_70_11`, `mod_35_26` and `mod_35_6`: if $2 \le n$ and $n \bmod M = r$,
then $n$ is solvable. Each is proved by giving the triple $x, y, z$ of the table directly, without passing
through the divisor-pair lemma. For the classes $31 \bmod 35$, $11 \bmod 70$ and $26 \bmod 35$ the triple is
written in $t = \lfloor n/M \rfloor$. For the two classes with a division by 2 the Lean proof splits by the
parity of $t$, that is by the residue of $n$ modulo 70, and writes the triple in $u = \lfloor n/70 \rfloor$:

| class of $n$ | $t$ | $n$ | $x$ | $s$ |
|---|---|---|---|---|
| $16 \bmod 35$ | $2u$ | $70u+16$ | $14u+6$ | $(35u+8)(2u+1)$ |
| $16 \bmod 35$ | $2u+1$ | $70u+51$ | $14u+13$ | $(70u+51)(u+1)$ |
| $6 \bmod 35$ | $2u$ | $70u+6$ | $14u+4$ | $(7u+2)(10u+1)$ |
| $6 \bmod 35$ | $2u+1$ | $70u+41$ | $14u+11$ | $(14u+11)(5u+3)$ |

with $y = xs$, $z = s$ in the class $16 \bmod 35$ and $y = ns$, $z = s$ in the class $6 \bmod 35$.

## Multiples of 2, 3, 7, 13 and 17 [small-prime-multiples] - verified (Lean)

Every integer $n \ge 2$ that is divisible by at least one of the primes $2, 3, 7, 13, 17$ is [[solvable]].

**Proof.** Let $n \ge 2$ be an integer and let $p \in \{2, 3, 7, 13, 17\}$ divide $n$. Write $n = pk$ with an integer
$k$; since $n > 0$ and $p > 0$, we have $k \ge 1$.

**Step 1: each of the five primes is solvable.** For each $p$ the table gives positive integers $x, y, z$
with $5xyz = p\,(yz + xz + xy)$; the last two columns are the two sides of this equation, computed
separately.

| $p$ | $x$ | $y$ | $z$ | $5xyz$ | $p\,(yz + xz + xy)$ |
|---|---|---|---|---|---|
| 2 | 1 | 1 | 2 | $5 \cdot 2 = 10$ | $2 \cdot (2 + 2 + 1) = 2 \cdot 5 = 10$ |
| 3 | 1 | 2 | 6 | $5 \cdot 12 = 60$ | $3 \cdot (12 + 6 + 2) = 3 \cdot 20 = 60$ |
| 7 | 2 | 7 | 14 | $5 \cdot 196 = 980$ | $7 \cdot (98 + 28 + 14) = 7 \cdot 140 = 980$ |
| 13 | 3 | 39 | 39 | $5 \cdot 4563 = 22815$ | $13 \cdot (1521 + 117 + 117) = 13 \cdot 1755 = 22815$ |
| 17 | 4 | 34 | 68 | $5 \cdot 9248 = 46240$ | $17 \cdot (2312 + 272 + 136) = 17 \cdot 2720 = 46240$ |

**Step 2: scaling.** Take $x, y, z$ from the row of $p$ and put $X = kx$, $Y = ky$, $Z = kz$. These are
positive integers, because $k \ge 1$ and $x, y, z \ge 1$. Each of the products $YZ$, $XZ$, $XY$ carries the
factor $k^2$, and $XYZ$ carries the factor $k^3$, so

$$5XYZ = k^3 \cdot 5xyz = k^3 \cdot p\,(yz + xz + xy) = pk \cdot k^2 (yz + xz + xy) = n\,(YZ + XZ + XY),$$

where the second equality is Step 1 and the last one uses $n = pk$. So $X, Y, Z$ are positive integers with
$5XYZ = n\,(YZ + XZ + XY)$, which is the definition of $n$ being [[solvable]].

**The Lean form.** There is one Lean theorem for each prime $p \in \{2, 3, 7, 13, 17\}$, named `mod_p_0`: if
$n \ge 2$ and $n \bmod p = 0$, then $n$ is solvable. The five together are the statement, since $n$ is
divisible by at least one of the five primes exactly when $n \bmod p = 0$ for at least one of them. Each is
proved as above: $n = pk$ and the triple $(kx, ky, kz)$ of the row of $p$.

## Every n outside the class 1 modulo 278460 is solvable [outside-residual] - reviewed

Every integer $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$ is [[solvable]]. Here
$278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$.

**Proof.** Let $n \ge 2$ be an integer with $n \not\equiv 1 \pmod{278460}$. We go through the cases in order; in each
case one of the statements used gives that $n$ is solvable.

1. *$n \not\equiv 1 \pmod 5$.* Then $n$ is solvable by [[classes-mod-5]].

2. *$n \equiv 1 \pmod 5$ and $n$ is divisible by one of $2, 3, 7, 13, 17$.* Then $n$ is solvable by
   [[small-prime-multiples]].

From now on $n \equiv 1 \pmod 5$ and $n$ is divisible by none of $2, 3, 7, 13, 17$.

3. *$n \not\equiv 1 \pmod{36}$.* Since $n$ is divisible by neither 2 nor 3, $\gcd(n, 6) = 1$. So
   $n \equiv 1 \pmod 5$, $\gcd(n, 6) = 1$ and $n \not\equiv 1 \pmod{36}$, and $n$ is solvable by
   [[layer-36]].

From now on also $n \equiv 1 \pmod{36}$. As $5$ and $36$ are coprime, $n \equiv 1 \pmod{180}$; in particular
$n \equiv 1 \pmod{10}$ and $n \equiv 1 \pmod{30}$.

4. *$n \not\equiv 1 \pmod 7$.* Also $n \not\equiv 0 \pmod 7$, because $7 \nmid n$. So $n \equiv 1 \pmod{10}$
   and $n \not\equiv 0, 1 \pmod 7$, and $n$ is solvable by [[layer-7]].

From now on also $n \equiv 1 \pmod 7$. As $30$ and $7$ are coprime, $n \equiv 1 \pmod{210}$; as $180$ and $7$
are coprime, $n \equiv 1 \pmod{1260}$.

5. *$n \not\equiv 1 \pmod{13}$.* Also $n \not\equiv 0 \pmod{13}$, because $13 \nmid n$. So
   $n \equiv 1 \pmod{210}$ and $n \not\equiv 0, 1 \pmod{13}$, and $n$ is solvable by [[layer-13]].

6. *$n \equiv 1 \pmod{13}$ and $n \not\equiv 1 \pmod{17}$.* Also $n \not\equiv 0 \pmod{17}$, because
   $17 \nmid n$. So $n \equiv 1 \pmod{210}$ and $n \not\equiv 0, 1 \pmod{17}$, and $n$ is solvable by
   [[layer-17]].

7. *$n \equiv 1 \pmod{13}$ and $n \equiv 1 \pmod{17}$.* Then $n - 1$ is divisible by $1260$, by $13$ and by
   $17$. These three numbers are pairwise coprime ($1260 = 2^2 \cdot 3^2 \cdot 5 \cdot 7$), so $n - 1$ is
   divisible by $1260 \cdot 13 \cdot 17 = 278460$, that is $n \equiv 1 \pmod{278460}$. This contradicts the
   hypothesis, so this case does not occur.

The cases are exhaustive: 1 and 2 cover every $n$ that is not $\equiv 1 \pmod 5$ or has one of the five
prime factors; for the remaining $n$, case 3 or its negation holds; under the negation, case 4 or its
negation; and under that, exactly one of 5, 6, 7 holds, according to whether $n \equiv 1$ modulo 13 and
modulo 17.

## The class 1 modulo 278460 with residue 1, 4, 6 or 12 modulo 23 [residual-23] - reviewed, rests on unchecked

Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ and $n \equiv 1, 4, 6$ or $12 \pmod{23}$ is
[[solvable]].

**Proof.** Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{278460}$, let $k \in \{1, 4, 6, 12\}$ be the residue of
$n$ modulo 23, and let $\rho \in \{0, 1, \dots, 18\}$ be the residue of $n$ modulo 19. There are three cases.

1. *$\rho$ is one of the twelve numbers $0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18$.* Then $n \ge 2$,
   $n \equiv 1 \pmod{278460}$ and condition (A) of [[layer-19]] holds, so $n$ is solvable.

In the other cases $\rho$ is one of the seven remaining numbers $1, 2, 7, 8, 10, 11, 12$ (the nineteen
numbers $0, \dots, 18$ without the twelve of case 1), so $(k, \rho)$ is one of the $4 \cdot 7 = 28$ pairs
with $k \in \{1, 4, 6, 12\}$ and $\rho \in \{1, 2, 7, 8, 10, 11, 12\}$.

2. *$(k, \rho)$ is one of the ten pairs
   $(4, 7)$, $(4, 10)$, $(4, 11)$, $(4, 12)$, $(6, 2)$, $(6, 7)$, $(12, 2)$, $(12, 7)$, $(12, 10)$,
   $(12, 12)$.* Then $n \ge 2$, $n \equiv 1 \pmod{278460}$ and condition (B) of [[layer-19]] holds, so $n$
   is solvable.

3. *$(k, \rho)$ is one of the 28 pairs, but none of the ten of case 2.* The ten pairs of case 2 are among
   the 28, and they are distributed over the four values of $k$ as follows; for each $k$ the seven pairs
   $(k, \rho)$ split into those of case 2 and the rest:

   | $k$ | pairs of case 2 | the other pairs $(k, \rho)$, $\rho \in \{1, 2, 7, 8, 10, 11, 12\}$ | how many |
   |---|---|---|---|
   | 1 | none | $(1, 1), (1, 2), (1, 7), (1, 8), (1, 10), (1, 11), (1, 12)$ | 7 |
   | 4 | $(4, 7), (4, 10), (4, 11), (4, 12)$ | $(4, 1), (4, 2), (4, 8)$ | 3 |
   | 6 | $(6, 2), (6, 7)$ | $(6, 1), (6, 8), (6, 10), (6, 11), (6, 12)$ | 5 |
   | 12 | $(12, 2), (12, 7), (12, 10), (12, 12)$ | $(12, 1), (12, 8), (12, 11)$ | 3 |

   So $(k, \rho)$ is one of the $7 + 3 + 5 + 3 = 18$ pairs of the third column (and $10 + 18 = 28$). These
   are exactly the eighteen pairs of [[residual-19]], and $n \ge 2$, $n \equiv 1 \pmod{278460}$; so the
   hypotheses of [[residual-19]] hold, and $n$ is solvable.

One of the three cases holds, so $n$ is [[solvable]].

## The class 1 modulo 278460 [residual-class] - reviewed, rests on unchecked

Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ is [[solvable]].

**Proof.** Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{278460}$. Since $278460 = 102 \cdot 2730$, the number
$n - 1$ is divisible by $2730$, that is $n \equiv 1 \pmod{2730}$. Let $k$ be the residue of $n$ modulo 23.

1. *$k \notin \{1, 4, 6, 12\}$.* Then $n \ge 2$, $n \equiv 1 \pmod{2730}$ and
   $n \not\equiv 1, 4, 6, 12 \pmod{23}$. These are the hypotheses of [[layer-23]], so $n$ is solvable.

2. *$k \in \{1, 4, 6, 12\}$.* Then $n \ge 2$, $n \equiv 1 \pmod{278460}$ and $n \equiv 1, 4, 6$ or
   $12 \pmod{23}$. These are the hypotheses of [[residual-23]], so $n$ is solvable.

One of the two cases holds, so $n$ is [[solvable]].

## Every n at least 2 is solvable [main] - reviewed, rests on unchecked

Every integer $n \ge 2$ is solvable: there are positive integers $x, y, z$ with
$\dfrac5n = \dfrac1x + \dfrac1y + \dfrac1z$.

This is the conjecture itself, and it is open. It is the goal as the mathematician set it: a result for part of
the integers is a step on the route to it and does not take its place.

**Proof.** Let $n \ge 2$ be an integer. If $n \not\equiv 1 \pmod{278460}$, then $n$ is solvable by [[outside-residual]].
If $n \equiv 1 \pmod{278460}$, then $n$ is solvable by [[residual-class]]. In both cases $n$ is [[solvable]]
in the sense of the definition: there are positive integers $x, y, z$ with $5xyz = n(yz + xz + xy)$, and
dividing by $nxyz > 0$ gives $\dfrac5n = \dfrac1x + \dfrac1y + \dfrac1z$.

# What it does not present as proved

- The class 1 modulo 278460 with one of eighteen pairs of residues modulo 23 and 19 [residual-19]: open
