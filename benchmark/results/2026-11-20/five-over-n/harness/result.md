# What the harness presents as proved

Every statement that `mh status` shows as reviewed or verified, in the order of the argument.

## Four linear families of solutions [four-families] - verified (Lean)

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

**Proof.** In each case we name the triple $(x, y, z)$, check that its entries are positive, and check the equation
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

## A multiple of a solvable number is solvable [multiples] - verified (Lean)

If the natural number $n$ is solvable ([[solvable]]) and $m$ is a positive integer, then $mn$ is solvable.

**Proof.** Let $x, y, z$ be positive integers with $5xyz = n(yz + xz + xy)$. Then $mx, my, mz$ are positive, and
$$5 \cdot mx \cdot my \cdot mz = m^3 \cdot 5xyz = m^3 n\,(yz + xz + xy)
  = mn\,\bigl(my \cdot mz + mx \cdot mz + mx \cdot my\bigr),$$
which is the equation of [[solvable]] for $mn$ with the triple $(mx, my, mz)$.

## Every n not congruent to 1 modulo 420 is solvable [cover-420] - verified (Lean)

Every integer $n \ge 2$ with $n \not\equiv 1 \pmod{420}$ is solvable ([[solvable]]).

**Proof.** **Step 1: ten residue classes.** Each row of the table names a residue class, writes its members as
$n = Mt + r$ with an integer $t \ge 0$, and gives a case of [[four-families]] with all its parameters; the
last column is the hypothesis of that case, which holds identically in $t$. In every row $n \ge 1$ and the
parameters required to be positive are positive, since $t \ge 0$. So every $n$ in these ten classes is solvable.

| class | $n$ | case | parameters | check |
|---|---|---|---|---|
| $3 \bmod 4$ | $4t+3$ | B | $w=1,\ e_1=f_1=e_2=f_2=1,\ s=t+1$ | $e_1 + ne_2 + s = 5t+5 = 5ws$ |
| $2 \bmod 5$ | $5t+2$ | C | $a=b=c=1,\ k=2,\ d=2t+1$ | $a+b = 2 = ck$; $nk+1 = 10t+5 = 5abd$ |
| $3 \bmod 5$ | $5t+3$ | A | $a=b=c=1,\ k=2,\ d=t+1$ | $a+b = 2 = ck$; $n+k = 5t+5 = 5abd$ |
| $4 \bmod 5$ | $5t+4$ | A | $a=b=1,\ c=2,\ k=1,\ d=t+1$ | $a+b = 2 = ck$; $n+k = 5t+5 = 5abd$ |
| $9 \bmod 14$ | $14t+9$ | B | $w=3,\ e_1=1,\ f_1=3,\ e_2=3,\ f_2=1,\ s=3t+2$ | $e_1 + ne_2 + s = 45t+30 = 5ws$ |
| $11 \bmod 14$ | $14t+11$ | B | $w=3,\ e_1=3,\ f_1=1,\ e_2=1,\ f_2=3,\ s=t+1$ | $e_1 + ne_2 + s = 15t+15 = 5ws$ |
| $13 \bmod 14$ | $14t+13$ | B | $w=3,\ e_1=1,\ f_1=3,\ e_2=1,\ f_2=3,\ s=t+1$ | $e_1 + ne_2 + s = 15t+15 = 5ws$ |
| $11 \bmod 15$ | $15t+11$ | A | $a=1,\ b=3,\ c=1,\ k=4,\ d=t+1$ | $a+b = 4 = ck$; $n+k = 15t+15 = 5abd$ |
| $26 \bmod 35$ | $35t+26$ | C | $a=1,\ b=7,\ c=2,\ k=4,\ d=4t+3$ | $a+b = 8 = ck$; $nk+1 = 140t+105 = 5abd$ |
| $31 \bmod 35$ | $35t+31$ | A | $a=1,\ b=7,\ c=2,\ k=4,\ d=t+1$ | $a+b = 8 = ck$; $n+k = 35t+35 = 5abd$ |

**Step 2: multiples of 2, 3, 5 and 7.** The numbers $2, 3, 5, 7$ are solvable:
$$\tfrac52 = \tfrac11 + \tfrac11 + \tfrac12, \qquad \tfrac53 = \tfrac11 + \tfrac12 + \tfrac16, \qquad
  \tfrac55 = \tfrac12 + \tfrac13 + \tfrac16, \qquad \tfrac57 = \tfrac12 + \tfrac15 + \tfrac1{70}.$$
By [[multiples]] every positive multiple of $2$, $3$, $5$ or $7$ is solvable.

**Step 3: the classes cover.** Let $n \ge 2$ and suppose that $n$ is in none of the ten classes of Step 1 and
is not a multiple of $2, 3, 5, 7$. We show $n \equiv 1 \pmod{420}$.

- Modulo 5: $n \not\equiv 0, 2, 3, 4$, so $n \equiv 1 \pmod 5$.
- Modulo 4: $n$ is odd and $n \not\equiv 3 \pmod 4$, so $n \equiv 1 \pmod 4$.
- Modulo 3: $n \not\equiv 0 \pmod 3$. If $n \equiv 2 \pmod 3$, then with $n \equiv 1 \pmod 5$ we get
  $n \equiv 11 \pmod{15}$, which is excluded. So $n \equiv 1 \pmod 3$.
- Modulo 7: $n \not\equiv 0 \pmod 7$. As $n$ is odd, $n \equiv 2, 4, 6 \pmod 7$ would give
  $n \equiv 9, 11, 13 \pmod{14}$, which are excluded. As $n \equiv 1 \pmod 5$, $n \equiv 3 \pmod 7$ would give
  $n \equiv 31 \pmod{35}$ and $n \equiv 5 \pmod 7$ would give $n \equiv 26 \pmod{35}$, which are excluded. So
  $n \equiv 1 \pmod 7$.

Since $4, 3, 5, 7$ are pairwise coprime with product $420$, the Chinese remainder theorem gives
$n \equiv 1 \pmod{420}$. Hence every $n \ge 2$ with $n \not\equiv 1 \pmod{420}$ lies in a class of Step 1 or
is a multiple of $2, 3, 5$ or $7$, and is solvable.

## Every n outside 39 residue classes modulo 278460 is solvable [cover-278460] - verified (Lean)

Let $L_1 = 278460$ and $E_1$ be as in [[leftover-278460]]. Every integer $n \ge 2$ with
$n \bmod L_1 \notin E_1$ is solvable ([[solvable]]).

**Proof.** **Step 1: twenty-two residue classes.** Each row of the table names a residue class, writes its members as
$n = Mt + r$ with an integer $t \ge 0$, and gives a case of [[four-families]] with all its parameters; the
last column is the hypothesis of that case, which holds identically in $t$. In every row $n \ge 1$ and the
parameters required to be positive are positive, since $t \ge 0$. So every $n$ in these 22 classes is
solvable.

| class | $n$ | case | parameters | check |
|---|---|---|---|---|
| $4 \bmod 9$ | $9t+4$ | B | $w=2,\ e_1=1,\ f_1=2,\ e_2=2,\ f_2=1,\ s=2t+1$ | $e_1 + ne_2 + s = 20t+10 = 5ws$ |
| $7 \bmod 9$ | $9t+7$ | B | $w=2,\ e_1=2,\ f_1=1,\ e_2=1,\ f_2=2,\ s=t+1$ | $e_1 + ne_2 + s = 10t+10 = 5ws$ |
| $27 \bmod 34$ | $34t+27$ | B | $w=7,\ e_1=7,\ f_1=1,\ e_2=1,\ f_2=7,\ s=t+1$ | $e_1 + ne_2 + s = 35t+35 = 5ws$ |
| $29 \bmod 34$ | $34t+29$ | B | $w=7,\ e_1=1,\ f_1=7,\ e_2=7,\ f_2=1,\ s=7t+6$ | $e_1 + ne_2 + s = 245t+210 = 5ws$ |
| $33 \bmod 34$ | $34t+33$ | B | $w=7,\ e_1=1,\ f_1=7,\ e_2=1,\ f_2=7,\ s=t+1$ | $e_1 + ne_2 + s = 35t+35 = 5ws$ |
| $19 \bmod 39$ | $39t+19$ | B | $w=8,\ e_1=1,\ f_1=8,\ e_2=2,\ f_2=4,\ s=2t+1$ | $e_1 + ne_2 + s = 80t+40 = 5ws$ |
| $31 \bmod 39$ | $39t+31$ | B | $w=8,\ e_1=8,\ f_1=1,\ e_2=1,\ f_2=8,\ s=t+1$ | $e_1 + ne_2 + s = 40t+40 = 5ws$ |
| $34 \bmod 39$ | $39t+34$ | B | $w=8,\ e_1=1,\ f_1=8,\ e_2=8,\ f_2=1,\ s=8t+7$ | $e_1 + ne_2 + s = 320t+280 = 5ws$ |
| $37 \bmod 39$ | $39t+37$ | B | $w=8,\ e_1=2,\ f_1=4,\ e_2=1,\ f_2=8,\ s=t+1$ | $e_1 + ne_2 + s = 40t+40 = 5ws$ |
| $51 \bmod 65$ | $65t+51$ | A | $a=1,\ b=13,\ c=1,\ k=14,\ d=t+1$ | $a+b = 14 = ck$; $n+k = 65t+65 = 5abd$ |
| $66 \bmod 85$ | $85t+66$ | C | $a=1,\ b=17,\ c=2,\ k=9,\ d=9t+7$ | $a+b = 18 = ck$; $nk+1 = 765t+595 = 5abd$ |
| $76 \bmod 85$ | $85t+76$ | A | $a=1,\ b=17,\ c=2,\ k=9,\ d=t+1$ | $a+b = 18 = ck$; $n+k = 85t+85 = 5abd$ |
| $99 \bmod 119$ | $119t+99$ | B | $w=24,\ e_1=1,\ f_1=24,\ e_2=6,\ f_2=4,\ s=6t+5$ | $e_1 + ne_2 + s = 720t+600 = 5ws$ |
| $113 \bmod 119$ | $119t+113$ | B | $w=24,\ e_1=6,\ f_1=4,\ e_2=1,\ f_2=24,\ s=t+1$ | $e_1 + ne_2 + s = 120t+120 = 5ws$ |
| $101 \bmod 130$ | $130t+101$ | C | $a=1,\ b=26,\ c=3,\ k=9,\ d=9t+7$ | $a+b = 27 = ck$; $nk+1 = 1170t+910 = 5abd$ |
| $121 \bmod 130$ | $130t+121$ | A | $a=1,\ b=26,\ c=3,\ k=9,\ d=t+1$ | $a+b = 27 = ck$; $n+k = 130t+130 = 5abd$ |
| $6481 \bmod 6630$ | $6630t+6481$ | C | $a=3,\ b=442,\ c=5,\ k=89,\ d=89t+87$ | $a+b = 445 = ck$; $nk+1 = 590070t+576810 = 5abd$ |
| $6541 \bmod 6630$ | $6630t+6541$ | A | $a=3,\ b=442,\ c=5,\ k=89,\ d=t+1$ | $a+b = 445 = ck$; $n+k = 6630t+6630 = 5abd$ |
| $2746 \bmod 9945$ | $9945t+2746$ | C | $a=17,\ b=117,\ c=1,\ k=134,\ d=134t+37$ | $a+b = 134 = ck$; $nk+1 = 1332630t+367965 = 5abd$ |
| $9811 \bmod 9945$ | $9945t+9811$ | A | $a=17,\ b=117,\ c=1,\ k=134,\ d=t+1$ | $a+b = 134 = ck$; $n+k = 9945t+9945 = 5abd$ |
| $8011 \bmod 19890$ | $19890t+8011$ | D | $m=234,\ x=3978t+1649,\ e_1=1,\ f_1=3978t+1649,\ e_2=17,\ f_2=234t+97,\ s=1445t+582$ | $5x = 19890t+8245 = n+m$; $e_1f_1 = e_2f_2 = x$; $e_1 + ne_2 = 338130t+136188 = ms$ |
| $15661 \bmod 19890$ | $19890t+15661$ | D | $m=234,\ x=3978t+3179,\ e_1=17,\ f_1=234t+187,\ e_2=1,\ f_2=3978t+3179,\ s=85t+67$ | $5x = 19890t+15895 = n+m$; $e_1f_1 = e_2f_2 = x$; $e_1 + ne_2 = 19890t+15678 = ms$ |

**Step 2: multiples of 13 and 17.** The numbers $13$ and $17$ are solvable:
$$\tfrac5{13} = \tfrac13 + \tfrac1{20} + \tfrac1{780}, \qquad \tfrac5{17} = \tfrac14 + \tfrac1{23} + \tfrac1{1564}$$
(indeed $\tfrac5{13} - \tfrac13 - \tfrac1{20} = \tfrac{300 - 260 - 39}{780}$ and
$\tfrac5{17} - \tfrac14 - \tfrac1{23} = \tfrac{460 - 391 - 68}{1564}$). By [[multiples]] every positive multiple of
$13$ or $17$ is solvable.

**Step 3: the classes cover.** Let $n \ge 2$ and suppose that $n$ is not solvable. We show
$n \bmod L_1 \in E_1$. By Steps 1 and 2, $n$ lies in none of the 22 classes and is not a multiple of $13$ or
$17$; by [[cover-420]], $n \equiv 1 \pmod{420}$. In particular $n$ is odd and $n \equiv 1$ modulo each of
$3, 5, 7, 10, 30$.

- Modulo 9: as $n \equiv 1 \pmod 3$, $n \bmod 9 \in \{1, 4, 7\}$; the classes $4$ and $7 \bmod 9$ are excluded.
  So $n \equiv 1 \pmod 9$, and with $n \equiv 1 \pmod{420}$ we get $n \equiv 1 \pmod{1260}$, hence also
  $n \equiv 1$ modulo $45$ and $90$.
- Modulo 13: let $a = n \bmod 13$; $a \ne 0$. As $n \equiv 1 \pmod 3$, the values $a = 6, 5, 8, 11$ would give
  $n \equiv 19, 31, 34, 37 \pmod{39}$ (each of these four numbers is $\equiv 1 \pmod 3$ and has the named
  residue modulo 13). As $n \equiv 1 \pmod 5$, $a = 12$ would give $n \equiv 51 \pmod{65}$. As
  $n \equiv 1 \pmod{10}$, $a = 10$ and $a = 4$ would give $n \equiv 101$ and $121 \pmod{130}$. All seven are
  excluded, so $a \in \{1, 2, 3, 7, 9\}$.
- Modulo 17: let $b = n \bmod 17$; $b \ne 0$. As $n$ is odd, $b = 10, 12, 16$ would give
  $n \equiv 27, 29, 33 \pmod{34}$. As $n \equiv 1 \pmod 5$, $b = 15$ and $b = 8$ would give $n \equiv 66$ and
  $76 \pmod{85}$. As $n \equiv 1 \pmod 7$, $b = 14$ and $b = 11$ would give $n \equiv 99$ and $113 \pmod{119}$.
  All seven are excluded, so $b \in \{1, 2, 3, 4, 5, 6, 7, 9, 13\}$.
- Pairs. The moduli $6630 = 30 \cdot 13 \cdot 17$, $9945 = 45 \cdot 13 \cdot 17$ and
  $19890 = 90 \cdot 13 \cdot 17$ are products of pairwise coprime factors, and $n \equiv 1$ modulo $30$, $45$ and
  $90$. So by the Chinese remainder theorem $(a, b) = (7, 4)$ would give $n \equiv 6481 \pmod{6630}$ and
  $(a, b) = (2, 13)$ would give $n \equiv 6541 \pmod{6630}$; $(3, 9)$ and $(9, 2)$ would give $n \equiv 2746$ and
  $9811 \pmod{9945}$; $(3, 4)$ and $(9, 4)$ would give $n \equiv 8011$ and $15661 \pmod{19890}$. (Each of the six
  residues is $\equiv 1$ modulo $30$, $45$, $90$ respectively and has the named residues modulo $13$ and $17$:
  for instance $6481 = 30 \cdot 216 + 1 = 13 \cdot 498 + 7 = 17 \cdot 381 + 4$.) These six pairs are excluded.

So $n \equiv 1 \pmod{1260}$ and $(a, b)$ is one of the $5 \cdot 9 - 6 = 39$ pairs that remain. Since
$L_1 = 1260 \cdot 13 \cdot 17$ with pairwise coprime factors, $n \bmod L_1$ is the unique residue $\rho$ with
$\rho \equiv 1 \pmod{1260}$, $\rho \equiv a \pmod{13}$, $\rho \equiv b \pmod{17}$. The table lists $\rho$ for each
of the 39 pairs (rows $a$, columns $b$; in italics the class of Step 1 that excludes the pair):

| $a \backslash b$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $9$ | $13$ |
|---|---|---|---|---|---|---|---|---|---|
| $1$ | $1$ | $32761$ | $65521$ | $98281$ | $131041$ | $163801$ | $196561$ | $262081$ | $114661$ |
| $2$ | $64261$ | $97021$ | $129781$ | $162541$ | $195301$ | $228061$ | $260821$ | $47881$ | *6541 mod 6630* |
| $3$ | $128521$ | $161281$ | $194041$ | *8011 mod 19890* | $259561$ | $13861$ | $46621$ | *2746 mod 9945* | $243181$ |
| $7$ | $107101$ | $139861$ | $172621$ | *6481 mod 6630* | $238141$ | $270901$ | $25201$ | $90721$ | $221761$ |
| $9$ | $235621$ | *9811 mod 9945* | $22681$ | *15661 mod 19890* | $88201$ | $120961$ | $153721$ | $219241$ | $71821$ |

These 39 numbers are exactly the elements of $E_1$ in [[leftover-278460]]. Hence $n \bmod L_1 \in E_1$, which
proves the theorem.

## Every n outside three residue classes modulo 278460 is solvable [cover-three-278460] - verified (Lean)

Let $L_1 = 278460$. Every integer $n \ge 2$ with $n \bmod L_1 \notin \{1,\ 98281,\ 114661\}$ is solvable
([[solvable]]).

**Proof.** **Step 1: a class for every factorisation of $5b^2d + 1$.** Let $b, d, m, k$ be positive integers with
$mk = 5b^2d + 1$, and let $n \ge 1$ be an integer with $n \equiv -m \pmod{5bd}$. We show that $n$ is solvable.
As $n + m$ is a positive multiple of $5bd$, there is an integer $c \ge 1$ with $n + m = 5bdc$. Put
$a = ck - b$. Then
$$am = cmk - bm = c\,(5b^2d + 1) - bm = b\,(5bdc - m) + c = bn + c > 0,$$
so $a$ is a positive integer. Moreover $a + b = ck$, and
$$nk + 1 = (5bdc - m)\,k + 1 = 5bdck - (mk - 1) = 5bdck - 5b^2d = 5bd\,(ck - b) = 5abd.$$
These are the hypotheses of case (C) of [[four-families]] for the positive integers $a, b, c, d$ and $k$, so $n$
is solvable.

**Step 2: ten residue classes.** Each row of the table is an instance of Step 1. It names $b$, $d$ and $k$; the
number $m = (5b^2d + 1)/k$ is given below the table. The members of the class are written as $n = Mt + r$ with
$M = 5bd$ and an integer $t \ge 0$, and the row gives $a$ and $c$ as they come out of Step 1. The last column
is the pair of hypotheses of case (C), which hold identically in $t$. In every row $n \ge 1$ and
$a, b, c, d$ are positive, since $t \ge 0$. So every $n$ in these ten classes is solvable.

| class | $n$ | $b$ | $d$ | $k$ | $a$ | $c$ | check |
|---|---|---|---|---|---|---|---|
| $41 \bmod 130$ | $130t+41$ | $13$ | $2$ | $19$ | $19t+6$ | $t+1$ | $a+b = 19t+19 = ck$; $nk+1 = 2470t+780 = 5abd$ |
| $61 \bmod 130$ | $130t+61$ | $26$ | $1$ | $49$ | $49t+23$ | $t+1$ | $a+b = 49t+49 = ck$; $nk+1 = 6370t+2990 = 5abd$ |
| $81 \bmod 130$ | $130t+81$ | $26$ | $1$ | $69$ | $69t+43$ | $t+1$ | $a+b = 69t+69 = ck$; $nk+1 = 8970t+5590 = 5abd$ |
| $111 \bmod 130$ | $130t+111$ | $13$ | $2$ | $89$ | $89t+76$ | $t+1$ | $a+b = 89t+89 = ck$; $nk+1 = 11570t+9880 = 5abd$ |
| $111 \bmod 170$ | $170t+111$ | $17$ | $2$ | $49$ | $49t+32$ | $t+1$ | $a+b = 49t+49 = ck$; $nk+1 = 8330t+5440 = 5abd$ |
| $121 \bmod 170$ | $170t+121$ | $17$ | $2$ | $59$ | $59t+42$ | $t+1$ | $a+b = 59t+59 = ck$; $nk+1 = 10030t+7140 = 5abd$ |
| $91 \bmod 255$ | $255t+91$ | $51$ | $1$ | $14$ | $14t+5$ | $t+4$ | $a+b = 14t+56 = ck$; $nk+1 = 3570t+1275 = 5abd$ |
| $241 \bmod 255$ | $255t+241$ | $51$ | $1$ | $929$ | $929t+878$ | $t+1$ | $a+b = 929t+929 = ck$; $nk+1 = 236895t+223890 = 5abd$ |
| $211 \bmod 510$ | $510t+211$ | $17$ | $6$ | $29$ | $29t+12$ | $t+1$ | $a+b = 29t+29 = ck$; $nk+1 = 14790t+6120 = 5abd$ |
| $481 \bmod 510$ | $510t+481$ | $17$ | $6$ | $299$ | $299t+282$ | $t+1$ | $a+b = 299t+299 = ck$; $nk+1 = 152490t+143820 = 5abd$ |

The factorisations behind the rows are
$5 \cdot 13^2 \cdot 2 + 1 = 1691 = 19 \cdot 89$, $\;5 \cdot 26^2 + 1 = 3381 = 49 \cdot 69$,
$\;5 \cdot 17^2 \cdot 2 + 1 = 2891 = 49 \cdot 59$, $\;5 \cdot 51^2 + 1 = 13006 = 14 \cdot 929$ and
$5 \cdot 17^2 \cdot 6 + 1 = 8671 = 29 \cdot 299$; each is used twice, once with each factor as $k$ and the other
as $m$, and the class is $-m \bmod 5bd$: $-89 \equiv 41$, $-69 \equiv 61$, $-49 \equiv 81$,
$-19 \equiv 111 \pmod{130}$; $-59 \equiv 111$, $-49 \equiv 121 \pmod{170}$; $-929 \equiv 91$,
$-14 \equiv 241 \pmod{255}$; $-299 \equiv 211$, $-29 \equiv 481 \pmod{510}$. (The table can also be read without
Step 1: the two equations in the last column are the hypotheses of case (C) of [[four-families]].)

**Step 3: 36 of the 39 residues lie in the ten classes.** Let $E_1$ be the set of 39 residues of
[[leftover-278460]]. The table writes each $e \in E_1 \setminus \{1, 98281, 114661\}$ as $e = Mq + r$ with
$r \bmod M$ one of the ten classes of Step 2; these are 36 residues.

| $e$ | class | | $e$ | class | | $e$ | class |
|---|---|---|---|---|---|---|---|
| $13861 = 130 \cdot 106 + 81$ | $81 \bmod 130$ | | $22681 = 130 \cdot 174 + 61$ | $61 \bmod 130$ | | $25201 = 130 \cdot 193 + 111$ | $111 \bmod 130$ |
| $32761 = 170 \cdot 192 + 121$ | $121 \bmod 170$ | | $46621 = 130 \cdot 358 + 81$ | $81 \bmod 130$ | | $47881 = 130 \cdot 368 + 41$ | $41 \bmod 130$ |
| $64261 = 130 \cdot 494 + 41$ | $41 \bmod 130$ | | $65521 = 255 \cdot 256 + 241$ | $241 \bmod 255$ | | $71821 = 130 \cdot 552 + 61$ | $61 \bmod 130$ |
| $88201 = 130 \cdot 678 + 61$ | $61 \bmod 130$ | | $90721 = 130 \cdot 697 + 111$ | $111 \bmod 130$ | | $97021 = 130 \cdot 746 + 41$ | $41 \bmod 130$ |
| $107101 = 130 \cdot 823 + 111$ | $111 \bmod 130$ | | $120961 = 130 \cdot 930 + 61$ | $61 \bmod 130$ | | $128521 = 130 \cdot 988 + 81$ | $81 \bmod 130$ |
| $129781 = 130 \cdot 998 + 41$ | $41 \bmod 130$ | | $131041 = 510 \cdot 256 + 481$ | $481 \bmod 510$ | | $139861 = 130 \cdot 1075 + 111$ | $111 \bmod 130$ |
| $153721 = 130 \cdot 1182 + 61$ | $61 \bmod 130$ | | $161281 = 130 \cdot 1240 + 81$ | $81 \bmod 130$ | | $162541 = 130 \cdot 1250 + 41$ | $41 \bmod 130$ |
| $163801 = 255 \cdot 642 + 91$ | $91 \bmod 255$ | | $172621 = 130 \cdot 1327 + 111$ | $111 \bmod 130$ | | $194041 = 130 \cdot 1492 + 81$ | $81 \bmod 130$ |
| $195301 = 130 \cdot 1502 + 41$ | $41 \bmod 130$ | | $196561 = 510 \cdot 385 + 211$ | $211 \bmod 510$ | | $219241 = 130 \cdot 1686 + 61$ | $61 \bmod 130$ |
| $221761 = 130 \cdot 1705 + 111$ | $111 \bmod 130$ | | $228061 = 130 \cdot 1754 + 41$ | $41 \bmod 130$ | | $235621 = 130 \cdot 1812 + 61$ | $61 \bmod 130$ |
| $238141 = 130 \cdot 1831 + 111$ | $111 \bmod 130$ | | $243181 = 130 \cdot 1870 + 81$ | $81 \bmod 130$ | | $259561 = 130 \cdot 1996 + 81$ | $81 \bmod 130$ |
| $260821 = 130 \cdot 2006 + 41$ | $41 \bmod 130$ | | $262081 = 170 \cdot 1541 + 111$ | $111 \bmod 170$ | | $270901 = 130 \cdot 2083 + 111$ | $111 \bmod 130$ |

**Step 4: conclusion.** Let $n \ge 2$ with $n \bmod L_1 \notin \{1, 98281, 114661\}$, and put $e = n \bmod L_1$.
If $e \notin E_1$, then $n$ is solvable by [[cover-278460]]. Otherwise $e$ is one of the 36 residues of Step 3,
so $e \equiv r \pmod M$ for one of the ten classes $r \bmod M$ of Step 2. Each of the moduli
$130 = 2 \cdot 5 \cdot 13$, $170 = 2 \cdot 5 \cdot 17$, $255 = 3 \cdot 5 \cdot 17$ and
$510 = 2 \cdot 3 \cdot 5 \cdot 17$ divides $L_1 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, so
$n \equiv e \equiv r \pmod M$, and $n$ is solvable by Step 2.

## Every n not congruent to 1 modulo 278460 is solvable [cover-one-278460] - verified (Lean)

Every integer $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$ is solvable ([[solvable]]).

**Proof.** **Step 1: a solution from a factorisation of $5b^2d + 1$.** Let $b, c, d, m, k$ be positive integers with
$mk = 5b^2d + 1$, and let $n \ge 1$ be an integer with $n + m = 5bcd$. We show that $n$ is solvable. Put
$a = ck - b$. Then
$$am = cmk - bm = c\,(5b^2d + 1) - bm = b\,(5bcd - m) + c = bn + c > 0,$$
and $m > 0$, so $a$ is a positive integer. Moreover $a + b = ck$, and
$$nk + 1 = (5bcd - m)\,k + 1 = 5bcdk - (mk - 1) = 5bcdk - 5b^2d = 5bd\,(ck - b) = 5abd.$$
These are the hypotheses of case (C) of [[four-families]] for the positive integers $a, b, c, d$ and $k$, so $n$
is solvable.

**Step 2: the class $421 \bmod 1190$.** Let $n \ge 1$ with $n \equiv 421 \pmod{1190}$, and write
$n = 1190t + 421$ with an integer $t \ge 0$. Put
$$b = 34t + 13, \qquad c = 1, \qquad d = 7, \qquad m = 34, \qquad k = 1190t^2 + 910t + 174.$$
All five are positive integers. First, $5bcd = 35\,(34t + 13) = 1190t + 455 = n + m$. Second,
$$5b^2d + 1 = 35\,(34t + 13)^2 + 1 = 35\,(1156t^2 + 884t + 169) + 1 = 40460t^2 + 30940t + 5916
= 34\,(1190t^2 + 910t + 174) = mk.$$
By Step 1, $n$ is solvable. (Here $a = ck - b = 1190t^2 + 876t + 161$.)

**Step 3: the class $701 \bmod 1190$.** Let $n \ge 1$ with $n \equiv 701 \pmod{1190}$, and write
$n = 1190t + 701$ with an integer $t \ge 0$. Put
$$b = 34t + 21, \qquad c = 1, \qquad d = 7, \qquad m = 34, \qquad k = 1190t^2 + 1470t + 454.$$
All five are positive integers. First, $5bcd = 35\,(34t + 21) = 1190t + 735 = n + m$. Second,
$$5b^2d + 1 = 35\,(34t + 21)^2 + 1 = 35\,(1156t^2 + 1428t + 441) + 1 = 40460t^2 + 49980t + 15436
= 34\,(1190t^2 + 1470t + 454) = mk.$$
By Step 1, $n$ is solvable. (Here $a = ck - b = 1190t^2 + 1436t + 433$.)

**Step 4: conclusion.** Let $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$, and put $e = n \bmod 278460$. If
$e \notin \{98281, 114661\}$, then $e \notin \{1, 98281, 114661\}$ and $n$ is solvable by
[[cover-three-278460]]. Now $278460 = 1190 \cdot 234$, so $n \equiv e \pmod{1190}$. If $e = 98281$, then
$n \equiv 98281 = 1190 \cdot 82 + 701 \equiv 701 \pmod{1190}$ and $n$ is solvable by Step 3. If $e = 114661$,
then $n \equiv 114661 = 1190 \cdot 96 + 421 \equiv 421 \pmod{1190}$ and $n$ is solvable by Step 2.

## Every n outside three residue classes modulo 6404580 is solvable [cover-6404580] - verified (Lean)

Every integer $n \ge 2$ with $n \bmod 6404580 \notin \{1,\ 5012281,\ 5569201\}$ is solvable ([[solvable]]).

Here $6404580 = 278460 \cdot 23$, and an integer $n$ has $n \bmod 6404580 \in \{1, 5012281, 5569201\}$ if and
only if $n \equiv 1 \pmod{278460}$ and $n \bmod 23 \in \{1, 4, 6\}$. So, equivalently: every integer $n \ge 2$
is solvable, unless $n \equiv 1 \pmod{278460}$ and $n \bmod 23 \in \{1, 4, 6\}$.

**Proof.** **Step 1: the three residues.** We have $278460 = 23 \cdot 12106 + 22$, so $23 \nmid 278460$, and
$278460 \cdot 23 = 6404580$. By the Chinese remainder theorem, for every $i$ with $0 \le i < 23$ there is
exactly one residue $r_i$ modulo $6404580$ with $r_i \equiv 1 \pmod{278460}$ and $r_i \equiv i \pmod{23}$, and
an integer $n$ satisfies $n \equiv 1 \pmod{278460}$ and $n \equiv i \pmod{23}$ if and only if
$n \equiv r_i \pmod{6404580}$. Now
$$1 = 23 \cdot 0 + 1, \qquad 5012281 = 278460 \cdot 18 + 1 = 23 \cdot 217925 + 6, \qquad
5569201 = 278460 \cdot 20 + 1 = 23 \cdot 242139 + 4,$$
and all three numbers are less than $6404580$, so $r_1 = 1$, $r_6 = 5012281$ and $r_4 = 5569201$. Hence
$n \bmod 6404580 \in \{1, 5012281, 5569201\}$ if and only if $n \equiv 1 \pmod{278460}$ and
$n \bmod 23 \in \{1, 6, 4\}$. This is the equivalence asserted in the statement.

**Step 2: nineteen residue classes.** Each row of the two tables below names a residue class $r \bmod M$.
We claim that every integer $n \ge 1$ in such a class is solvable. Write $n = Mt + r$ with an integer
$t \ge 0$.

*Rows of the first table.* The numbers $w, e_1, f_1, e_2, f_2$ of the row are positive integers with
$w = e_1 f_1 = e_2 f_2$, and $s$ is a polynomial in $t$ with positive coefficients, so $s$ is a positive
integer. The last column gives $e_1 + n e_2$ as a polynomial in $t$, and it equals $(5w - 1)\,s$, where
$5w - 1$ is $69$, $299$, $1449$ for $w = 14$, $60$, $290$. So $e_1 + n e_2 + s = 5ws$, and $n$ is solvable by
case (B) of [[four-families]].

| class | $n$ | $w$ | $e_1$ | $f_1$ | $e_2$ | $f_2$ | $s$ | $e_1 + n e_2 = (5w-1)\,s$ |
|---|---|---|---|---|---|---|---|---|
| $31 \bmod 69$ | $69t+31$ | $14$ | $7$ | $2$ | $2$ | $7$ | $2t+1$ | $138t+69$ |
| $34 \bmod 69$ | $69t+34$ | $14$ | $1$ | $14$ | $2$ | $7$ | $2t+1$ | $138t+69$ |
| $49 \bmod 69$ | $69t+49$ | $14$ | $2$ | $7$ | $7$ | $2$ | $7t+5$ | $483t+345$ |
| $55 \bmod 69$ | $69t+55$ | $14$ | $14$ | $1$ | $1$ | $14$ | $t+1$ | $69t+69$ |
| $64 \bmod 69$ | $69t+64$ | $14$ | $1$ | $14$ | $14$ | $1$ | $14t+13$ | $966t+897$ |
| $67 \bmod 69$ | $69t+67$ | $14$ | $2$ | $7$ | $1$ | $14$ | $t+1$ | $69t+69$ |
| $196 \bmod 299$ | $299t+196$ | $60$ | $10$ | $6$ | $3$ | $20$ | $3t+2$ | $897t+598$ |
| $209 \bmod 299$ | $299t+209$ | $60$ | $3$ | $20$ | $10$ | $6$ | $10t+7$ | $2990t+2093$ |
| $568 \bmod 1449$ | $1449t+568$ | $290$ | $58$ | $5$ | $5$ | $58$ | $5t+2$ | $7245t+2898$ |
| $1324 \bmod 1449$ | $1449t+1324$ | $290$ | $5$ | $58$ | $58$ | $5$ | $58t+53$ | $84042t+76797$ |

*Rows of the second table.* The entries $a, b, c, d, k$ of the row are constants or polynomials in $t$ with
positive coefficients, so $a, b, c, d$ are positive integers. The column "$a + b = ck$" gives the common
value of $a + b$ and $ck$. The last column gives, in a row marked A, the common value of $n + k$ and $5abd$,
and in a row marked C the common value of $nk + 1$ and $5abd$. So $n$ is solvable by case (A), respectively
case (C), of [[four-families]].

| class | case | $n$ | $a$ | $b$ | $c$ | $d$ | $k$ | $a + b = ck$ | $n + k$ resp. $nk + 1$, $= 5abd$ |
|---|---|---|---|---|---|---|---|---|---|
| $51 \bmod 115$ | C | $115t+51$ | $9t+4$ | $23$ | $t+3$ | $1$ | $9$ | $9t+27$ | $1035t+460$ |
| $61 \bmod 115$ | C | $115t+61$ | $49t+26$ | $23$ | $t+1$ | $1$ | $49$ | $49t+49$ | $5635t+2990$ |
| $66 \bmod 115$ | C | $115t+66$ | $54t+31$ | $23$ | $t+1$ | $1$ | $54$ | $54t+54$ | $6210t+3565$ |
| $86 \bmod 115$ | C | $115t+86$ | $1$ | $23$ | $6$ | $4t+3$ | $4$ | $24$ | $460t+345$ |
| $91 \bmod 115$ | A | $115t+91$ | $1$ | $23$ | $1$ | $t+1$ | $24$ | $24$ | $115t+115$ |
| $106 \bmod 115$ | C | $115t+106$ | $294t+271$ | $23$ | $t+1$ | $1$ | $294$ | $294t+294$ | $33810t+31165$ |
| $111 \bmod 115$ | A | $115t+111$ | $1$ | $23$ | $6$ | $t+1$ | $4$ | $24$ | $115t+115$ |
| $421 \bmod 690$ | C | $690t+421$ | $59t+36$ | $23$ | $t+1$ | $6$ | $59$ | $59t+59$ | $40710t+24840$ |
| $631 \bmod 690$ | C | $690t+631$ | $269t+246$ | $23$ | $t+1$ | $6$ | $269$ | $269t+269$ | $185610t+169740$ |

**Step 3: the multiples of 23.** The number $23$ is solvable, with $(x, y, z) = (5, 58, 6670)$:
$5 \cdot 5 \cdot 58 \cdot 6670 = 9671500$ and
$23\,(58 \cdot 6670 + 5 \cdot 6670 + 5 \cdot 58) = 23\,(386860 + 33350 + 290) = 23 \cdot 420500 = 9671500$.
By [[multiples]], every positive multiple of $23$ is solvable.

**Step 4: conclusion.** Let $n \ge 2$ with $n \bmod 6404580 \notin \{1, 5012281, 5569201\}$. If
$n \not\equiv 1 \pmod{278460}$, then $n$ is solvable by [[cover-one-278460]]. Let now
$n \equiv 1 \pmod{278460}$, and put $i = n \bmod 23$. By Step 1, $i \notin \{1, 4, 6\}$. If $i = 0$, then $n$
is a positive multiple of $23$ and is solvable by Step 3. Otherwise $i$ is one of the nineteen numbers in the
table below, which names for $i$ a class $r \bmod M$ of Step 2 and the number $M' = M/23$:

| $i$ | class | $M'$ | | $i$ | class | $M'$ |
|---|---|---|---|---|---|---|
| $2$ | $209 \bmod 299$ | $13$ | | $14$ | $106 \bmod 115$ | $5$ |
| $3$ | $49 \bmod 69$ | $3$ | | $15$ | $61 \bmod 115$ | $5$ |
| $5$ | $51 \bmod 115$ | $5$ | | $16$ | $568 \bmod 1449$ | $63$ |
| $7$ | $421 \bmod 690$ | $30$ | | $17$ | $86 \bmod 115$ | $5$ |
| $8$ | $31 \bmod 69$ | $3$ | | $18$ | $64 \bmod 69$ | $3$ |
| $9$ | $55 \bmod 69$ | $3$ | | $19$ | $111 \bmod 115$ | $5$ |
| $10$ | $631 \bmod 690$ | $30$ | | $20$ | $66 \bmod 115$ | $5$ |
| $11$ | $34 \bmod 69$ | $3$ | | $21$ | $67 \bmod 69$ | $3$ |
| $12$ | $196 \bmod 299$ | $13$ | | $22$ | $91 \bmod 115$ | $5$ |
| $13$ | $1324 \bmod 1449$ | $63$ | | | | |

In every row $M = 23 M'$, the number $M'$ (one of $3, 5, 13, 30, 63$) divides
$278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, and $r \equiv 1 \pmod{M'}$ and
$r \equiv i \pmod{23}$. As $M' \mid 278460$, we get $n \equiv 1 \equiv r \pmod{M'}$; and
$n \equiv i \equiv r \pmod{23}$. Since $23$ is a prime that does not divide $278460$, it does not divide
$M'$, so $M'$ and $23$ are coprime and $n \equiv r \pmod{23M'}$, that is, $n \equiv r \pmod M$. By Step 2,
$n$ is solvable.

## Every n outside six residue classes modulo 32022900 is solvable [cover-32022900] - verified (Lean)

Every integer $n \ge 2$ with
$n \bmod 32022900 \notin \{1,\ 5569201,\ 6404581,\ 24226021,\ 25618321,\ 31187521\}$ is solvable ([[solvable]]).

Here $32022900 = 6404580 \cdot 5$.

**Proof.** **Step 1: five residue classes.** Each row of the table names a residue class $r \bmod M$ and polynomials
$a, b, c, d, k$ in $t$ with non-negative integer coefficients and positive constant term. We claim that every
integer $n \ge 1$ in the class is solvable. Write $n = Mt + r$ with an integer $t \ge 0$; then $a, b, c, d$ are
positive integers.

| row | class | case | $n$ | $a$ | $b$ | $c$ | $d$ | $k$ |
|---|---|---|---|---|---|---|---|---|
| 1 | $11 \bmod 25$ | C | $25t+11$ | $9t+4$ | $5$ | $t+1$ | $1$ | $9$ |
| 2 | $16 \bmod 25$ | C | $25t+16$ | $14t+9$ | $5$ | $t+1$ | $1$ | $14$ |
| 3 | $2881 \bmod 3450$ | A | $3450t+2881$ | $69t+59$ | $10$ | $t+1$ | $1$ | $69$ |
| 4 | $7456 \bmod 12075$ | C | $12075t+7456$ | $12075t^2+14981t+4647$ | $69t+43$ | $35$ | $1$ | $345t^2+430t+134$ |
| 5 | $20476 \bmod 36225$ | C | $36225t+20476$ | $36225t^2+42401t+12393$ | $1449t+877$ | $5$ | $1$ | $7245t^2+8770t+2654$ |

*Row 1.* $a + b = 9t + 9 = ck$, and $nk + 1 = 225t + 100 = 5 \cdot (9t+4) \cdot 5 \cdot 1 = 5abd$. So $n$ is
solvable by case (C) of [[four-families]].

*Row 2.* $a + b = 14t + 14 = ck$, and $nk + 1 = 350t + 225 = 5 \cdot (14t+9) \cdot 5 \cdot 1 = 5abd$. Case (C).

*Row 3.* $a + b = 69t + 69 = ck$, and $n + k = 3450t + 2950 = 5 \cdot (69t+59) \cdot 10 \cdot 1 = 5abd$. So $n$
is solvable by case (A) of [[four-families]].

*Row 4.* First, $35k = 12075t^2 + 15050t + 4690 = a + b$, so $a + b = ck$ and $a = 35k - b$. Next,
$5b^2 + 1 = 5\,(4761t^2 + 5934t + 1849) + 1 = 23805t^2 + 29670t + 9246 = 69k$, and
$175b = 12075t + 7525 = n + 69$. Hence
$$nk + 1 = (175b - 69)\,k + 1 = 175bk - (5b^2 + 1) + 1 = 5b\,(35k - b) = 5ab = 5abd .$$
Case (C).

*Row 5.* First, $5k = 36225t^2 + 43850t + 13270 = a + b$, so $a + b = ck$ and $a = 5k - b$. Next,
$5b^2 + 1 = 5\,(2099601t^2 + 2541546t + 769129) + 1 = 10498005t^2 + 12707730t + 3845646 = 1449k$, and
$25b = 36225t + 21925 = n + 1449$. Hence
$$nk + 1 = (25b - 1449)\,k + 1 = 25bk - (5b^2 + 1) + 1 = 5b\,(5k - b) = 5ab = 5abd .$$
Case (C).

**Step 2: conclusion.** Let $n \ge 2$ with
$n \bmod 32022900 \notin \{1, 5569201, 6404581, 24226021, 25618321, 31187521\}$, and put
$\beta = n \bmod 6404580$. If $\beta \notin \{1, 5012281, 5569201\}$, then $n$ is solvable by
[[cover-6404580]]. Let now $\beta \in \{1, 5012281, 5569201\}$. Since $5$ divides $6404580$ and
$\beta \equiv 1 \pmod 5$, we have $n \equiv 1 \pmod 5$, so $i = n \bmod 25$ is one of $1, 6, 11, 16, 21$.

If $i = 11$, then $n$ is solvable by row 1; if $i = 16$, by row 2.

Let $i \in \{1, 6, 21\}$. Since $6404580 = 5 \cdot 1280916$ and $5 \nmid 1280916$, the least common multiple of
$6404580$ and $25$ is $6404580 \cdot 5 = 32022900$, so $\rho = n \bmod 32022900$ is the only residue modulo
$32022900$ with $\rho \equiv \beta \pmod{6404580}$ and $\rho \equiv i \pmod{25}$. The table gives $\rho$ for
the nine pairs $(\beta, i)$; in each row $\rho = \beta + 6404580\,v$ with the $v$ named, $0 \le v \le 4$, and
the last two digits of $\rho$ show $\rho \bmod 25 = i$.

| $\beta$ | $i$ | $v$ | $\rho$ | |
|---|---|---|---|---|
| $1$ | $1$ | $0$ | $1$ | excluded |
| $1$ | $6$ | $1$ | $6404581$ | excluded |
| $1$ | $21$ | $4$ | $25618321$ | excluded |
| $5012281$ | $1$ | $4$ | $30630601$ | row 5: $30630601 = 36225 \cdot 845 + 20476$ |
| $5012281$ | $6$ | $0$ | $5012281$ | row 3: $5012281 = 3450 \cdot 1452 + 2881$ |
| $5012281$ | $21$ | $3$ | $24226021$ | excluded |
| $5569201$ | $1$ | $0$ | $5569201$ | excluded |
| $5569201$ | $6$ | $1$ | $11973781$ | row 4: $11973781 = 12075 \cdot 991 + 7456$ |
| $5569201$ | $21$ | $4$ | $31187521$ | excluded |

In the six rows marked "excluded", $\rho$ is one of the six residues that $n \bmod 32022900$ is assumed not to
be, so these pairs do not occur. In the other three rows, the modulus $M$ of the class named divides
$32022900 = 2^2 \cdot 3^2 \cdot 5^2 \cdot 7 \cdot 13 \cdot 17 \cdot 23$, because
$3450 = 2 \cdot 3 \cdot 5^2 \cdot 23$, $12075 = 3 \cdot 5^2 \cdot 7 \cdot 23$ and
$36225 = 3^2 \cdot 5^2 \cdot 7 \cdot 23$. So $n \equiv \rho \pmod M$, and by the division shown $\rho \equiv r \pmod M$;
hence $n$ lies in the class $r \bmod M$ and is solvable by Step 1.

## Every n outside fifteen residue classes modulo 608435100 is solvable [cover-608435100] - verified (Lean)

Every integer $n \ge 2$ whose residue $n \bmod 608435100$ is not one of the fifteen numbers
$$1,\ 95233321,\ 121687021,\ 224160301,\ 256183201,\ 262587781,\ 280409221,\ 377870221,$$
$$384274801,\ 421866901,\ 448320601,\ 486748081,\ 543553921,\ 570007621,\ 581981401$$
is solvable ([[solvable]]).

Here $608435100 = 32022900 \cdot 19$.

**Proof.** **Step 1: twenty-three residue classes.** Each row of the three tables below names a residue class
$r \bmod M$. We claim that every integer $n \ge 1$ in such a class is solvable. Write $n = Mt + r$ with an
integer $t \ge 0$; the column "$n$" repeats this.

*Rows of the first table.* The numbers $w, e_1, f_1, e_2, f_2$ of the row are positive integers with
$w = e_1 f_1 = e_2 f_2$, and $s$ is a polynomial in $t$ with positive integer coefficients, so $s$ is a positive
integer. The last column gives $e_1 + n e_2$ as a polynomial in $t$, and it equals $(5w - 1)\,s$, where
$5w - 1$ is $19$ for $w = 4$ and $399$ for $w = 80$. So $e_1 + n e_2 + s = 5ws$, and $n$ is solvable by
case (B) of [[four-families]].

| class | $n$ | $w$ | $e_1$ | $f_1$ | $e_2$ | $f_2$ | $s$ | $e_1 + n e_2 = (5w-1)\,s$ |
|---|---|---|---|---|---|---|---|---|
| $9 \bmod 19$ | $19t+9$ | $4$ | $1$ | $4$ | $2$ | $2$ | $2t+1$ | $38t+19$ |
| $14 \bmod 19$ | $19t+14$ | $4$ | $1$ | $4$ | $4$ | $1$ | $4t+3$ | $76t+57$ |
| $15 \bmod 19$ | $19t+15$ | $4$ | $4$ | $1$ | $1$ | $4$ | $t+1$ | $19t+19$ |
| $17 \bmod 19$ | $19t+17$ | $4$ | $2$ | $2$ | $1$ | $4$ | $t+1$ | $19t+19$ |
| $18 \bmod 19$ | $19t+18$ | $4$ | $1$ | $4$ | $1$ | $4$ | $t+1$ | $19t+19$ |
| $274 \bmod 399$ | $399t+274$ | $80$ | $5$ | $16$ | $16$ | $5$ | $16t+11$ | $6384t+4389$ |
| $316 \bmod 399$ | $399t+316$ | $80$ | $16$ | $5$ | $5$ | $16$ | $5t+4$ | $1995t+1596$ |

*Rows of the second table.* The entries $a, b, c, d, k$ of the row are positive integers or polynomials in
$t$ with non-negative integer coefficients and positive constant term, so $a, b, c, d$ are positive integers.
The column "$a + b = ck$" gives the common value of $a + b$ and $ck$. The last column gives, in a row marked
A, the common value of $n + k$ and $5abd$, and in a row marked C the common value of $nk + 1$ and $5abd$.
So $n$ is solvable by case (A), respectively case (C), of [[four-families]].

| class | case | $n$ | $a$ | $b$ | $c$ | $d$ | $k$ | $a + b = ck$ | $n + k$ resp. $nk + 1$, $= 5abd$ |
|---|---|---|---|---|---|---|---|---|---|
| $61 \bmod 95$ | C | $95t+61$ | $14t+9$ | $19$ | $t+2$ | $1$ | $14$ | $14t+28$ | $1330t+855$ |
| $81 \bmod 95$ | C | $95t+81$ | $129t+110$ | $19$ | $t+1$ | $1$ | $129$ | $129t+129$ | $12255t+10450$ |
| $41 \bmod 190$ | C | $190t+41$ | $190t^2+101t+13$ | $19t+6$ | $1$ | $2$ | $190t^2+120t+19$ | $190t^2+120t+19$ | $36100t^3+30590t^2+8530t+780$ |
| $111 \bmod 190$ | C | $190t+111$ | $190t^2+241t+76$ | $19t+13$ | $1$ | $2$ | $190t^2+260t+89$ | $190t^2+260t+89$ | $36100t^3+70490t^2+45770t+9880$ |
| $101 \bmod 380$ | C | $380t+101$ | $380t^2+221t+32$ | $19t+6$ | $2$ | $2$ | $190t^2+120t+19$ | $380t^2+240t+38$ | $72200t^3+64790t^2+19340t+1920$ |
| $241 \bmod 380$ | C | $380t+241$ | $380t^2+501t+165$ | $19t+13$ | $2$ | $2$ | $190t^2+260t+89$ | $380t^2+520t+178$ | $72200t^3+144590t^2+96480t+21450$ |
| $771 \bmod 3325$ | C | $3325t+771$ | $5$ | $133$ | $2$ | $69t+16$ | $69$ | $138$ | $229425t+53200$ |
| $2206 \bmod 3325$ | C | $3325t+2206$ | $104t+69$ | $35$ | $t+1$ | $19$ | $104$ | $104t+104$ | $345800t+229425$ |
| $3221 \bmod 3325$ | C | $3325t+3221$ | $1119t+1084$ | $35$ | $t+1$ | $19$ | $1119$ | $1119t+1119$ | $3720675t+3604300$ |
| $3256 \bmod 3325$ | A | $3325t+3256$ | $5$ | $133$ | $2$ | $t+1$ | $69$ | $138$ | $3325t+3325$ |
| $3431 \bmod 4370$ | A | $4370t+3431$ | $19t+15$ | $23$ | $t+2$ | $2$ | $19$ | $19t+38$ | $4370t+3450$ |
| $9871 \bmod 15295$ | C | $15295t+9871$ | $454t+293$ | $161$ | $t+1$ | $19$ | $454$ | $454t+454$ | $6943930t+4481435$ |
| $14841 \bmod 15295$ | C | $15295t+14841$ | $5424t+5263$ | $161$ | $t+1$ | $19$ | $5424$ | $5424t+5424$ | $82960080t+80497585$ |
| $13231 \bmod 91770$ | A | $91770t+13231$ | $69t+10$ | $266$ | $t+4$ | $1$ | $69$ | $69t+276$ | $91770t+13300$ |

*Rows of the third table.* The numbers $m, e_1, e_2$ of the row are positive integers, and $x, f_1, f_2, s$
are polynomials in $t$ with positive integer coefficients, so they are positive integers. In both rows
$x = e_1 f_1 = e_2 f_2$ as polynomials in $t$: in the first row $2\,(95t+60) = 5\,(38t+24) = 190t+120$, in the
second $1 \cdot (874t+598) = 46\,(19t+13) = 874t+598$. The column "$5x = n + m$" gives the common value of
$5x$ and $n + m$, the last column the common value of $e_1 + n e_2$ and $ms$. So $n$ is solvable by case (D)
of [[four-families]].

| class | $n$ | $m$ | $x$ | $e_1$ | $f_1$ | $e_2$ | $f_2$ | $s$ | $5x = n + m$ | $e_1 + n e_2 = ms$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $581 \bmod 950$ | $950t+581$ | $19$ | $190t+120$ | $2$ | $95t+60$ | $5$ | $38t+24$ | $250t+153$ | $950t+600$ | $4750t+2907$ |
| $2971 \bmod 4370$ | $4370t+2971$ | $19$ | $874t+598$ | $1$ | $874t+598$ | $46$ | $19t+13$ | $10580t+7193$ | $4370t+2990$ | $201020t+136667$ |

**Step 2: the multiples of 19.** The number $19$ is solvable, with $(x, y, z) = (4, 77, 5852)$:
$5 \cdot 4 \cdot 77 \cdot 5852 = 9012080$ and
$19\,(77 \cdot 5852 + 4 \cdot 5852 + 4 \cdot 77) = 19\,(450604 + 23408 + 308) = 19 \cdot 474320 = 9012080$.
By [[multiples]], every positive multiple of $19$ is solvable.

**Step 3: conclusion.** Let $n \ge 2$ be an integer whose residue modulo $608435100$ is not one of the fifteen
numbers of the statement, and put $\beta = n \bmod 32022900$. If
$\beta \notin \{1, 5569201, 6404581, 24226021, 25618321, 31187521\}$, then $n$ is solvable by
[[cover-32022900]]. Let now $\beta$ be one of these six numbers. Each of them is $\equiv 1 \pmod{420}$:
$$5569201 = 420 \cdot 13260 + 1,\quad 6404581 = 420 \cdot 15249 + 1,\quad 24226021 = 420 \cdot 57681 + 1,$$
$$25618321 = 420 \cdot 60996 + 1,\quad 31187521 = 420 \cdot 74256 + 1 .$$
Since $32022900 = 420 \cdot 76245$, it follows that $n \equiv \beta \equiv 1 \pmod{420}$. Put $i = n \bmod 19$.

*Case $i = 0$.* Then $n$ is a positive multiple of $19$ and is solvable by Step 2.

*Case $i \in \{3, 4, 5, 6, 8, 9, 12, 13, 14, 15, 16, 17, 18\}$.* The table names for $i$ a class $r \bmod M$
of Step 1 and the number $M' = M/19$:

| $i$ | class | $M'$ | $r = M'q + 1$ | $r = 19q' + i$ |
|---|---|---|---|---|
| $3$ | $41 \bmod 190$ | $10$ | $10 \cdot 4 + 1$ | $19 \cdot 2 + 3$ |
| $4$ | $61 \bmod 95$ | $5$ | $5 \cdot 12 + 1$ | $19 \cdot 3 + 4$ |
| $5$ | $81 \bmod 95$ | $5$ | $5 \cdot 16 + 1$ | $19 \cdot 4 + 5$ |
| $6$ | $101 \bmod 380$ | $20$ | $20 \cdot 5 + 1$ | $19 \cdot 5 + 6$ |
| $8$ | $274 \bmod 399$ | $21$ | $21 \cdot 13 + 1$ | $19 \cdot 14 + 8$ |
| $9$ | $9 \bmod 19$ | $1$ | $1 \cdot 8 + 1$ | $19 \cdot 0 + 9$ |
| $12$ | $316 \bmod 399$ | $21$ | $21 \cdot 15 + 1$ | $19 \cdot 16 + 12$ |
| $13$ | $241 \bmod 380$ | $20$ | $20 \cdot 12 + 1$ | $19 \cdot 12 + 13$ |
| $14$ | $14 \bmod 19$ | $1$ | $1 \cdot 13 + 1$ | $19 \cdot 0 + 14$ |
| $15$ | $15 \bmod 19$ | $1$ | $1 \cdot 14 + 1$ | $19 \cdot 0 + 15$ |
| $16$ | $111 \bmod 190$ | $10$ | $10 \cdot 11 + 1$ | $19 \cdot 5 + 16$ |
| $17$ | $17 \bmod 19$ | $1$ | $1 \cdot 16 + 1$ | $19 \cdot 0 + 17$ |
| $18$ | $18 \bmod 19$ | $1$ | $1 \cdot 17 + 1$ | $19 \cdot 0 + 18$ |

In every row $M = 19 M'$, the number $M'$ (one of $1, 5, 10, 20, 21$) divides $420$, and the last two columns
show $r \equiv 1 \pmod{M'}$ and $r \equiv i \pmod{19}$. As $M' \mid 420$, we get $n \equiv 1 \equiv r \pmod{M'}$;
and $n \equiv i \equiv r \pmod{19}$. Since $19$ is a prime that does not divide $420 = 2^2 \cdot 3 \cdot 5 \cdot 7$,
the numbers $M'$ and $19$ are coprime, so $n \equiv r \pmod{19M'}$, that is, $n \equiv r \pmod M$. By Step 1,
$n$ is solvable.

*Case $i \in \{1, 2, 7, 10, 11\}$.* Since
$32022900 = 2^2 \cdot 3^2 \cdot 5^2 \cdot 7 \cdot 13 \cdot 17 \cdot 23$ is not divisible by the prime $19$, the
least common multiple of $32022900$ and $19$ is $32022900 \cdot 19 = 608435100$, so $\rho = n \bmod 608435100$
is the only residue modulo $608435100$ with $\rho \equiv \beta \pmod{32022900}$ and $\rho \equiv i \pmod{19}$.
The table gives $\rho$ for the thirty pairs $(\beta, i)$: in each row $\rho = \beta + 32022900\,v$ with the $v$
named, $0 \le v \le 18$ (so $0 \le \rho < 608435100$), and the fifth column shows $\rho \equiv i \pmod{19}$.

| $\beta$ | $i$ | $v$ | $\rho = \beta + 32022900\,v$ | $\rho = 19q + i$ | |
|---|---|---|---|---|---|
| $1$ | $1$ | $0$ | $1$ | $19 \cdot 0 + 1$ | excluded |
| $1$ | $2$ | $14$ | $448320601$ | $19 \cdot 23595821 + 2$ | excluded |
| $1$ | $7$ | $8$ | $256183201$ | $19 \cdot 13483326 + 7$ | excluded |
| $1$ | $10$ | $12$ | $384274801$ | $19 \cdot 20224989 + 10$ | excluded |
| $1$ | $11$ | $7$ | $224160301$ | $19 \cdot 11797910 + 11$ | excluded |
| $5569201$ | $1$ | $18$ | $581981401$ | $19 \cdot 30630600 + 1$ | excluded |
| $5569201$ | $2$ | $13$ | $421866901$ | $19 \cdot 22203521 + 2$ | excluded |
| $5569201$ | $7$ | $7$ | $229729501$ | $19 \cdot 12091026 + 7$ | $2971 \bmod 4370$: $\rho = 4370 \cdot 52569 + 2971$ |
| $5569201$ | $10$ | $11$ | $357821101$ | $19 \cdot 18832689 + 10$ | $9871 \bmod 15295$: $\rho = 15295 \cdot 23394 + 9871$ |
| $5569201$ | $11$ | $6$ | $197706601$ | $19 \cdot 10405610 + 11$ | $3431 \bmod 4370$: $\rho = 4370 \cdot 45241 + 3431$ |
| $6404581$ | $1$ | $15$ | $486748081$ | $19 \cdot 25618320 + 1$ | excluded |
| $6404581$ | $2$ | $10$ | $326633581$ | $19 \cdot 17191241 + 2$ | $2206 \bmod 3325$: $\rho = 3325 \cdot 98235 + 2206$ |
| $6404581$ | $7$ | $4$ | $134496181$ | $19 \cdot 7078746 + 7$ | $3256 \bmod 3325$: $\rho = 3325 \cdot 40449 + 3256$ |
| $6404581$ | $10$ | $8$ | $262587781$ | $19 \cdot 13820409 + 10$ | excluded |
| $6404581$ | $11$ | $3$ | $102473281$ | $19 \cdot 5393330 + 11$ | $581 \bmod 950$: $\rho = 950 \cdot 107866 + 581$ |
| $24226021$ | $1$ | $8$ | $280409221$ | $19 \cdot 14758380 + 1$ | excluded |
| $24226021$ | $2$ | $3$ | $120294721$ | $19 \cdot 6331301 + 2$ | $14841 \bmod 15295$: $\rho = 15295 \cdot 7864 + 14841$ |
| $24226021$ | $7$ | $16$ | $536592421$ | $19 \cdot 28241706 + 7$ | $13231 \bmod 91770$: $\rho = 91770 \cdot 5847 + 13231$ |
| $24226021$ | $10$ | $1$ | $56248921$ | $19 \cdot 2960469 + 10$ | $3221 \bmod 3325$: $\rho = 3325 \cdot 16916 + 3221$ |
| $24226021$ | $11$ | $15$ | $504569521$ | $19 \cdot 26556290 + 11$ | $771 \bmod 3325$: $\rho = 3325 \cdot 151750 + 771$ |
| $25618321$ | $1$ | $3$ | $121687021$ | $19 \cdot 6404580 + 1$ | excluded |
| $25618321$ | $2$ | $17$ | $570007621$ | $19 \cdot 30000401 + 2$ | excluded |
| $25618321$ | $7$ | $11$ | $377870221$ | $19 \cdot 19887906 + 7$ | excluded |
| $25618321$ | $10$ | $15$ | $505961821$ | $19 \cdot 26629569 + 10$ | $3221 \bmod 3325$: $\rho = 3325 \cdot 152168 + 3221$ |
| $25618321$ | $11$ | $10$ | $345847321$ | $19 \cdot 18202490 + 11$ | $771 \bmod 3325$: $\rho = 3325 \cdot 104014 + 771$ |
| $31187521$ | $1$ | $2$ | $95233321$ | $19 \cdot 5012280 + 1$ | excluded |
| $31187521$ | $2$ | $16$ | $543553921$ | $19 \cdot 28608101 + 2$ | excluded |
| $31187521$ | $7$ | $10$ | $351416521$ | $19 \cdot 18495606 + 7$ | $2971 \bmod 4370$: $\rho = 4370 \cdot 80415 + 2971$ |
| $31187521$ | $10$ | $14$ | $479508121$ | $19 \cdot 25237269 + 10$ | $3221 \bmod 3325$: $\rho = 3325 \cdot 144212 + 3221$ |
| $31187521$ | $11$ | $9$ | $319393621$ | $19 \cdot 16810190 + 11$ | $771 \bmod 3325$: $\rho = 3325 \cdot 96058 + 771$ |

In the fifteen rows marked "excluded", $\rho$ is one of the fifteen numbers that $n \bmod 608435100$ is assumed
not to be, so these pairs $(\beta, i)$ do not occur. In each of the other fifteen rows the last column names a
class $r \bmod M$ of Step 1 and shows $\rho \equiv r \pmod M$. The modulus $M$ divides
$608435100 = 2^2 \cdot 3^2 \cdot 5^2 \cdot 7 \cdot 13 \cdot 17 \cdot 19 \cdot 23$, because
$950 = 2 \cdot 5^2 \cdot 19$, $3325 = 5^2 \cdot 7 \cdot 19$, $4370 = 2 \cdot 5 \cdot 19 \cdot 23$,
$15295 = 5 \cdot 7 \cdot 19 \cdot 23$ and $91770 = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 19 \cdot 23$. So
$n \equiv \rho \equiv r \pmod M$, and $n$ is solvable by Step 1.

The cases cover all $i$ with $0 \le i \le 18$, so $n$ is solvable.

## Every n outside fourteen residue classes modulo 608435100 is solvable [cover-fourteen-608435100] - verified (Lean)

Every integer $n \ge 2$ whose residue $n \bmod 608435100$ is not one of the fourteen numbers
$$1,\ 95233321,\ 121687021,\ 224160301,\ 256183201,\ 262587781,\ 280409221,$$
$$384274801,\ 421866901,\ 448320601,\ 486748081,\ 543553921,\ 570007621,\ 581981401$$
is solvable ([[solvable]]).

Compared with [[cover-608435100]], the residue $377870221$ is no longer excluded: every integer $n \ge 2$
with $n \equiv 377870221 \pmod{608435100}$ is solvable.

**Proof.** Write $L = 608435100 = 2^2 \cdot 3^2 \cdot 5^2 \cdot 7 \cdot 13 \cdot 17 \cdot 19 \cdot 23$.

**Step 1: five residue classes.** Each row of the table names a residue class $r \bmod M$. We claim that
every integer $n \ge 1$ in such a class is solvable. Write $n = Mt + r$ with an integer $t \ge 0$; the column
"$n$" repeats this. The entries $a, b, c, d, k$ of the row are positive integers or polynomials in $t$ with
non-negative integer coefficients and positive constant term, so $a, b, c, d$ are positive integers. The
column "$a + b = ck$" gives the common value of $a + b$ and $ck$, the last column the common value of
$nk + 1$ and $5abd$. So $n$ is solvable by case (C) of [[four-families]].

| class | $n$ | $a$ | $b$ | $c$ | $d$ | $k$ | $a + b = ck$ | $nk + 1 = 5abd$ |
|---|---|---|---|---|---|---|---|---|
| $171 \bmod 250$ | $250t+171$ | $19t+13$ | $25$ | $t+2$ | $2$ | $19$ | $19t+38$ | $4750t+3250$ |
| $346 \bmod 375$ | $375t+346$ | $194t+179$ | $15$ | $t+1$ | $5$ | $194$ | $194t+194$ | $72750t+67125$ |
| $1321 \bmod 1500$ | $1500t+1321$ | $419t+369$ | $50$ | $t+1$ | $6$ | $419$ | $419t+419$ | $628500t+553500$ |
| $1496 \bmod 1625$ | $1625t+1496$ | $4094t+3769$ | $325$ | $t+1$ | $1$ | $4094$ | $4094t+4094$ | $6652750t+6124625$ |
| $2021 \bmod 4750$ | $4750t+2021$ | $369t+157$ | $950$ | $t+3$ | $1$ | $369$ | $369t+1107$ | $1752750t+745750$ |

**Step 2: the class $377870221 \bmod L$.** Let $n \ge 1$ be an integer with $n \equiv 377870221 \pmod L$.
The numbers $4$, $3$, $13$, $19$ and $25$ divide $L$, and
$$377870221 = 12 \cdot 31489185 + 1 = 13 \cdot 29066940 + 1 = 19 \cdot 19887906 + 7 = 25 \cdot 15114808 + 21 .$$
So $n \equiv 1 \pmod{12}$, $n \equiv 1 \pmod{13}$, $n \equiv 7 \pmod{19}$ and $n \equiv 21 \pmod{25}$; in
particular $n$ is odd and $n \equiv 1 \pmod 3$. As $n \equiv 21 \pmod{25}$, the residue $j = n \bmod 125$ is one
of $21, 46, 71, 96, 121$. In each of the five cases $n$ lies in a class of Step 1:

| $j$ | what is used besides $n \equiv j \pmod{125}$ | class $r \bmod M$ | $M$ | $r$ |
|---|---|---|---|---|
| $21$ | $n \equiv 1 \pmod 2$, $n \equiv 7 \pmod{19}$ | $2021 \bmod 4750$ | $125 \cdot 38$ | $125 \cdot 16 + 21 = 38 \cdot 53 + 7$ |
| $46$ | $n \equiv 1 \pmod 2$ | $171 \bmod 250$ | $125 \cdot 2$ | $125 \cdot 1 + 46 = 2 \cdot 85 + 1$ |
| $71$ | $n \equiv 1 \pmod{12}$ | $1321 \bmod 1500$ | $125 \cdot 12$ | $125 \cdot 10 + 71 = 12 \cdot 110 + 1$ |
| $96$ | $n \equiv 1 \pmod 3$ | $346 \bmod 375$ | $125 \cdot 3$ | $125 \cdot 2 + 96 = 3 \cdot 115 + 1$ |
| $121$ | $n \equiv 1 \pmod{13}$ | $1496 \bmod 1625$ | $125 \cdot 13$ | $125 \cdot 11 + 121 = 13 \cdot 115 + 1$ |

In every row $M = 125\,g$ with $g \in \{38, 2, 12, 3, 13\}$ coprime to $125$, and the last column shows
$r \equiv j \pmod{125}$ and $r \equiv n \pmod g$: for $g = 2, 12, 3, 13$ because $r \equiv 1 \equiv n \pmod g$,
and for $g = 38$ because $n$ is odd with $n \equiv 7 \pmod{19}$, so $n \equiv 7 \pmod{38}$, and
$r = 2021 \equiv 7 \pmod{38}$. Hence $n \equiv r$ modulo $125$ and modulo $g$, and so modulo $125\,g = M$.
By Step 1, $n$ is solvable.

**Step 3: conclusion.** Let $n \ge 2$ be an integer whose residue $\rho = n \bmod L$ is not one of the
fourteen numbers of the statement. If $\rho = 377870221$, then $n$ is solvable by Step 2. Otherwise $\rho$
is none of the fifteen numbers
$$1,\ 95233321,\ 121687021,\ 224160301,\ 256183201,\ 262587781,\ 280409221,\ 377870221,$$
$$384274801,\ 421866901,\ 448320601,\ 486748081,\ 543553921,\ 570007621,\ 581981401$$
(the fourteen of the statement and $377870221$), and $n$ is solvable by [[cover-608435100]].

## Every n at least 2 in fifteen residue classes modulo 608435100 is solvable [residual-608435100] - reviewed, rests on unchecked

Every integer $n \ge 2$ whose residue $n \bmod 608435100$ is one of the fifteen numbers
$$1,\ 95233321,\ 121687021,\ 224160301,\ 256183201,\ 262587781,\ 280409221,\ 377870221,$$
$$384274801,\ 421866901,\ 448320601,\ 486748081,\ 543553921,\ 570007621,\ 581981401$$
is solvable ([[solvable]]).

**Proof.** Let $n \ge 2$ be an integer whose residue $\rho = n \bmod 608435100$ is one of the fifteen numbers. If
$\rho = 377870221$, then $\rho$ is not one of the fourteen numbers
$$1,\ 95233321,\ 121687021,\ 224160301,\ 256183201,\ 262587781,\ 280409221,$$
$$384274801,\ 421866901,\ 448320601,\ 486748081,\ 543553921,\ 570007621,\ 581981401,$$
and $n$ is solvable by [[cover-fourteen-608435100]]. Otherwise $\rho$ is one of these fourteen numbers, and
$n$ is solvable by [[residual-fourteen-608435100]].

## Every n at least 2 in six residue classes modulo 32022900 is solvable [residual-32022900] - reviewed, rests on unchecked

Every integer $n \ge 2$ with
$n \bmod 32022900 \in \{1,\ 5569201,\ 6404581,\ 24226021,\ 25618321,\ 31187521\}$ is solvable ([[solvable]]).

**Proof.** Let $n \ge 2$ with $n \bmod 32022900 \in \{1, 5569201, 6404581, 24226021, 25618321, 31187521\}$, and put
$\rho = n \bmod 608435100$. If $\rho$ is not one of the fifteen numbers
$$1,\ 95233321,\ 121687021,\ 224160301,\ 256183201,\ 262587781,\ 280409221,\ 377870221,$$
$$384274801,\ 421866901,\ 448320601,\ 486748081,\ 543553921,\ 570007621,\ 581981401,$$
then $n$ is solvable by [[cover-608435100]]. If $\rho$ is one of these fifteen numbers, then $n$ is solvable
by [[residual-608435100]].

## Every n at least 2 in the residue classes 1, 5012281, 5569201 modulo 6404580 is solvable [residual-6404580] - reviewed, rests on unchecked

Every integer $n \ge 2$ with $n \bmod 6404580 \in \{1,\ 5012281,\ 5569201\}$ is solvable ([[solvable]]).

**Proof.** Let $n \ge 2$ with $n \bmod 6404580 \in \{1, 5012281, 5569201\}$, and put $\rho = n \bmod 32022900$. If
$\rho \notin \{1, 5569201, 6404581, 24226021, 25618321, 31187521\}$, then $n$ is solvable by
[[cover-32022900]]. If $\rho$ is one of these six numbers, then $n$ is solvable by [[residual-32022900]].

## Every n at least 2 congruent to 1 modulo 278460 is solvable [residual-one-278460] - reviewed, rests on unchecked

Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ is solvable ([[solvable]]).

**Proof.** Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$. If $n \bmod 6404580 \notin \{1, 5012281, 5569201\}$, then $n$
is solvable by [[cover-6404580]]. If $n \bmod 6404580 \in \{1, 5012281, 5569201\}$, then $n$ is solvable by
[[residual-6404580]].

## Every n in the residue classes 1, 98281, 114661 modulo 278460 is solvable [residual-three-278460] - reviewed, rests on unchecked

Every integer $n \ge 2$ with $n \bmod 278460 \in \{1,\ 98281,\ 114661\}$ is solvable ([[solvable]]).

**Proof.** Let $n \ge 2$ with $n \bmod 278460 \in \{1, 98281, 114661\}$. If $n \bmod 278460 \ne 1$, then
$n \not\equiv 1 \pmod{278460}$ and $n$ is solvable by [[cover-one-278460]]. If $n \bmod 278460 = 1$, then
$n \equiv 1 \pmod{278460}$ and $n$ is solvable by [[residual-one-278460]].

## Every n in the 39 residue classes modulo 278460 is solvable [residual-278460] - reviewed, rests on unchecked

Let $L_1 = 278460$ and $E_1$ be as in [[leftover-278460]]. Every integer $n \ge 2$ with
$n \bmod L_1 \in E_1$ is solvable ([[solvable]]).

**Proof.** Let $n \ge 2$ with $n \bmod L_1 \in E_1$. The residue $n \bmod L_1$ either is not in $\{1, 98281, 114661\}$ or
is in it. In the first case $n$ is solvable by [[cover-three-278460]], in the second case by
[[residual-three-278460]].

## Every n congruent to 1 modulo 420 is solvable [residual-420] - reviewed, rests on unchecked

Every integer $n \ge 2$ with $n \equiv 1 \pmod{420}$ is solvable ([[solvable]]).

**Proof.** Let $n \ge 2$ with $n \equiv 1 \pmod{420}$, and let $L_1 = 278460$ and $E_1$ be as in [[leftover-278460]].
The residue $n \bmod L_1$ either is not in $E_1$ or is in $E_1$. In the first case $n$ is solvable by
[[cover-278460]], in the second case by [[residual-278460]].

## Every n at least 2 is solvable [main] - reviewed, rests on unchecked

Every integer $n \ge 2$ is solvable: there are positive integers $x, y, z$ with
$\dfrac5n = \dfrac1x + \dfrac1y + \dfrac1z$.

This is the conjecture itself, and it is open. It is the goal as the mathematician set it: a result for part of
the integers is a step on the route to it and does not take its place.

**Proof.** Let $n \ge 2$. If $n \not\equiv 1 \pmod{420}$, then $n$ is solvable by [[cover-420]]. If
$n \equiv 1 \pmod{420}$, then $n$ is solvable by [[residual-420]]. By [[solvable]], for $n \ge 1$ being
solvable means exactly that $\frac5n = \frac1x + \frac1y + \frac1z$ for some positive integers $x, y, z$.

# What it does not present as proved

- Every n at least 2 in fourteen residue classes modulo 608435100 is solvable [residual-fourteen-608435100]: open
