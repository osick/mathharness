# What the harness presents as proved

Every statement that `mh status` shows as reviewed or verified, in the order of the argument.

## Solutions of type I [type-one] - verified (Lean)

Let $n, a, b, c, d$ be natural numbers with $n \ge 1$ and $b \ge 1$ such that

$$c + n\,(a + b) \;=\; 5\,a\,b\,c\,d.$$

Then $n$ is solvable in the sense of [[solvable]].

**Proof.** Since $n \ge 1$ and $b \ge 1$, the left side is at least $n b \ge 1$. So $5abcd \ge 1$, and therefore
$a \ge 1$, $c \ge 1$ and $d \ge 1$ (a product of natural numbers with a factor $0$ is $0$).

Put $x = a b d n$, $y = a c d$, $z = b c d$. These are positive integers, as products of positive integers. Then

$$y z + x z + x y \;=\; a b c^2 d^2 + a b^2 c d^2 n + a^2 b c d^2 n \;=\; a b c d^2\,\bigl(c + n b + n a\bigr)
\;=\; a b c d^2 \cdot 5 a b c d \;=\; 5 a^2 b^2 c^2 d^3,$$

where the third equality is the hypothesis. Hence

$$n\,(y z + x z + x y) \;=\; 5 a^2 b^2 c^2 d^3 n \;=\; 5 \cdot (a b d n)\cdot(a c d)\cdot(b c d) \;=\; 5 x y z ,$$

which is the equation in [[solvable]].

## Solutions of type II [type-two] - verified (Lean)

Let $n, a, b, c, d$ be natural numbers with $n \ge 1$ and $b \ge 1$ such that

$$n\,c + a + b \;=\; 5\,a\,b\,c\,d.$$

Then $n$ is solvable in the sense of [[solvable]].

**Proof.** Since $b \ge 1$, the left side is at least $1$. So $5abcd \ge 1$, and therefore $a \ge 1$, $c \ge 1$ and $d \ge 1$
(a product of natural numbers with a factor $0$ is $0$).

Put $x = a b d$, $y = a c d n$, $z = b c d n$. These are positive integers, as products of positive integers
($n \ge 1$). Then

$$y z + x z + x y \;=\; a b c^2 d^2 n^2 + a b^2 c d^2 n + a^2 b c d^2 n \;=\; a b c d^2 n\,\bigl(n c + b + a\bigr)
\;=\; a b c d^2 n \cdot 5 a b c d \;=\; 5 a^2 b^2 c^2 d^3 n,$$

where the third equality is the hypothesis. Hence

$$n\,(y z + x z + x y) \;=\; 5 a^2 b^2 c^2 d^3 n^2 \;=\; 5 \cdot (a b d)\cdot(a c d n)\cdot(b c d n) \;=\; 5 x y z ,$$

which is the equation in [[solvable]].

## 44 residue classes of solvable integers [classes] - verified (Lean)

Let $(M, r)$ be one of the following 44 pairs of integers:

$$(2,0),\ (3,0),\ (5,0),\ (7,0),\ (13,0),\ (17,0),\ (4,3),\ (5,2),\ (5,3),\ (5,4),\ (9,4),\ (9,7),\ (14,9),\ (14,11),\ (14,13),\ (15,11),\ (34,27),\ (34,29),\ (34,33),\ (35,26),\ (35,31),\ (39,19),\ (39,31),\ (39,34),\ (39,37),\ (65,36),\ (65,51),\ (65,56),\ (85,66),\ (85,76),\ (119,99),\ (119,113),\ (130,41),\ (130,61),\ (130,81),\ (130,111),\ (170,111),\ (170,121),\ (255,91),\ (255,241),\ (510,211),\ (510,481),\ (1190,421),\ (1190,701).$$

Then every integer $n \ge 2$ with $n \equiv r \pmod M$ is solvable in the sense of [[solvable]].

**Proof.** **The 6 pairs $(p, 0)$.** Let $n \ge 2$ with $n \equiv 0 \pmod p$, so $n = pk$ with an integer
$k \ge 1$. The table gives positive integers $x_0, y_0, z_0$ with
$5 x_0 y_0 z_0 = p\,(y_0 z_0 + x_0 z_0 + x_0 y_0)$. Put $(x, y, z) = (x_0 k, y_0 k, z_0 k)$; these are positive, and
$5xyz = 5x_0y_0z_0k^3 = pk\cdot(y_0z_0 + x_0z_0 + x_0y_0)k^2 = n\,(yz + xz + xy)$. So $n$ is solvable.

| $p$ | $x_0$ | $y_0$ | $z_0$ |
|---|---|---|---|
| 2 | 1 | 1 | 2 |
| 3 | 1 | 2 | 6 |
| 5 | 2 | 3 | 6 |
| 7 | 2 | 5 | 70 |
| 13 | 3 | 20 | 780 |
| 17 | 4 | 23 | 1564 |

**The other 38 pairs.** Let $n \ge 2$ with $n \equiv r \pmod M$. In every row $0 < r < M$, so
$n = Mk + r$ with an integer $k \ge 0$ (namely $k = \lfloor n/M \rfloor$). The row gives four polynomials
$a, b, c, d$ in $k$ with non-negative integer coefficients, so their values at $k$ are natural numbers; the
constant term of $b$ is positive in every row, so $b \ge 1$; and $n \ge 1$. In a row of type I the identity
$$c + (Mk + r)(a + b) = 5abcd$$
holds as an identity of polynomials in $k$, and $n$ is solvable by [[type-one]]. In a row of type II the
identity
$$(Mk + r)\,c + a + b = 5abcd$$
holds as an identity of polynomials in $k$, and $n$ is solvable by [[type-two]]. Each identity is between
polynomials of degree at most 4 in $k$ and is verified by expanding both sides; `python3 code/check_table.py`
reads this table and does that expansion in exact integer arithmetic for every row (it also checks the
table of the pairs $(p, 0)$, that $0 < r < M$, that all coefficients are non-negative integers and that
the constant term of $b$ is positive).

| $M$ | $r$ | type | $a$ | $b$ | $c$ | $d$ |
|---|---|---|---|---|---|---|
| 4 | 3 | II | $k+1$ | $1$ | $1$ | $1$ |
| 5 | 2 | I | $1$ | $1$ | $1$ | $2k+1$ |
| 5 | 3 | I | $3k+2$ | $1$ | $k+1$ | $1$ |
| 5 | 4 | I | $1$ | $1$ | $2$ | $k+1$ |
| 9 | 4 | II | $2k+1$ | $1$ | $2$ | $1$ |
| 9 | 7 | II | $k+1$ | $2$ | $1$ | $1$ |
| 14 | 9 | II | $3k+2$ | $1$ | $3$ | $1$ |
| 14 | 11 | II | $k+1$ | $3$ | $1$ | $1$ |
| 14 | 13 | II | $k+1$ | $1$ | $1$ | $3$ |
| 15 | 11 | I | $1$ | $3$ | $1$ | $4k+3$ |
| 34 | 27 | II | $k+1$ | $7$ | $1$ | $1$ |
| 34 | 29 | II | $7k+6$ | $1$ | $7$ | $1$ |
| 34 | 33 | II | $k+1$ | $1$ | $1$ | $7$ |
| 35 | 26 | I | $1$ | $7$ | $2$ | $4k+3$ |
| 35 | 31 | I | $9k+8$ | $1$ | $k+1$ | $7$ |
| 39 | 19 | II | $2k+1$ | $1$ | $2$ | $4$ |
| 39 | 31 | II | $k+1$ | $8$ | $1$ | $1$ |
| 39 | 34 | II | $8k+7$ | $1$ | $8$ | $1$ |
| 39 | 37 | II | $k+1$ | $2$ | $1$ | $4$ |
| 65 | 36 | I | $9k+5$ | $13$ | $k+2$ | $1$ |
| 65 | 51 | I | $1$ | $13$ | $1$ | $14k+11$ |
| 65 | 56 | I | $94k+81$ | $13$ | $k+1$ | $1$ |
| 85 | 66 | I | $1$ | $17$ | $2$ | $9k+7$ |
| 85 | 76 | II | $1$ | $17$ | $2$ | $k+1$ |
| 119 | 99 | II | $6k+5$ | $1$ | $6$ | $4$ |
| 119 | 113 | II | $k+1$ | $6$ | $1$ | $4$ |
| 130 | 41 | I | $19k+6$ | $13$ | $k+1$ | $2$ |
| 130 | 61 | I | $49k+23$ | $26$ | $k+1$ | $1$ |
| 130 | 81 | I | $69k+43$ | $26$ | $k+1$ | $1$ |
| 130 | 111 | I | $89k+76$ | $13$ | $k+1$ | $2$ |
| 170 | 111 | I | $49k+32$ | $17$ | $k+1$ | $2$ |
| 170 | 121 | I | $59k+42$ | $17$ | $k+1$ | $2$ |
| 255 | 91 | I | $14k+5$ | $51$ | $k+4$ | $1$ |
| 255 | 241 | I | $929k+878$ | $51$ | $k+1$ | $1$ |
| 510 | 211 | I | $29k+12$ | $17$ | $k+1$ | $6$ |
| 510 | 481 | I | $299k+282$ | $17$ | $k+1$ | $6$ |
| 1190 | 421 | I | $1190k^2+876k+161$ | $34k+13$ | $1$ | $7$ |
| 1190 | 701 | I | $1190k^2+1436k+433$ | $34k+21$ | $1$ | $7$ |

## The 44 classes contain every residue modulo 278460 except 1 [cover] - verified (re-run)

Let $\mathcal C$ be the set of the 44 pairs $(M, r)$ listed in the statement of [[classes]]. Then:

1. every modulus $M$ occurring in $\mathcal C$ divides $278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, and
   the least common multiple of these moduli is $278460$;
2. for every integer $t$ with $0 \le t < 278460$ and $t \ne 1$ there is a pair $(M, r) \in \mathcal C$ with
   $t \equiv r \pmod M$;
3. there is no pair $(M, r) \in \mathcal C$ with $1 \equiv r \pmod M$.

**Proof.** (none)

## Every n not congruent to 1 modulo 278460 is solvable [main] - reviewed

Every integer $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$ is solvable in the sense of [[solvable]]: there are
positive integers $x, y, z$ with $\dfrac5n = \dfrac1x + \dfrac1y + \dfrac1z$. Here
$278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$.

More precisely, in the form the problem asks for: for each of the 44 pairs $(M, r)$ listed in [[classes]],
every $n \ge 2$ with $n \equiv r \pmod M$ is solvable, and these 44 residue classes together contain every
integer that is not congruent to $1$ modulo $278460$.

**Proof.** Let $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$, and let $t$ be the remainder of $n$ modulo $278460$, so
$0 \le t < 278460$ and $t \ne 1$. By part 2 of [[cover]] there is a pair $(M, r)$ among the 44 pairs of
[[classes]] with $t \equiv r \pmod M$. By part 1 of [[cover]], $M$ divides $278460$, so $n \equiv t \pmod M$ and
hence $n \equiv r \pmod M$. By [[classes]], $n$ is solvable. The same argument, read for an arbitrary integer
$n \not\equiv 1 \pmod{278460}$, shows that $n$ lies in one of the 44 classes, which is the second paragraph of
the statement.

