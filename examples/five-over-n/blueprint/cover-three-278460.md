---
kind: theorem
title: Every n outside three residue classes modulo 278460 is solvable
uses: [solvable, four-families, leftover-278460, cover-278460]
lean: FiveOverN.cover_278460_three
---
Let $L_1 = 278460$. Every integer $n \ge 2$ with $n \bmod L_1 \notin \{1,\ 98281,\ 114661\}$ is solvable
([[solvable]]).

## Proof
**Step 1: a class for every factorisation of $5b^2d + 1$.** Let $b, d, m, k$ be positive integers with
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

## Notes
`python3 code/gen_three.py` checks every number in the two tables with exact integers (and the solutions
themselves for $t < 60$) and prints the tables; with `--write` it also writes
`lean/FiveOverN/Three278460.lean`. That file holds the ten theorems `mod_130_41`, `mod_130_61`, `mod_130_81`,
`mod_130_111`, `mod_170_111`, `mod_170_121`, `mod_255_91`, `mod_255_241`, `mod_510_211`, `mod_510_481` in the
form the problem asks for, and `cover_278460_three`, which runs through the 36 residues and passes the rest
to `cover_278460`. All moduli divide $278460$, so the least common multiple of the moduli stays $278460$.

In the scoring this raises the share of the primes proved solvable from $1 - 39/55296 \approx 99.929\%$ to
$1 - 3/55296 \approx 99.9946\%$.

**Why the four families missed these classes.** The earlier search took each case of [[four-families]] with
its *small parameters fixed* and one parameter linear in $n$: in (C), $a, b, k$ fixed and $d$ growing, which
gives $nk \equiv -1 \pmod{5ab}$. Step 1 is the same case (C) cut differently: $b, d, k$ fixed, and $a$ and $c$
growing together. Counting degrees in $nk + 1 = 5abd$, $a + b = ck$ (and in $n + k = 5abd$, $a + b = ck$ for
case (A)) suggests that there are exactly three ways for each of the two types to make $n$ linear in a
parameter $t$ while the other letters are polynomials in $t$:

- $n$ divides one denominator: $d$ grows (C, fixed $a, b, k$); $a, c$ grow (Step 1, fixed $b, d, k$); $a, d, k$
  grow (D).
- $n$ divides two denominators: $d$ grows (A, fixed $a, b, k$); $a, c$ grow (fixed $b, d, k$: the class
  $n \equiv -k - 5b^2d \pmod{5bdk}$); $a, k$ grow (B).

The sixth one, $n \equiv -k - 5b^2d \pmod{5bdk}$, is also new, but for moduli dividing $278460$ it covers
nothing that Step 1 does not (`python3 code/explore_new.py 278460`). That count is a heuristic, not a
statement of this blueprint; if it is right, no further linear identity with modulus dividing $278460$
exists, and the three classes $1$, $98281$, $114661$ are exactly what such identities leave.

The three classes are $n \equiv 1 \pmod{16380}$ (that is, modulo $1260 \cdot 13$) with
$n \bmod 17 \in \{1, 4, 13\}$. The four classes modulo $130$ alone bring the leftover modulo $5460$ down from
five classes to the single class $1$.
