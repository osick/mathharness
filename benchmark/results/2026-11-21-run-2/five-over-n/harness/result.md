# What the harness presents as proved

Every statement that `mh status` shows as reviewed or verified, in the order of the argument.

## Every n not congruent to 1 modulo 60 is solvable [classes-mod-60] - verified (Lean)

Every integer $n \ge 2$ with $n \not\equiv 1 \pmod{60}$ is solvable in the sense of [[solvable]].

**Proof.** Since $n \ge 1$, by [[solvable]] it is enough to give positive integers $x, y, z$ with
$\frac5n = \frac1x + \frac1y + \frac1z$. We first list nine identities; in each of them $k$ is an integer, all
denominators are positive, and the identity is checked by adding the fractions.

1. $n = 2k$, $k \ge 1$: $\frac1k + \frac1k + \frac1{2k} = \frac{2 + 2 + 1}{2k} = \frac5n$.
2. $n = 3k$, $k \ge 1$: $\frac1k + \frac1{3k} + \frac1{3k} = \frac{3 + 1 + 1}{3k} = \frac5n$.
3. $n = 5k$, $k \ge 1$: $\frac1{2k} + \frac1{3k} + \frac1{6k} = \frac{3 + 2 + 1}{6k} = \frac1k = \frac5n$.
4. $n = 5k + 3$, $k \ge 0$, $a = k + 1$, so $5a = n + 2$:
   $\frac1a + \frac1{na} + \frac1{na} = \frac{n + 2}{na} = \frac{5a}{na} = \frac5n$.
5. $n = 5k + 4$, $k \ge 0$, $a = k + 1$, so $5a = n + 1$:
   $\frac1{2a} + \frac1{2a} + \frac1{na} = \frac1a + \frac1{na} = \frac{n + 1}{na} = \frac{5a}{na} = \frac5n$.
6. $n = 4k + 3$, $k \ge 0$, $a = k + 1$, so $4a = n + 1$:
   $\frac1a + \frac1{na} + \frac1n = \frac{n + 1 + a}{na} = \frac{4a + a}{na} = \frac5n$.
7. $n = 15k + 2$, $k \ge 0$, $a = 3k + 1$, $s = 5k + 1$, so $5a = n + 3$ and $3s = n + 1$:
   $\frac1a + \frac1{sna} + \frac1{sa} = \frac1a + \frac{1 + n}{sna} = \frac1a + \frac{3s}{sna}
   = \frac{n + 3}{na} = \frac{5a}{na} = \frac5n$.
8. $n = 15k + 7$, $k \ge 0$, $a = 3k + 2$, $s = k + 1$, so $5a = n + 3$ and $3s = a + 1$:
   $\frac1a + \frac1{sna} + \frac1{sn} = \frac1a + \frac{1 + a}{sna} = \frac1a + \frac{3s}{sna}
   = \frac{n + 3}{na} = \frac{5a}{na} = \frac5n$.
9. $n = 15k + 11$, $k \ge 0$, $b = k + 1$, so $15b = n + 4$:
   $\frac1{3b} + \frac1{3nb} + \frac1{nb} = \frac{n + 1 + 3}{3nb} = \frac{15b}{3nb} = \frac5n$.

Now let $n \ge 2$ with $n \not\equiv 1 \pmod{60}$. We distinguish the residue of $n$ modulo 5.

- $n \equiv 0 \pmod 5$: $n = 5k$ with $k \ge 1$, identity 3.
- $n \equiv 3 \pmod 5$: identity 4. $\;n \equiv 4 \pmod 5$: identity 5.
- $n \equiv 2 \pmod 5$. If $3 \mid n$, then $n = 3k$ with $k \ge 1$ and identity 2 applies. If
  $n \equiv 1 \pmod 3$, then $n \equiv 7 \pmod{15}$ and identity 8 applies. If $n \equiv 2 \pmod 3$, then
  $n \equiv 2 \pmod{15}$ and identity 7 applies.
- $n \equiv 1 \pmod 5$. If $3 \mid n$, identity 2 applies. If $n \equiv 2 \pmod 3$, then
  $n \equiv 11 \pmod{15}$ and identity 9 applies. Otherwise $n \equiv 1 \pmod 3$, so $n \equiv 1 \pmod{15}$.
  If also $n \equiv 1 \pmod 4$, then $n \equiv 1 \pmod{60}$ because 4 and 15 are coprime, which is excluded.
  So $n$ is even, and identity 1 applies with $k = n/2 \ge 1$, or $n \equiv 3 \pmod 4$, and identity 6 applies.

## The divisor identity [divisor-identity] - verified (Lean)

Let $n, d_1, d_2$ be non-negative integers and $a, s, e_1, e_2$ positive integers with

$$d_1 e_1 = n a, \qquad d_2 e_2 = n a, \qquad d_1 + d_2 + n s = 5 a s .$$

Then $n$ is solvable in the sense of [[solvable]], with $x = a$, $y = s e_1$, $z = s e_2$.

**Proof.** The numbers $x = a$, $y = s e_1$, $z = s e_2$ are positive, because $a, s, e_1, e_2$ are. We have to show
$5xyz = n(yz + xz + xy)$, that is

$$5 a s^2 e_1 e_2 = n\,(s^2 e_1 e_2 + a s e_2 + a s e_1).$$

By the first two hypotheses $n a e_2 = d_1 e_1 e_2$ and $n a e_1 = d_2 e_2 e_1$. Hence the right-hand side is

$$s\,(n s\, e_1 e_2 + n a e_2 + n a e_1) = s\,(n s\, e_1 e_2 + d_1 e_1 e_2 + d_2 e_1 e_2)
  = s\, e_1 e_2\,(n s + d_1 + d_2),$$

and by the third hypothesis this equals $s\, e_1 e_2 \cdot 5 a s = 5 a s^2 e_1 e_2$, the left-hand side.

## Solutions of type one [type-one] - verified (Lean)

Let $n, c_1, c_2, q, s$ be positive integers and $t$ a non-negative integer with

$$c_1 t = c_2 + s, \qquad n t + 1 = 5 c_2 q s .$$

Then $n$ is solvable in the sense of [[solvable]].

**Proof.** Apply [[divisor-identity]] with $a = c_1 c_2 q$, the same $s$, and

$$d_1 = c_1,\quad e_1 = n c_2 q, \qquad d_2 = c_2 n,\quad e_2 = c_1 q .$$

The numbers $a, s, e_1, e_2$ are positive because $n, c_1, c_2, q, s$ are. The first two hypotheses of the
divisor identity hold: $d_1 e_1 = c_1 n c_2 q = n a$ and $d_2 e_2 = c_2 n c_1 q = n a$. For the third, the two
hypotheses here give

$$d_1 + d_2 + n s = c_1 + n (c_2 + s) = c_1 + n c_1 t = c_1 (n t + 1) = c_1 \cdot 5 c_2 q s = 5 a s .$$

## Solutions of type two [type-two] - verified (Lean)

Let $n, c_1, c_2, q, s$ be positive integers with

$$n s + c_1 + c_2 = 5 c_1 c_2 q s .$$

Then $n$ is solvable in the sense of [[solvable]].

**Proof.** Apply [[divisor-identity]] with $a = c_1 c_2 q$, the same $s$, and

$$d_1 = c_1,\quad e_1 = n c_2 q, \qquad d_2 = c_2,\quad e_2 = n c_1 q .$$

The numbers $a, s, e_1, e_2$ are positive because $n, c_1, c_2, q, s$ are. The first two hypotheses of the
divisor identity hold: $d_1 e_1 = c_1 n c_2 q = n a$ and $d_2 e_2 = c_2 n c_1 q = n a$. The third,
$d_1 + d_2 + n s = 5 a s$, is the hypothesis $n s + c_1 + c_2 = 5 c_1 c_2 q s$ with the terms reordered.

## Every n not congruent to 1 modulo 278460 is solvable [covered-classes] - verified (Lean)

Every integer $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$ is solvable in the sense of [[solvable]]. Here
$278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$.

**Proof.** Let $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$.

**Step 1: a modulus at which $n$ is not 1.** If $n \not\equiv 1 \pmod{60}$, then $n$ is solvable by
[[classes-mod-60]]. So let $n \equiv 1 \pmod{60}$; then $n \equiv 1$ modulo each of $2$, $3$, $4$, $5$. The
least common multiple of $60, 7, 13, 17, 9$ is $2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17 = 278460$. If
$n - 1$ were divisible by each of $7, 13, 17, 9$, it would, being divisible by $60$ as well, be divisible by
$278460$, which is excluded. So there is a $p$ in the list $7, 13, 17, 9$ with $n \not\equiv 1 \pmod p$. Let
$p$ be the first one in this order, so that $n \equiv 1$ modulo every earlier member of the list, and let $a$
be the residue of $n$ modulo $p$; thus $a \ne 1$.

**Step 2: $a = 0$ and $p \in \{7, 13, 17\}$.** Then $n = pk$ with an integer $k \ge 1$, and

$$\frac1{2k} + \frac1{5k} + \frac1{70k} = \frac{35 + 14 + 1}{70k} = \frac5{7k}, \qquad
\frac1{3k} + \frac1{20k} + \frac1{780k} = \frac{260 + 39 + 1}{780k} = \frac5{13k},$$

$$\frac1{4k} + \frac1{23k} + \frac1{1564k} = \frac{391 + 68 + 1}{1564k} = \frac{460}{1564k} = \frac5{17k}$$

(note $1564 = 4 \cdot 17 \cdot 23$ and $460 \cdot 17 = 5 \cdot 1564$). Since $n \ge 1$, by [[solvable]] this
shows that $n$ is solvable.

**Step 3: the remaining residues.** For $p \in \{7, 13, 17\}$ there remain $a \in \{2, \dots, p - 1\}$. For
$p = 9$ we have $n \equiv 1 \pmod 3$, so $a \in \{1, 4, 7\}$, and there remain $a \in \{4, 7\}$. In each case
the tables below have a row for $p$ and $a$. It names a modulus $W$ and a residue $\rho$ with $0 \le \rho < W$,
and one checks for each row:

- $W = g p$ with $g$ coprime to $p$; $g$ divides $60$ if $p \in \{7, 13\}$, $g$ divides $420 = 60 \cdot 7$ if
  $p = 17$, and $g = 1$ if $p = 9$. By the choice of $p$ therefore $n \equiv 1 \pmod g$.
- $\rho \equiv 1 \pmod g$ and $\rho \equiv a \pmod p$.

So $n \equiv \rho$ modulo $g$ and modulo $p$, hence modulo $W = gp$ because $g$ and $p$ are coprime. As
$0 \le \rho < W$ and $n \ge 0$, we get $n = Wk + \rho$ with an integer $k \ge 0$. The row then gives
$c_1, c_2, q, s$ and, for type one, $t$ as polynomials in $k$. Their coefficients are non-negative integers,
and the constant terms of $c_1, c_2, q, s$ are positive; so for $k \ge 0$ the numbers $c_1, c_2, q, s$ are
positive integers and $t$ is a non-negative integer. Also $n \ge 2$ is positive.

- In a row of type one, $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ hold as identities between polynomials in
  $k$ after substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-one]].
- In a row of type two, $n s + c_1 + c_2 = 5 c_1 c_2 q s$ holds as an identity between polynomials in $k$ after
  substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-two]].

Each identity is checked by expanding both sides and comparing coefficients. For example, in the row $p = 7$,
$a = 2$: $n = 14k + 9$, and $ns + c_1 + c_2 = 3(14k + 9) + 1 + (3k + 2) = 45k + 30 = 5 \cdot 1 \cdot (3k + 2)
\cdot 1 \cdot 3$. In the row $p = 13$, $a = 10$: $n = 65k + 36$, $c_1 t = 9(k + 2) = 9k + 18 = 13 + (9k + 5)
= c_2 + s$ and $nt + 1 = 9(65k + 36) + 1 = 585k + 325 = 5 \cdot 13 \cdot 1 \cdot (9k + 5)$. In the two rows
with $W = 1190$ the polynomials $t$ and $s$ are quadratic and the second identity has degree 3; for
$p = 17$, $a = 13$: $c_1 t - c_2 = 1190k^2 + 910k + 174 - 34k - 13 = 1190k^2 + 876k + 161 = s$, and
$nt + 1 = (1190k + 421)(1190k^2 + 910k + 174) + 1 = 1416100k^3 + 1583890k^2 + 590170k + 73255
= 35\,(34k + 13)(1190k^2 + 876k + 161) = 5 c_2 q s$.

**Residues modulo 7** ($g$ divides 60).

| $a$ | $W$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|
| 2 | 14 | 9 | two | $1$ | $3k + 2$ | $1$ |  | $3$ |
| 3 | 35 | 31 | one | $k + 1$ | $1$ | $7$ | $9$ | $9k + 8$ |
| 4 | 14 | 11 | two | $3$ | $k + 1$ | $1$ |  | $1$ |
| 5 | 35 | 26 | one | $k + 1$ | $1$ | $7$ | $4$ | $4k + 3$ |
| 6 | 14 | 13 | two | $1$ | $k + 1$ | $3$ |  | $1$ |

**Residues modulo 13** ($g$ divides 60).

| $a$ | $W$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|
| 2 | 130 | 41 | one | $k + 1$ | $13$ | $2$ | $19$ | $19k + 6$ |
| 3 | 130 | 81 | one | $k + 1$ | $26$ | $1$ | $69$ | $69k + 43$ |
| 4 | 65 | 56 | one | $k + 1$ | $13$ | $1$ | $94$ | $94k + 81$ |
| 5 | 39 | 31 | two | $8$ | $k + 1$ | $1$ |  | $1$ |
| 6 | 39 | 19 | two | $1$ | $2k + 1$ | $4$ |  | $2$ |
| 7 | 130 | 111 | one | $k + 1$ | $13$ | $2$ | $89$ | $89k + 76$ |
| 8 | 39 | 34 | two | $1$ | $8k + 7$ | $1$ |  | $8$ |
| 9 | 130 | 61 | one | $k + 1$ | $26$ | $1$ | $49$ | $49k + 23$ |
| 10 | 65 | 36 | one | $k + 2$ | $13$ | $1$ | $9$ | $9k + 5$ |
| 11 | 39 | 37 | two | $2$ | $k + 1$ | $4$ |  | $1$ |
| 12 | 65 | 51 | one | $1$ | $1$ | $14k + 11$ | $14$ | $13$ |

**Residues modulo 17** ($g$ divides 420; here $n \equiv 1 \pmod 7$ is used in the rows with $W = 1190$ and
$W = 119$).

| $a$ | $W$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|
| 2 | 170 | 121 | one | $k + 1$ | $17$ | $2$ | $59$ | $59k + 42$ |
| 3 | 255 | 241 | one | $k + 1$ | $51$ | $1$ | $929$ | $929k + 878$ |
| 4 | 1190 | 701 | one | $1$ | $34k + 21$ | $7$ | $1190k^2 + 1470k + 454$ | $1190k^2 + 1436k + 433$ |
| 5 | 510 | 481 | one | $k + 1$ | $17$ | $6$ | $299$ | $299k + 282$ |
| 6 | 255 | 91 | one | $k + 4$ | $51$ | $1$ | $14$ | $14k + 5$ |
| 7 | 510 | 211 | one | $k + 1$ | $17$ | $6$ | $29$ | $29k + 12$ |
| 8 | 85 | 76 | two | $1$ | $17$ | $k + 1$ |  | $2$ |
| 9 | 170 | 111 | one | $k + 1$ | $17$ | $2$ | $49$ | $49k + 32$ |
| 10 | 34 | 27 | two | $7$ | $k + 1$ | $1$ |  | $1$ |
| 11 | 119 | 113 | two | $6$ | $k + 1$ | $4$ |  | $1$ |
| 12 | 34 | 29 | two | $1$ | $7k + 6$ | $1$ |  | $7$ |
| 13 | 1190 | 421 | one | $1$ | $34k + 13$ | $7$ | $1190k^2 + 910k + 174$ | $1190k^2 + 876k + 161$ |
| 14 | 119 | 99 | two | $1$ | $6k + 5$ | $4$ |  | $6$ |
| 15 | 85 | 66 | one | $2$ | $1$ | $9k + 7$ | $9$ | $17$ |
| 16 | 34 | 33 | two | $1$ | $k + 1$ | $7$ |  | $1$ |

**Residues modulo 9** ($g = 1$).

| $a$ | $W$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|
| 4 | 9 | 4 | two | $1$ | $2k + 1$ | $1$ |  | $2$ |
| 7 | 9 | 7 | two | $2$ | $k + 1$ | $1$ |  | $1$ |

## No polynomial identity covers a residue class that contains 1 [identity-obstruction] - reviewed

Let $W \ge 1$ and $\rho$ be integers and $n = Wk + \rho \in \mathbb{Q}[k]$. A *polynomial identity for the
class of $\rho$ modulo $W$* consists of polynomials $x, y, z \in \mathbb{Q}[k]$ that take positive integer
values at all sufficiently large integers $k$ and satisfy

$$5xyz = n\,(yz + xz + xy) \quad\text{in } \mathbb{Q}[k];$$

for large $k$ it says $\dfrac{5}{Wk + \rho} = \dfrac1{x(k)} + \dfrac1{y(k)} + \dfrac1{z(k)}$.

**(a)** If $x, y, z$ is a polynomial identity for the class of $\rho$ modulo $W$, then for *every* integer
$k$ with $n(k) \ge 1$ the numbers $x(k)$, $y(k)$, $z(k)$ are positive integers. Hence every integer
$m \ge 1$ with $m \equiv \rho \pmod W$ is solvable in the sense of [[solvable]].

**(b)** If there is a polynomial identity for the class of $\rho$ modulo $W$, then
$\rho \not\equiv 1 \pmod W$.

**(c)** Let $M \ge 1$ be an integer and let polynomial identities for finitely many classes $\rho_i$ modulo
$W_i$ ($i = 1, \dots, r$) be given. Let $N$ be the least common multiple of $M, W_1, \dots, W_r$. Then no
integer that is $1$ modulo $N$ lies in any of the classes $\rho_i$ modulo $W_i$. In particular, for no $M$ is
every sufficiently large integer $m \equiv 1 \pmod M$ contained in one of finitely many classes that have
polynomial identities.

**Proof.** **(a)** Let $x, y, z$ be a polynomial identity for the class of $\rho$ modulo $W$.

*Step 1: each of $x, y, z$ is positive at all sufficiently large real numbers.* Let $f$ be one of them. It is
not the zero polynomial, and its leading coefficient is positive, because a polynomial with negative leading
coefficient is negative at all large integers. A non-zero polynomial with positive leading coefficient is
positive at all sufficiently large real numbers.

*Step 2: $x(\kappa), y(\kappa), z(\kappa) > 0$ for every real number $\kappa$ with $n(\kappa) > 0$.* The
polynomial $xyz$ is not zero. If it has no real root, then each of $x, y, z$ has no real root, so by the
intermediate value theorem it has the same sign at all real numbers, and by Step 1 this sign is positive; then
the claim holds. Otherwise let $\kappa^*$ be the largest real root of $xyz$. None of $x, y, z$ has a root in
the interval $(\kappa^*, \infty)$, so by the intermediate value theorem and Step 1

$$x(\kappa) > 0,\quad y(\kappa) > 0,\quad z(\kappa) > 0 \qquad\text{for all real } \kappa > \kappa^*. \tag{1}$$

We show $n(\kappa^*) \le 0$. Suppose $n(\kappa^*) > 0$. One of $x, y, z$ vanishes at $\kappa^*$; let $f$ be
one that does, and $g, h$ the other two. Let $\kappa > \kappa^*$ be real. Since $W > 0$, we have
$n(\kappa) > n(\kappa^*) > 0$. Dividing the identity $5xyz = n(yz + xz + xy)$, evaluated at $\kappa$, by the
number $n(\kappa)\,x(\kappa)\,y(\kappa)\,z(\kappa)$, which is positive by (1), gives

$$\frac{5}{n(\kappa)} = \frac1{f(\kappa)} + \frac1{g(\kappa)} + \frac1{h(\kappa)} > \frac1{f(\kappa)},$$

because $g(\kappa), h(\kappa) > 0$. As $f(\kappa) > 0$ and $n(\kappa) > n(\kappa^*) > 0$, this gives
$f(\kappa) > n(\kappa)/5 > n(\kappa^*)/5$ for all real $\kappa > \kappa^*$. Letting $\kappa$ tend to
$\kappa^*$ from above, the continuity of $f$ gives $f(\kappa^*) \ge n(\kappa^*)/5 > 0$. This contradicts
$f(\kappa^*) = 0$. So $n(\kappa^*) \le 0$.

Now let $\kappa$ be real with $n(\kappa) > 0$. Then $n(\kappa) > n(\kappa^*)$, so $\kappa > \kappa^*$ because
$W > 0$, and (1) gives the claim.

*Step 3: $x, y, z$ take integer values at all integers.* More generally, a polynomial $f \in \mathbb{Q}[k]$
with $f(k) \in \mathbb{Z}$ for all integers $k \ge K$ has $f(k) \in \mathbb{Z}$ for all integers $k$. We show
this by induction on the degree of $f$. A constant $f$ (including the zero polynomial) equals
$f(K) \in \mathbb{Z}$. If $\deg f \ge 1$, then $\Delta f(k) := f(k + 1) - f(k)$ is a polynomial of smaller
degree with integer values at all integers $k \ge K$, hence by induction at all integers; and for an integer
$k < K$ we have $f(k) = f(K) - \sum_{j = k}^{K - 1} \Delta f(j) \in \mathbb{Z}$.

*Conclusion.* Let $k_1$ be an integer with $\nu := n(k_1) \ge 1$. By Step 2 (with $\kappa = k_1$) and Step 3
the numbers $x(k_1), y(k_1), z(k_1)$ are positive integers. Evaluating the identity
$5xyz = n(yz + xz + xy)$ at $k_1$ shows that $\nu$ is solvable in the sense of [[solvable]], with these three
numbers. Finally, an integer $m \ge 1$ with $m \equiv \rho \pmod W$ is $n(k_1)$ for the integer
$k_1 = (m - \rho)/W$.

**(b)** Suppose there is a polynomial identity for the class of $\rho$ modulo $W$ and
$\rho \equiv 1 \pmod W$. By (a) with $m = 1$, the integer $1$ is solvable: there are positive integers
$X, Y, Z$ with $5XYZ = YZ + XZ + XY$. But $X, Y, Z \ge 1$ gives $YZ \le XYZ$, $XZ \le XYZ$ and $XY \le XYZ$,
so $YZ + XZ + XY \le 3XYZ < 5XYZ$. This is a contradiction.

**(c)** Let $m$ be an integer with $m \equiv 1 \pmod N$ and suppose $m \equiv \rho_i \pmod{W_i}$ for some
$i$. Since $W_i$ divides $N$, also $m \equiv 1 \pmod{W_i}$, so $\rho_i \equiv 1 \pmod{W_i}$. This contradicts
(b) for the identity given for the class of $\rho_i$ modulo $W_i$. For the last sentence: the integers that
are $1$ modulo $N$ are $1$ modulo $M$, there are arbitrarily large ones, and none of them lies in one of the
classes.

## In a polynomial identity of type one or two the parameters are positive wherever n is positive [identity-positivity] - reviewed

Let $W > 0$ and $\rho$ be rational numbers and $n = Wk + \rho \in \mathbb{Q}[k]$. Call a polynomial in
$\mathbb{Q}[k]$ *eventually positive* if it is not the zero polynomial and its leading coefficient is positive
(so a constant is eventually positive exactly if it is a positive number).

**Type two.** Let $c_1, c_2, q, s \in \mathbb{Q}[k]$ be eventually positive with

$$n s + c_1 + c_2 = 5 c_1 c_2 q s \quad\text{in } \mathbb{Q}[k].$$

Then $c_1(\kappa)$, $c_2(\kappa)$, $q(\kappa)$, $s(\kappa)$ are positive for every real number $\kappa$ with
$n(\kappa) > 0$.

**Type one.** Let $c_1, c_2, q, s \in \mathbb{Q}[k]$ be eventually positive and let $t \in \mathbb{Q}[k]$ with

$$c_1 t = c_2 + s, \qquad n t + 1 = 5 c_2 q s \quad\text{in } \mathbb{Q}[k].$$

Then $c_1(\kappa)$, $c_2(\kappa)$, $q(\kappa)$, $s(\kappa)$, $t(\kappa)$ are positive for every real number
$\kappa$ with $n(\kappa) > 0$.

The equations are the hypotheses of [[type-two]] and [[type-one]], read as identities between polynomials in
$k$.

**Proof.** We write $\deg f$ for the degree and $\operatorname{lc} f$ for the leading coefficient of a non-zero
polynomial $f$, and use three facts about eventually positive polynomials $f, g$.

- (F1) $fg$ and $f + g$ are eventually positive, and $\deg(f + g) = \max(\deg f, \deg g)$: the leading
  coefficients are positive, so they cannot cancel.
- (F2) If $f = g h$ with a polynomial $h$, then $h$ is eventually positive, because $h \ne 0$ and
  $\operatorname{lc} f = \operatorname{lc} g \cdot \operatorname{lc} h$.
- (F3) If $\deg f = 0$, then $f$ is a positive constant.

The polynomial $n$ is eventually positive of degree $1$. Fix a real number $\kappa$ with $\nu := n(\kappa) > 0$.
In both parts put

$$e := 5 c_1 c_2 q - n \in \mathbb{Q}[k].$$

### Type two

The hypothesis says $(5 c_1 c_2 q - n)\, s = c_1 + c_2$, that is

$$e\, s = c_1 + c_2. \tag{1}$$

By (F1) the right-hand side is eventually positive of degree $\mu := \max(\deg c_1, \deg c_2)$. So $e \ne 0$
and $\deg e + \deg s = \mu$. Put $\delta := \deg c_1 + \deg c_2 + \deg q = \deg(c_1 c_2 q)$; clearly
$\mu \le \delta$.

*$\delta \ge 2$ is impossible.* Suppose $\delta \ge 2$. Then $\deg e = \delta$, since $\deg n = 1 < \delta$. So
$\delta + \deg s = \mu \le \delta$, which forces $\deg s = 0$ and $\mu = \delta$, that is
$\min(\deg c_1, \deg c_2) + \deg q = 0$. So $q$ and $s$ are constants and one of $c_1, c_2$ is a constant; as
the hypothesis is symmetric in $c_1$ and $c_2$, let $c_1$ be constant, so that $\deg c_2 = \delta \ge 2$. The
hypothesis reads $n s = (5 c_1 q s - 1)\, c_2 - c_1$. The left-hand side has degree $1$, because $s$ is a
non-zero constant. The right-hand side has degree $\delta \ge 2$ if $5 c_1 q s \ne 1$, and is the constant
$-c_1$ if $5 c_1 q s = 1$. This is a contradiction.

*$\delta = 0$ is impossible.* If $\delta = 0$, then $c_1, c_2, q$ are constants, $e$ is a constant minus $n$
and has degree $1$, so $e s$ has degree at least $1$; but $c_1 + c_2$ is a constant. This contradicts (1).

So $\delta = 1$: exactly one of $c_1, c_2, q$ has degree $1$, and the other two are positive constants by
(F3). By the symmetry in $c_1, c_2$ there are two cases.

*Case $\deg q = 1$.* Then $c_1, c_2$ are positive constants and $c_1 + c_2$ is a positive constant. By (1),
$e$ and $s$ are non-zero constants; $s > 0$ by (F3), hence $e = (c_1 + c_2)/s > 0$. From the definition of
$e$ we get $q = (n + e)/(5 c_1 c_2)$, so $q(\kappa) = (\nu + e)/(5 c_1 c_2) > 0$. The other three are positive
constants.

*Case $\deg c_2 = 1$.* Then $c_1, q$ are positive constants, and $\deg e + \deg s = \mu = 1$.

- If $\deg s = 0$, then $s$ is a positive constant and the hypothesis reads $(5 c_1 q s - 1)\, c_2 = n s + c_1$.
  Comparing the coefficients of $k$ gives $(5 c_1 q s - 1) \operatorname{lc} c_2 = W s > 0$, so the constant
  $5 c_1 q s - 1$ is positive. Hence $c_2(\kappa) = (\nu s + c_1)/(5 c_1 q s - 1) > 0$.
- If $\deg s = 1$, then $e$ is a non-zero constant, and comparing leading coefficients in (1) gives
  $e \operatorname{lc} s = \operatorname{lc} c_2$, so $e > 0$. From the definition of $e$ we get
  $c_2 = (n + e)/(5 c_1 q)$, so $c_2(\kappa) = (\nu + e)/(5 c_1 q) > 0$, and then by (1)
  $s(\kappa) = (c_1 + c_2(\kappa))/e > 0$.

In both sub-cases the remaining polynomials among $c_1, c_2, q, s$ are positive constants. This proves the
part on type two.

### Type one

By (F1) $c_2 + s$ is eventually positive, so by (F2) and $c_1 t = c_2 + s$ the polynomial $t$ is eventually
positive. Two consequences of the hypotheses: multiplying $n t + 1 = 5 c_2 q s$ by $c_1$ and using
$c_1 t = c_2 + s$ gives $n (c_2 + s) + c_1 = 5 c_1 c_2 q s$, that is

$$e\, s = n c_2 + c_1; \tag{2}$$

and substituting $s = c_1 t - c_2$ into $n t + 1 = 5 c_2 q s$ gives $n t + 1 = 5 c_1 c_2 q\, t - 5 c_2^2 q$,
that is

$$e\, t = 5 c_2^2 q + 1. \tag{3}$$

The right-hand side of (3) is eventually positive: if $c_2^2 q$ is a constant it is a positive constant plus
$1$, and otherwise its leading coefficient is that of $5 c_2^2 q$. By (F2), applied to (3) with the eventually
positive factor $t$, the polynomial $e$ is eventually positive.

*Degrees.* By (F1) and $c_1 t = c_2 + s$ we have $\deg c_1 + \deg t = \max(\deg c_2, \deg s)$. The polynomial
$n t$ has degree $1 + \deg t \ge 1$, so $\deg(n t + 1) = 1 + \deg t$, and the second hypothesis gives
$1 + \deg t = \deg c_2 + \deg q + \deg s$. Eliminating $\deg t$:

$$\deg c_1 + \deg q + \min(\deg c_2, \deg s) = 1. \tag{4}$$

The two hypotheses are symmetric in $c_2$ and $s$, and so is the claim. So we may assume
$\deg c_2 \le \deg s$. By (4) exactly one of $\deg c_1$, $\deg q$, $\deg c_2$ is $1$ and the other two are $0$.

*Case (i): $\deg c_1 = 1$, and $q$, $c_2$ are positive constants.* Then the right-hand side of (3) is a
positive constant, so $e$ and $t$ are non-zero constants, and both are positive by (F3). From the definition
of $e$, $c_1 = (n + e)/(5 c_2 q)$, so $c_1(\kappa) = (\nu + e)/(5 c_2 q) > 0$. By (2),
$s(\kappa) = (\nu c_2 + c_1(\kappa))/e > 0$. And $c_2, q, t$ are positive constants.

*Case (ii): $\deg q = 1$, and $c_1$, $c_2$ are positive constants.* Then $e = 5 c_1 c_2 q - n$ has degree at
most $1$ and the right-hand side of (3) has degree $1$, so $\deg e + \deg t = 1$.

- If $\deg t = 0$, then $t$ is a positive constant, and $s = c_1 t - c_2$ is a constant, hence a positive
  constant by (F3). The second hypothesis gives $q = (n t + 1)/(5 c_2 s)$, so
  $q(\kappa) = (\nu t + 1)/(5 c_2 s) > 0$. And $c_1, c_2, s, t$ are positive constants.
- If $\deg e = 0$, then $e$ is a positive constant by (F3). From the definition of $e$,
  $q = (n + e)/(5 c_1 c_2)$, so $q(\kappa) = (\nu + e)/(5 c_1 c_2) > 0$. By (3),
  $t(\kappa) = (5 c_2^2 q(\kappa) + 1)/e > 0$, and by (2), $s(\kappa) = (\nu c_2 + c_1)/e > 0$. And $c_1, c_2$
  are positive constants.

*Case (iii): $\deg c_2 = 1$, and $c_1$, $q$ are positive constants.* Then $n c_2 + c_1$ has degree $2$, and
$e = 5 c_1 q\, c_2 - n$ has degree at most $1$.

- If $\deg e = 0$, then $e$ is a positive constant by (F3). From the definition of $e$,
  $c_2 = (n + e)/(5 c_1 q)$, so $c_2(\kappa) = (\nu + e)/(5 c_1 q) > 0$. By (2),
  $s(\kappa) = (\nu c_2(\kappa) + c_1)/e > 0$, and by the first hypothesis
  $t(\kappa) = (c_2(\kappa) + s(\kappa))/c_1 > 0$. And $c_1, q$ are positive constants.
- $\deg e = 1$ is impossible: then $e$ has a rational root $\kappa_0$, and (3) at $\kappa_0$ gives
  $5 q\, c_2(\kappa_0)^2 + 1 = 0$, while $q > 0$ and $c_2(\kappa_0)^2 \ge 0$ make the left-hand side at least
  $1$.

This proves the part on type one.

## A polynomial identity for 5/n with n linear is of type one or of type two, or all three denominators are multiples of n [identity-types] - reviewed

Let $W > 0$ and $\rho$ be rational numbers and $n = Wk + \rho \in \mathbb{Q}[k]$. Call a polynomial in
$\mathbb{Q}[k]$ *eventually positive* if it is not the zero polynomial and its leading coefficient is
positive. Let $x, y, z \in \mathbb{Q}[k]$ be eventually positive with

$$5xyz = n\,(yz + xz + xy) \quad\text{in } \mathbb{Q}[k].$$

Then, after renaming $x, y, z$ if necessary, one of the following holds.

- **(0)** There are positive rational numbers $\lambda_1, \lambda_2, \lambda_3$ with
  $\frac1{\lambda_1} + \frac1{\lambda_2} + \frac1{\lambda_3} = 5$ and
  $x = \lambda_1 n$, $y = \lambda_2 n$, $z = \lambda_3 n$.
- **(I)** There are eventually positive $c_1, c_2, q, s, t \in \mathbb{Q}[k]$ with
  $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ (the equations of [[type-one]]) and
  $x = c_1 c_2 q$, $y = c_1 q s$, $z = n\, c_2 q s$.
- **(II)** There are eventually positive $c_1, c_2, q, s \in \mathbb{Q}[k]$ with
  $n s + c_1 + c_2 = 5 c_1 c_2 q s$ (the equation of [[type-two]]) and
  $x = c_1 c_2 q$, $y = n\, c_1 q s$, $z = n\, c_2 q s$.

**Proof.** The ring $\mathbb{Q}[k]$ is a principal ideal domain, so greatest common divisors exist, every irreducible
polynomial is prime, and if $u$ divides $vw$ and $\gcd(u, v) = 1$ then $u$ divides $w$. The polynomial $n$ has
degree $1$, so it is irreducible. We use three facts about eventually positive polynomials $f, g$: (F1) $fg$
and $f + g$ are eventually positive and $\deg(f + g) = \max(\deg f, \deg g)$, because positive leading
coefficients cannot cancel; (F2) if $f = gh$ with a polynomial $h$, then $h$ is eventually positive, because
$h \ne 0$ and the leading coefficient of $f$ is the product of those of $g$ and $h$; (F3) if $\deg f = 0$,
then $f$ is a positive constant. Note that $n$ is eventually positive.

**Step 1: $n$ divides each of $x, y, z$.** Write $x = n x_1$, $y = n y_1$, $z = n z_1$; by (F2) $x_1, y_1, z_1$
are eventually positive. Dividing the hypothesis by $n^3$ gives

$$5 x_1 y_1 z_1 = y_1 z_1 + x_1 z_1 + x_1 y_1.$$

Rename so that $\deg x_1 \le \deg y_1 \le \deg z_1$. The left-hand side has degree
$\deg x_1 + \deg y_1 + \deg z_1$, and by (F1) the right-hand side has degree $\deg y_1 + \deg z_1$. So
$\deg x_1 = 0$, and $x_1 = \lambda_1$ is a positive constant by (F3). The equation becomes
$(5\lambda_1 - 1)\, y_1 z_1 = \lambda_1 (y_1 + z_1)$. The right-hand side is not zero and has degree
$\deg z_1$ by (F1); so $5 \lambda_1 - 1 \ne 0$, the left-hand side has degree $\deg y_1 + \deg z_1$, and
$\deg y_1 = 0$. So $y_1 = \lambda_2$ is a positive constant, and the equation becomes
$(5 \lambda_1 \lambda_2 - \lambda_1 - \lambda_2)\, z_1 = \lambda_1 \lambda_2$. The right-hand side is a
non-zero constant, so $z_1$ is a constant $\lambda_3$, positive by (F3). Dividing
$5 \lambda_1 \lambda_2 \lambda_3 = \lambda_2 \lambda_3 + \lambda_1 \lambda_3 + \lambda_1 \lambda_2$ by
$\lambda_1 \lambda_2 \lambda_3$ gives $5 = \frac1{\lambda_1} + \frac1{\lambda_2} + \frac1{\lambda_3}$. This is
case (0).

**Step 2: $n$ does not divide all of $x, y, z$.** Rename so that $n \nmid x$, and put

$$a := x, \qquad e := 5a - n.$$

The hypothesis $5ayz = n(yz + ay + az)$ reads

$$e\, y z = n a\, (y + z). \tag{1}$$

The right-hand side is eventually positive by (F1), so by (F2) (with the eventually positive factor $yz$)
$e$ is eventually positive.

*$e$ is coprime to $na$.* If the irreducible $n$ divided $e = 5a - n$, it would divide $5a$, hence $a$; so
$\gcd(e, n) = 1$. And $\gcd(e, a) = \gcd(5a - n, a) = \gcd(n, a) = 1$, because $n$ is irreducible and
$n \nmid a$. Hence

$$\gcd(e, na) = 1. \tag{2}$$

*Splitting off the common factor of $y$ and $z$.* Let $g$ be the monic greatest common divisor of $y$ and
$z$, and $y = g y'$, $z = g z'$. Then $\gcd(y', z') = 1$, and $y', z'$ are eventually positive by (F2).
Dividing (1) by $g$ gives

$$e\, g\, y' z' = n a\, (y' + z'). \tag{3}$$

An irreducible polynomial that divides $y' z'$ and $y' + z'$ divides one of $y', z'$ and their sum, hence
both, which is impossible. So $\gcd(y' z', y' + z') = 1$, and by (3)

$$y' z' \text{ divides } n a. \tag{4}$$

By (3), $e$ divides $na\,(y' + z')$, so by (2) $e$ divides $y' + z'$. Put $s := (y' + z')/e$. It is
eventually positive by (F1) and (F2), and

$$e\, s = y' + z'. \tag{5}$$

Putting (5) into (3) and cancelling $e \ne 0$:

$$g\, y' z' = n a\, s. \tag{6}$$

Since $n$ is irreducible and $n \nmid a$, the polynomial $n^2$ does not divide $na$, hence by (4) not
$y' z'$. As $y'$ and $z'$ are coprime, $n$ divides at most one of them.

*Case II: $n$ divides neither $y'$ nor $z'$.* Then $y' z'$ is coprime to $n$, so by (4) it divides $a$. Put
$c_1 := y'$, $c_2 := z'$ and $q := a/(c_1 c_2)$, eventually positive by (F2). Then $x = a = c_1 c_2 q$. By (6),
$g\, c_1 c_2 = n\, c_1 c_2 q\, s$, so $g = n q s$, and $y = g y' = n\, c_1 q s$, $z = g z' = n\, c_2 q s$.
Finally (5) says $(5 c_1 c_2 q - n)\, s = c_1 + c_2$, which is $n s + c_1 + c_2 = 5 c_1 c_2 q s$. This is
case (II).

*Case I: $n$ divides one of $y', z'$.* Rename $y$ and $z$ (this keeps $x$) so that $n$ divides $z'$; then
$n \nmid y'$. Put $c_1 := y'$ and $c_2 := z'/n$; both are eventually positive by (F2). By (4),
$c_1 \cdot n c_2$ divides $n a$, so $c_1 c_2$ divides $a$; put $q := a/(c_1 c_2)$, eventually positive by
(F2). Then $x = a = c_1 c_2 q$. By (6), $g\, c_1\, n c_2 = n\, c_1 c_2 q\, s$, so $g = q s$, and
$y = g y' = c_1 q s$, $z = g z' = n\, c_2 q s$. Now (5) says $(5 c_1 c_2 q - n)\, s = c_1 + n c_2$, that is

$$c_1\,(5 c_2 q s - 1) = n\,(c_2 + s). \tag{7}$$

So $c_1$ divides $n (c_2 + s)$. As $n$ is irreducible and does not divide $c_1 = y'$, we have
$\gcd(c_1, n) = 1$, so $c_1$ divides $c_2 + s$. Put $t := (c_2 + s)/c_1$, eventually positive by (F1) and
(F2). Then $c_1 t = c_2 + s$, and (7) becomes $c_1 (5 c_2 q s - 1) = n\, c_1 t$, so $n t + 1 = 5 c_2 q s$.
This is case (I).

## An n that is 1 modulo 278460 is solvable unless it is 1, 4 or 6 modulo 23 [residual-mod-23] - verified (Lean)

Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ whose residue modulo $23$ is not $1$, $4$ or $6$ is
solvable in the sense of [[solvable]]. Here $278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, which
is coprime to $23$.

**Proof.** Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$, and let $a$ be the residue of $n$ modulo $23$, so
$0 \le a \le 22$ and $a \notin \{1, 4, 6\}$.

**The case $a = 0$.** Then $n = 23k$ with an integer $k \ge 1$, and

$$\frac1{5k} + \frac1{58k} + \frac1{6670k} = \frac{1334 + 115 + 1}{6670k} = \frac{1450}{6670k} = \frac5{23k},$$

because $6670 = 5 \cdot 1334 = 58 \cdot 115$ and $1450 \cdot 23 = 33350 = 5 \cdot 6670$. Since $n \ge 1$, by
[[solvable]] this shows that $n$ is solvable.

**The case $a \ne 0$.** Then $a$ is one of the nineteen numbers $2, 3, 5, 7, 8, \dots, 22$, and the table
below has a row for $a$. The row names a modulus $W$, a number $g$ and a residue $\rho$, and one checks for
each row:

- $W = 23 g$, and $g$ divides $278460$ (the values of $g$ that occur are $3$, $5$, $13$, $30 = 2 \cdot 3
  \cdot 5$ and $63 = 3^2 \cdot 7$); $g$ is coprime to $23$;
- $0 \le \rho < W$, $\rho \equiv 1 \pmod g$ and $\rho \equiv a \pmod{23}$.

Since $g$ divides $278460$, we have $n \equiv 1 \equiv \rho \pmod g$; also $n \equiv a \equiv \rho
\pmod{23}$. As $g$ and $23$ are coprime, $n \equiv \rho \pmod W$. As $0 \le \rho < W$ and $n \ge 0$, we get
$n = Wk + \rho$ with an integer $k \ge 0$. The row then gives $c_1, c_2, q, s$ and, for type one, $t$ as
polynomials in $k$. Their coefficients are non-negative integers, and the constant terms of $c_1, c_2, q, s$
are positive; so for $k \ge 0$ the numbers $c_1, c_2, q, s$ are positive integers and $t$ is a non-negative
integer. Also $n \ge 2$ is positive.

- In a row of type one, $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ hold as identities between polynomials in
  $k$ after substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-one]].
- In a row of type two, $n s + c_1 + c_2 = 5 c_1 c_2 q s$ holds as an identity between polynomials in $k$ after
  substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-two]].

Each identity is checked by expanding both sides and comparing coefficients. For example, in the row $a = 3$:
$n = 69k + 49$ and $ns + c_1 + c_2 = 7(69k + 49) + 2 + (7k + 5) = 490k + 350 = 5 \cdot 2 \cdot (7k + 5) \cdot 1
\cdot 7$. In the row $a = 5$: $n = 115k + 51$, $c_1 t = 9(k + 3) = 9k + 27 = 23 + (9k + 4) = c_2 + s$ and
$nt + 1 = 9(115k + 51) + 1 = 1035k + 460 = 5 \cdot 23 \cdot 1 \cdot (9k + 4)$. In the row $a = 16$ the
polynomials $t$ and $s$ are quadratic: $c_1 t = 690k^2 + 860k + 268 = (69k + 43) + (690k^2 + 791k + 225)
= c_2 + s$, and

$$nt + 1 = (690k + 361)(345k^2 + 430k + 134) + 1 = 238050k^3 + 421245k^2 + 247690k + 48375
= 5\,(69k + 43)(690k^2 + 791k + 225) = 5 c_2 q s .$$

| $a$ | $W$ | $g$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 299 | 13 | 209 | two | $3$ | $10k + 7$ | $2$ |  | $10$ |
| 3 | 69 | 3 | 49 | two | $2$ | $7k + 5$ | $1$ |  | $7$ |
| 5 | 115 | 5 | 51 | one | $k + 3$ | $23$ | $1$ | $9$ | $9k + 4$ |
| 7 | 690 | 30 | 421 | one | $k + 1$ | $23$ | $6$ | $59$ | $59k + 36$ |
| 8 | 69 | 3 | 31 | two | $7$ | $2k + 1$ | $1$ |  | $2$ |
| 9 | 69 | 3 | 55 | two | $14$ | $k + 1$ | $1$ |  | $1$ |
| 10 | 690 | 30 | 631 | one | $k + 1$ | $23$ | $6$ | $269$ | $269k + 246$ |
| 11 | 69 | 3 | 34 | two | $1$ | $2k + 1$ | $7$ |  | $2$ |
| 12 | 299 | 13 | 196 | two | $10$ | $3k + 2$ | $2$ |  | $3$ |
| 13 | 1449 | 63 | 1324 | two | $5$ | $58k + 53$ | $1$ |  | $58$ |
| 14 | 115 | 5 | 106 | one | $k + 1$ | $23$ | $1$ | $294$ | $294k + 271$ |
| 15 | 115 | 5 | 61 | one | $k + 1$ | $23$ | $1$ | $49$ | $49k + 26$ |
| 16 | 690 | 30 | 361 | one | $2$ | $69k + 43$ | $1$ | $345k^2 + 430k + 134$ | $690k^2 + 791k + 225$ |
| 17 | 115 | 5 | 86 | one | $k + 1$ | $1$ | $23$ | $4$ | $4k + 3$ |
| 18 | 69 | 3 | 64 | two | $1$ | $14k + 13$ | $1$ |  | $14$ |
| 19 | 115 | 5 | 111 | one | $k + 1$ | $1$ | $23$ | $29$ | $29k + 28$ |
| 20 | 115 | 5 | 66 | one | $k + 1$ | $23$ | $1$ | $54$ | $54k + 31$ |
| 21 | 69 | 3 | 67 | two | $2$ | $k + 1$ | $7$ |  | $1$ |
| 22 | 115 | 5 | 91 | one | $1$ | $1$ | $24k + 19$ | $24$ | $23$ |

## An n that is 1 modulo 278460 is solvable unless it lies in one of ten classes modulo 437 [residual-mod-437] - verified (Lean)

Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ whose residue modulo $437 = 19 \cdot 23$ is not one of
the ten numbers

$$1,\ 29,\ 96,\ 116,\ 144,\ 162,\ 211,\ 254,\ 277,\ 305$$

is solvable in the sense of [[solvable]]. Here $278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, which
is coprime to $437$.

**Proof.** Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$, let $a$ be the residue of $n$ modulo $23$ and $b$ the residue
of $n$ modulo $19$, and suppose that the residue of $n$ modulo $437$ is not one of the ten numbers.

**The ten numbers as pairs.** Since $19$ and $23$ are coprime, the residue of $n$ modulo $437$ is the only
number $r$ with $0 \le r < 437$, $r \equiv a \pmod{23}$ and $r \equiv b \pmod{19}$. For the ten numbers the
pairs (residue modulo $23$, residue modulo $19$) are

| $r$ | 1 | 116 | 254 | 162 | 277 | 96 | 211 | 305 | 29 | 144 |
|---|---|---|---|---|---|---|---|---|---|---|
| $r \bmod 23$ | 1 | 1 | 1 | 1 | 1 | 4 | 4 | 6 | 6 | 6 |
| $r \bmod 19$ | 1 | 2 | 7 | 10 | 11 | 1 | 2 | 1 | 10 | 11 |

(for example $116 = 5 \cdot 23 + 1 = 6 \cdot 19 + 2$ and $29 = 23 + 6 = 19 + 10$). So the hypothesis says that
$(a, b)$ is none of the ten pairs

$$(1,1),\ (1,2),\ (1,7),\ (1,10),\ (1,11),\ (4,1),\ (4,2),\ (6,1),\ (6,10),\ (6,11). \tag{$*$}$$

**The case $a \notin \{1, 4, 6\}$.** Then $n$ is solvable by [[residual-mod-23]].

**The case $a \in \{1, 4, 6\}$ and $b = 0$.** Then $n = 19k$ with an integer $k \ge 1$, and

$$\frac1{4k} + \frac1{77k} + \frac1{5852k} = \frac{1463 + 76 + 1}{5852k} = \frac{1540}{5852k} = \frac5{19k},$$

because $5852 = 4 \cdot 1463 = 77 \cdot 76$ and $1540 \cdot 19 = 29260 = 5 \cdot 5852$. Since $n \ge 1$, by
[[solvable]] this shows that $n$ is solvable.

**The case $a \in \{1, 4, 6\}$ and $b \ne 0$.** If $b$ is one of the thirteen numbers
$3, 4, 5, 6, 8, 9, 12, 13, 14, 15, 16, 17, 18$, then Table 1 below has a row for $b$. Otherwise
$b \in \{1, 2, 7, 10, 11\}$; then by $(*)$ we have $a \ne 1$, and $(a, b)$ is one of $(4, 7)$, $(4, 10)$,
$(4, 11)$, $(6, 2)$, $(6, 7)$, and Table 2 has a row for $(a, b)$. A row names a modulus $W$, a number $g$ and
a residue $\rho$, and one checks for each row:

- $g$ divides $278460$ (the values of $g$ that occur are $1$, $5$, $10$, $20$, $21$, $35$ and $105$), so $g$
  is coprime to $19$ and to $23$;
- in Table 1, $W = 19 g$, $0 \le \rho < W$, $\rho \equiv 1 \pmod g$ and $\rho \equiv b \pmod{19}$;
- in Table 2, $W = 437 g$, $0 \le \rho < W$, $\rho \equiv 1 \pmod g$, $\rho \equiv b \pmod{19}$ and
  $\rho \equiv a \pmod{23}$.

Since $g$ divides $278460$, we have $n \equiv 1 \equiv \rho \pmod g$; also $n \equiv b \equiv \rho \pmod{19}$,
and for a row of Table 2 in addition $n \equiv a \equiv \rho \pmod{23}$. As $g$, $19$ and $23$ are pairwise
coprime, $n \equiv \rho \pmod W$. As $0 \le \rho < W$ and $n \ge 0$, we get $n = Wk + \rho$ with an integer
$k \ge 0$. The row then gives $c_1, c_2, q, s$ and, for type one, $t$ as polynomials in $k$. Their coefficients
are non-negative integers, and the constant terms of $c_1, c_2, q, s$ are positive; so for $k \ge 0$ the numbers
$c_1, c_2, q, s$ are positive integers and $t$ is a non-negative integer. Also $n \ge 2$ is positive.

- In a row of type one, $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ hold as identities between polynomials in
  $k$ after substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-one]].
- In a row of type two, $n s + c_1 + c_2 = 5 c_1 c_2 q s$ holds as an identity between polynomials in $k$ after
  substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-two]].

Each identity is checked by expanding both sides and comparing coefficients. Three examples.

- Table 1, $b = 9$: $n = 19k + 9$ and
  $ns + c_1 + c_2 = 2(19k + 9) + 1 + (2k + 1) = 40k + 20 = 5 \cdot 1 \cdot (2k + 1) \cdot 2 \cdot 2$.
- Table 1, $b = 3$: $n = 190k + 41$, $c_2 + s = (19k + 6) + (190k^2 + 101k + 13) = 190k^2 + 120k + 19 = c_1 t$,
  and
  $$nt + 1 = (190k + 41)(190k^2 + 120k + 19) + 1 = 36100k^3 + 30590k^2 + 8530k + 780
  = 10\,(19k + 6)(190k^2 + 101k + 13) = 5 c_2 q s.$$
- Table 2, $(a, b) = (4, 7)$: $n = 4370k + 2971$, $c_2 + s = 46 + (10580k + 7193) = 10580k + 7239 = c_1 t$, and
  $$nt + 1 = (4370k + 2971)(10580k + 7239) + 1 = 46234600k^2 + 63067610k + 21507070
  = 230\,(19k + 13)(10580k + 7193) = 5 c_2 q s.$$

**Table 1** ($W = 19g$; the row serves every $a \in \{1, 4, 6\}$).

| $b$ | $W$ | $g$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 190 | 10 | 41 | one | $1$ | $19k + 6$ | $2$ | $190k^2 + 120k + 19$ | $190k^2 + 101k + 13$ |
| 4 | 95 | 5 | 61 | one | $k + 2$ | $19$ | $1$ | $14$ | $14k + 9$ |
| 5 | 95 | 5 | 81 | one | $k + 1$ | $19$ | $1$ | $129$ | $129k + 110$ |
| 6 | 380 | 20 | 101 | one | $2$ | $19k + 6$ | $2$ | $190k^2 + 120k + 19$ | $380k^2 + 221k + 32$ |
| 8 | 399 | 21 | 274 | two | $5$ | $16k + 11$ | $1$ |  | $16$ |
| 9 | 19 | 1 | 9 | two | $1$ | $2k + 1$ | $2$ |  | $2$ |
| 12 | 399 | 21 | 316 | two | $16$ | $5k + 4$ | $1$ |  | $5$ |
| 13 | 380 | 20 | 241 | one | $2$ | $19k + 13$ | $2$ | $190k^2 + 260k + 89$ | $380k^2 + 501k + 165$ |
| 14 | 19 | 1 | 14 | two | $1$ | $4k + 3$ | $1$ |  | $4$ |
| 15 | 19 | 1 | 15 | two | $4$ | $k + 1$ | $1$ |  | $1$ |
| 16 | 190 | 10 | 111 | one | $1$ | $19k + 13$ | $2$ | $190k^2 + 260k + 89$ | $190k^2 + 241k + 76$ |
| 17 | 19 | 1 | 17 | two | $2$ | $k + 1$ | $2$ |  | $1$ |
| 18 | 19 | 1 | 18 | two | $1$ | $k + 1$ | $4$ |  | $1$ |

**Table 2** ($W = 437g$).

| $a$, $b$ | $W$ | $g$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| 4, 7 | 4370 | 10 | 2971 | one | $1$ | $46$ | $19k + 13$ | $10580k + 7239$ | $10580k + 7193$ |
| 4, 10 | 15295 | 35 | 9871 | one | $k + 1$ | $161$ | $19$ | $454$ | $454k + 293$ |
| 4, 11 | 4370 | 10 | 3431 | one | $46$ | $1$ | $19k + 15$ | $5k + 4$ | $230k + 183$ |
| 6, 2 | 15295 | 35 | 14841 | one | $k + 1$ | $161$ | $19$ | $5424$ | $5424k + 5263$ |
| 6, 7 | 45885 | 105 | 13231 | one | $133$ | $69k + 20$ | $1$ | $345k^2 + 200k + 29$ | $45885k^2 + 26531k + 3837$ |

## An n that is 1 modulo 278460 is solvable unless it lies in one of 35 classes modulo 54625 [residual-mod-54625] - verified (Lean)

Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ whose residue modulo
$54625 = 19 \cdot 23 \cdot 125$ is not one of the $35$ numbers

$$\begin{gathered}
1,\ 1151,\ 2396,\ 2876,\ 6651,\ 8951,\ 10926,\ 11021,\ 12076,\ 13801,\ 17576,\ 19876,\\
21851,\ 23001,\ 24151,\ 24726,\ 27256,\ 28501,\ 28521,\ 30021,\ 31626,\ 32776,\ 33926,\ 35076,\\
35651,\ 37146,\ 42551,\ 43701,\ 44851,\ 46001,\ 46576,\ 50256,\ 50351,\ 52651,\ 53476
\end{gathered}$$

is solvable in the sense of [[solvable]]. Here $278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$; it
shares the factor $5$ with $54625$, so the hypotheses concern $n$ modulo
$278460 \cdot 437 \cdot 25 = 3042175500$.

**Proof.** Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$, and suppose that the residue of $n$ modulo $54625$ is not one
of the $35$ numbers. Let $a$, $b$, $r$ be the residues of $n$ modulo $23$, $19$ and $125$. Since $5$ divides
$278460$, we have $n \equiv 1 \pmod 5$, so $r$ is one of the $25$ numbers $1, 6, 11, \dots, 121$.

**Step 1: the residue modulo 437.** If the residue of $n$ modulo $437 = 19 \cdot 23$ is not one of the ten
numbers $1, 29, 96, 116, 144, 162, 211, 254, 277, 305$, then $n$ is solvable by [[residual-mod-437]]. So let it
be one of them. A residue modulo $437$ is determined by its residues modulo $23$ and modulo $19$, and

| $n \bmod 437$ | 1 | 116 | 254 | 162 | 277 | 96 | 211 | 305 | 29 | 144 |
|---|---|---|---|---|---|---|---|---|---|---|
| $a = n \bmod 23$ | 1 | 1 | 1 | 1 | 1 | 4 | 4 | 6 | 6 | 6 |
| $b = n \bmod 19$ | 1 | 2 | 7 | 10 | 11 | 1 | 2 | 1 | 10 | 11 |

(for example $116 = 5 \cdot 23 + 1 = 6 \cdot 19 + 2$ and $305 = 13 \cdot 23 + 6 = 16 \cdot 19 + 1$). So $(a, b)$
is one of the ten pairs $(1,1), (1,2), (1,7), (1,10), (1,11), (4,1), (4,2), (6,1), (6,10), (6,11)$.

**Step 2: the 35 numbers as triples.** Since $437$ and $125$ are coprime, the residue of $n$ modulo $54625$
is the only number $R$ with $0 \le R < 54625$, $R \equiv n \pmod{437}$ and $R \equiv r \pmod{125}$. Table 3
below lists $35$ triples $(a, b, r)$, each with its residue modulo $437$ and with the number $R$ that has
this residue modulo $437$ and the residue $r$ modulo $125$; these numbers $R$ are exactly the $35$ numbers of
the statement. So the hypothesis says that $(a, b, r)$ is none of the $35$ triples of Table 3. Table 2 has a
line for each of the $25$ values of $r$ and a column for each of the ten pairs, and its entry is **open**
exactly at the $35$ triples of Table 3. Hence the entry of Table 2 in line $r$ and column $(a, b)$ is the
number $i$ of a row of Table 1.

**Step 3: the row gives a solution.** Row $i$ of Table 1 names a modulus $W$ with its factorisation, a
residue $\rho$ with $0 \le \rho < W$, and polynomials $c_1, c_2, q, t, s$ in $k$. Put

$$g = \gcd(W, 4 \cdot 9 \cdot 7 \cdot 13 \cdot 17), \quad g_5 = \gcd(W, 125), \quad g_{23} = \gcd(W, 23), \quad
g_{19} = \gcd(W, 19).$$

One checks for each row, and for each entry $i$ of Table 2, in line $r$ and column $(a, b)$:

- $W = g \cdot g_5 \cdot g_{23} \cdot g_{19}$ (the factorisation of $W$ in Table 1 has at most $2^2$, $3^2$,
  $5^3$ and the first powers of $7, 13, 17, 19, 23$), and these four numbers are pairwise coprime;
- $\rho \equiv 1 \pmod g$ and $\rho \equiv r \pmod{g_5}$; if $23$ divides $W$, then $\rho \equiv a \pmod{23}$;
  if $19$ divides $W$, then $\rho \equiv b \pmod{19}$.

Now $g$ divides $278460$, so $n \equiv 1 \equiv \rho \pmod g$; $g_5$ divides $125$, so
$n \equiv r \equiv \rho \pmod{g_5}$; and $n \equiv a \equiv \rho \pmod{g_{23}}$,
$n \equiv b \equiv \rho \pmod{g_{19}}$ (trivially if the modulus is $1$). As the four moduli are pairwise
coprime with product $W$, we get $n \equiv \rho \pmod W$. As $0 \le \rho < W$ and $n \ge 0$, we have
$n = Wk + \rho$ with an integer $k \ge 0$.

In every row the coefficients of $c_1, c_2, q, t, s$ are non-negative integers, and the constant terms of
$c_1, c_2, q, s$ are positive. So for the integer $k \ge 0$ the numbers $c_1, c_2, q, s$ are positive integers
and $t$ is a non-negative integer; and $n \ge 2$ is positive. In every row

$$c_1 t = c_2 + s \qquad\text{and}\qquad n t + 1 = 5 c_2 q s$$

hold as identities between polynomials in $k$ after substituting $n = Wk + \rho$; each is checked by
expanding both sides and comparing coefficients. Hence $n$ is solvable by [[type-one]].

Three examples of the checks.

- Row 1, which serves $r = 11$ for all ten pairs: $W = 25$, so $g = g_{23} = g_{19} = 1$, $g_5 = 25$, and
  $\rho = 11 \equiv r \pmod{25}$. With $n = 25k + 11$: $c_1 t = 9(k + 1) = 9k + 9 = 5 + (9k + 4) = c_2 + s$ and
  $nt + 1 = 9(25k + 11) + 1 = 225k + 100 = 5 \cdot 5 \cdot 1 \cdot (9k + 4) = 5 c_2 q s$.
- Row 21, which serves $(a, b, r) = (1, 10, 21)$ and $(6, 10, 21)$: $W = 3325 = 5^2 \cdot 7 \cdot 19$, so $g = 7$,
  $g_5 = 25$, $g_{23} = 1$, $g_{19} = 19$, and $\rho = 3221 = 460 \cdot 7 + 1 = 128 \cdot 25 + 21 =
  169 \cdot 19 + 10$. With $n = 3325k + 3221$: $c_1 t = 1119(k + 1) = 1119k + 1119 = 35 + (1119k + 1084)
  = c_2 + s$ and
  $nt + 1 = 1119(3325k + 3221) + 1 = 3720675k + 3604300 = 3325\,(1119k + 1084) = 5 \cdot 35 \cdot 19 \cdot s$.
- Row 13, which serves $a = 6$ and $r \in \{1, 26, 51, 76, 101\}$ for $b = 1, 10, 11$:
  $W = 36225 = 3^2 \cdot 5^2 \cdot 7 \cdot 23$, so $g = 63$, $g_5 = 25$, $g_{23} = 23$, $g_{19} = 1$, and
  $\rho = 20476 = 325 \cdot 63 + 1 = 819 \cdot 25 + 1 = 890 \cdot 23 + 6$; the five values of $r$ are $1$
  modulo $25$. With $n = 36225k + 20476$:
  $c_1 t = 36225k^2 + 43850k + 13270 = (1449k + 877) + (36225k^2 + 42401k + 12393) = c_2 + s$, and both
  $nt + 1 = (36225k + 20476)(7245k^2 + 8770k + 2654) + 1$ and
  $5 c_2 q s = 5\,(1449k + 877)(36225k^2 + 42401k + 12393)$ expand to
  $262450125k^3 + 466041870k^2 + 275715670k + 54343305$.

**Table 1: the rows.** In row $i$, $n = Wk + \rho$ with $k \ge 0$, and the parameters are those of
[[type-one]].

| row | $W$ | factorisation of $W$ | $\rho$ | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|
| 1 | 25 | $5^2$ | 11 | $k + 1$ | $5$ | $1$ | $9$ | $9k + 4$ |
| 2 | 25 | $5^2$ | 16 | $k + 1$ | $5$ | $1$ | $14$ | $14k + 9$ |
| 3 | 250 | $2 \cdot 5^3$ | 171 | $k + 2$ | $25$ | $2$ | $19$ | $19k + 13$ |
| 4 | 250 | $2 \cdot 5^3$ | 231 | $k + 1$ | $25$ | $2$ | $329$ | $329k + 304$ |
| 5 | 375 | $3 \cdot 5^3$ | 181 | $k + 1$ | $15$ | $5$ | $29$ | $29k + 14$ |
| 6 | 375 | $3 \cdot 5^3$ | 346 | $k + 1$ | $15$ | $5$ | $194$ | $194k + 179$ |
| 7 | 1500 | $2^2 \cdot 3 \cdot 5^3$ | 1081 | $k + 1$ | $50$ | $6$ | $179$ | $179k + 129$ |
| 8 | 1500 | $2^2 \cdot 3 \cdot 5^3$ | 1321 | $k + 1$ | $50$ | $6$ | $419$ | $419k + 369$ |
| 9 | 1625 | $5^3 \cdot 13$ | 781 | $k + 3$ | $325$ | $1$ | $129$ | $129k + 62$ |
| 10 | 1625 | $5^3 \cdot 13$ | 1496 | $k + 1$ | $325$ | $1$ | $4094$ | $4094k + 3769$ |
| 11 | 1725 | $3 \cdot 5^2 \cdot 23$ | 1156 | $5$ | $69k + 49$ | $1$ | $345k^2 + 490k + 174$ | $1725k^2 + 2381k + 821$ |
| 12 | 12075 | $3 \cdot 5^2 \cdot 7 \cdot 23$ | 7456 | $35$ | $69k + 43$ | $1$ | $345k^2 + 430k + 134$ | $12075k^2 + 14981k + 4647$ |
| 13 | 36225 | $3^2 \cdot 5^2 \cdot 7 \cdot 23$ | 20476 | $5$ | $1449k + 877$ | $1$ | $7245k^2 + 8770k + 2654$ | $36225k^2 + 42401k + 12393$ |
| 14 | 60375 | $3 \cdot 5^3 \cdot 7 \cdot 23$ | 50926 | $k + 1$ | $575$ | $21$ | $3674$ | $3674k + 3099$ |
| 15 | 475 | $5^2 \cdot 19$ | 296 | $k + 2$ | $95$ | $1$ | $69$ | $69k + 43$ |
| 16 | 475 | $5^2 \cdot 19$ | 406 | $k + 1$ | $95$ | $1$ | $654$ | $654k + 559$ |
| 17 | 950 | $2 \cdot 5^2 \cdot 19$ | 581 | $2$ | $5$ | $19k + 12$ | $125k + 79$ | $250k + 153$ |
| 18 | 2375 | $5^3 \cdot 19$ | 1701 | $k + 2$ | $95$ | $5$ | $74$ | $74k + 53$ |
| 19 | 2375 | $5^3 \cdot 19$ | 2301 | $k + 1$ | $95$ | $5$ | $3049$ | $3049k + 2954$ |
| 20 | 3325 | $5^2 \cdot 7 \cdot 19$ | 2206 | $k + 1$ | $35$ | $19$ | $104$ | $104k + 69$ |
| 21 | 3325 | $5^2 \cdot 7 \cdot 19$ | 3221 | $k + 1$ | $35$ | $19$ | $1119$ | $1119k + 1084$ |
| 22 | 4750 | $2 \cdot 5^3 \cdot 19$ | 2021 | $k + 3$ | $950$ | $1$ | $369$ | $369k + 157$ |
| 23 | 28500 | $2^2 \cdot 3 \cdot 5^3 \cdot 19$ | 15601 | $k + 1$ | $950$ | $6$ | $2099$ | $2099k + 1149$ |
| 24 | 28500 | $2^2 \cdot 3 \cdot 5^3 \cdot 19$ | 26401 | $k + 1$ | $950$ | $6$ | $12899$ | $12899k + 11949$ |

**Table 2: which row serves which class.** Columns: the pair $(a, b)$; lines: the residue $r$ of $n$ modulo
$125$. An entry is the number of a row of Table 1, or **open**.

| $r$ | $(1,1)$ | $(1,2)$ | $(1,7)$ | $(1,10)$ | $(1,11)$ | $(4,1)$ | $(4,2)$ | $(6,1)$ | $(6,10)$ | $(6,11)$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **open** | **open** | **open** | **open** | **open** | **open** | **open** | 13 | 13 | 13 |
| 6 | **open** | 20 | 16 | **open** | 17 | 12 | 12 | 11 | 11 | 11 |
| 11 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 16 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 21 | **open** | **open** | 22 | 21 | 15 | **open** | **open** | **open** | 21 | 15 |
| 26 | **open** | **open** | **open** | 24 | **open** | **open** | **open** | 13 | 13 | 13 |
| 31 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 9 |
| 36 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 41 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 46 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| 51 | **open** | 19 | **open** | **open** | **open** | 14 | 14 | 13 | 13 | 13 |
| 56 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| 61 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 66 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 71 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| 76 | **open** | **open** | **open** | 18 | **open** | **open** | **open** | 13 | 13 | 13 |
| 81 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| 86 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 91 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 96 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| 101 | **open** | 23 | **open** | **open** | **open** | **open** | 23 | 13 | 13 | 13 |
| 106 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 |
| 111 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 116 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 121 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 | 10 |

**Table 3: the open classes.** The $35$ triples $(a, b, r)$, with the residue modulo $437$ that belongs to
$(a, b)$ and the residue $R$ modulo $54625$ that belongs to the triple.

| $(a, b)$ | $n \bmod 437$ | $r$ | $R = n \bmod 54625$ |
|---|---|---|---|
| $(1, 1)$ | 1 | 1 | 1 |
| $(1, 1)$ | 1 | 6 | 50256 |
| $(1, 1)$ | 1 | 21 | 37146 |
| $(1, 1)$ | 1 | 26 | 32776 |
| $(1, 1)$ | 1 | 51 | 10926 |
| $(1, 1)$ | 1 | 76 | 43701 |
| $(1, 1)$ | 1 | 101 | 21851 |
| $(1, 2)$ | 116 | 1 | 46001 |
| $(1, 2)$ | 116 | 21 | 28521 |
| $(1, 2)$ | 116 | 26 | 24151 |
| $(1, 2)$ | 116 | 76 | 35076 |
| $(1, 7)$ | 254 | 1 | 2876 |
| $(1, 7)$ | 254 | 26 | 35651 |
| $(1, 7)$ | 254 | 51 | 13801 |
| $(1, 7)$ | 254 | 76 | 46576 |
| $(1, 7)$ | 254 | 101 | 24726 |
| $(1, 10)$ | 162 | 1 | 31626 |
| $(1, 10)$ | 162 | 6 | 27256 |
| $(1, 10)$ | 162 | 51 | 42551 |
| $(1, 10)$ | 162 | 101 | 53476 |
| $(1, 11)$ | 277 | 1 | 23001 |
| $(1, 11)$ | 277 | 26 | 1151 |
| $(1, 11)$ | 277 | 51 | 33926 |
| $(1, 11)$ | 277 | 76 | 12076 |
| $(1, 11)$ | 277 | 101 | 44851 |
| $(4, 1)$ | 96 | 1 | 28501 |
| $(4, 1)$ | 96 | 21 | 11021 |
| $(4, 1)$ | 96 | 26 | 6651 |
| $(4, 1)$ | 96 | 76 | 17576 |
| $(4, 1)$ | 96 | 101 | 50351 |
| $(4, 2)$ | 211 | 1 | 19876 |
| $(4, 2)$ | 211 | 21 | 2396 |
| $(4, 2)$ | 211 | 26 | 52651 |
| $(4, 2)$ | 211 | 76 | 8951 |
| $(6, 1)$ | 305 | 21 | 30021 |

## An n that is 1 modulo 278460 is solvable unless its residue modulo 11 is one of 6 [residual-mod-11] - verified (Lean)

Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ whose residue modulo $11$ is not one of the
$6$ numbers $1$, $3$, $4$, $5$, $9$, $10$ is solvable in the sense of [[solvable]]. Here
$278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, which is coprime to the prime $11$.

**Proof.** Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$, and let $a$ be the residue of $n$ modulo $11$, so
$0 \le a \le 10$ and $a$ is none of $1$, $3$, $4$, $5$, $9$, $10$.

**The case $a = 0$.** Then $n = 11k$ with an integer $k \ge 1$. Put $x = 3k$, $y = 9k$,
$z = 99k$; these are positive integers. Now $5 \cdot 3 \cdot 9 \cdot 99 = 13365$ and
$9 \cdot 99 + 3 \cdot 99 + 3 \cdot 9 = 1215$ with $11 \cdot 1215 = 13365$, so

$$5xyz = 13365\,k^3 = 11k \cdot 1215\,k^2 = n\,(yz + xz + xy),$$

that is $\frac5n = \frac1x + \frac1y + \frac1z$. By [[solvable]], $n$ is solvable.

**The case $a \ne 0$.** Then $a$ is one of the $4$ numbers from $1$ to $10$ other than
$1$, $3$, $4$, $5$, $9$, $10$, and the table below has a row for $a$. The row names a modulus $W$, a number $g$ and a residue
$\rho$, and one checks for each row:

- $W = 11 g$, and $g$ divides $278460$ (the values of $g$ that occur are $4 = 2^2$, $10 = 2 \cdot 5$); so $g$ is coprime to
  $11$;
- $0 \le \rho < W$, $\rho \equiv 1 \pmod g$ and $\rho \equiv a \pmod{11}$.

Since $g$ divides $278460$, we have $n \equiv 1 \equiv \rho \pmod g$; also $n \equiv a \equiv \rho
\pmod{11}$. As $g$ and $11$ are coprime, $n \equiv \rho \pmod W$. As $0 \le \rho < W$ and $n \ge 0$,
we get $n = Wk + \rho$ with an integer $k \ge 0$. The row then gives $c_1, c_2, q, s$ and, for type one, $t$
as polynomials in $k$. Their coefficients are non-negative integers, and the constant terms of
$c_1, c_2, q, s$ are positive; so for $k \ge 0$ the numbers $c_1, c_2, q, s$ are positive integers and $t$ is a
non-negative integer. Also $n \ge 2$ is positive.

- In a row of type one, $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ hold as identities between polynomials in
  $k$ after substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-one]].
- In a row of type two, $n s + c_1 + c_2 = 5 c_1 c_2 q s$ holds as an identity between polynomials in $k$ after
  substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-two]].

Each identity is checked by expanding both sides and comparing coefficients. In the row $a = 2$ (type one): $n = 110k + 101$, $c_1 t = (k + 1)(269) = 269k + 269 = (22) + (269k + 247) = c_2 + s$, and $nt + 1 = (110k + 101)(269) + 1 = 29590k + 27170 = 5 \cdot (22) \cdot (1) \cdot (269k + 247) = 5 c_2 q s$. In the row $a = 7$ (type two): $n = 44k + 29$ and $ns + c_1 + c_2 = (44k + 29)(3) + (1) + (3k + 2) = 135k + 90 = 5 \cdot (1) \cdot (3k + 2) \cdot (3) \cdot (3) = 5 c_1 c_2 q s$.

| $a$ | $W$ | $g$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 110 | 10 | 101 | one | $k + 1$ | $22$ | $1$ | $269$ | $269k + 247$ |
| 6 | 110 | 10 | 61 | one | $k + 3$ | $22$ | $1$ | $9$ | $9k + 5$ |
| 7 | 44 | 4 | 29 | two | $1$ | $3k + 2$ | $3$ |  | $3$ |
| 8 | 44 | 4 | 41 | two | $3$ | $k + 1$ | $3$ |  | $1$ |

## An n that is 1 modulo 278460 is solvable unless its residue modulo 29 is one of 10 [residual-mod-29] - verified (Lean)

Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ whose residue modulo $29$ is not one of the
$10$ numbers $1$, $2$, $5$, $6$, $8$, $11$, $15$, $18$, $21$, $22$ is solvable in the sense of [[solvable]]. Here
$278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, which is coprime to the prime $29$.

**Proof.** Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$, and let $a$ be the residue of $n$ modulo $29$, so
$0 \le a \le 28$ and $a$ is none of $1$, $2$, $5$, $6$, $8$, $11$, $15$, $18$, $21$, $22$.

**The case $a = 0$.** Then $n = 29k$ with an integer $k \ge 1$. Put $x = 6k$, $y = 175k$,
$z = 30450k$; these are positive integers. Now $5 \cdot 6 \cdot 175 \cdot 30450 = 159862500$ and
$175 \cdot 30450 + 6 \cdot 30450 + 6 \cdot 175 = 5512500$ with $29 \cdot 5512500 = 159862500$, so

$$5xyz = 159862500\,k^3 = 29k \cdot 5512500\,k^2 = n\,(yz + xz + xy),$$

that is $\frac5n = \frac1x + \frac1y + \frac1z$. By [[solvable]], $n$ is solvable.

**The case $a \ne 0$.** Then $a$ is one of the $18$ numbers from $1$ to $28$ other than
$1$, $2$, $5$, $6$, $8$, $11$, $15$, $18$, $21$, $22$, and the table below has a row for $a$. The row names a modulus $W$, a number $g$ and a residue
$\rho$, and one checks for each row:

- $W = 29 g$, and $g$ divides $278460$ (the values of $g$ that occur are $1$, $5$, $6 = 2 \cdot 3$, $10 = 2 \cdot 5$, $15 = 3 \cdot 5$, $30 = 2 \cdot 3 \cdot 5$, $210 = 2 \cdot 3 \cdot 5 \cdot 7$); so $g$ is coprime to
  $29$;
- $0 \le \rho < W$, $\rho \equiv 1 \pmod g$ and $\rho \equiv a \pmod{29}$.

Since $g$ divides $278460$, we have $n \equiv 1 \equiv \rho \pmod g$; also $n \equiv a \equiv \rho
\pmod{29}$. As $g$ and $29$ are coprime, $n \equiv \rho \pmod W$. As $0 \le \rho < W$ and $n \ge 0$,
we get $n = Wk + \rho$ with an integer $k \ge 0$. The row then gives $c_1, c_2, q, s$ and, for type one, $t$
as polynomials in $k$. Their coefficients are non-negative integers, and the constant terms of
$c_1, c_2, q, s$ are positive; so for $k \ge 0$ the numbers $c_1, c_2, q, s$ are positive integers and $t$ is a
non-negative integer. Also $n \ge 2$ is positive.

- In a row of type one, $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ hold as identities between polynomials in
  $k$ after substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-one]].
- In a row of type two, $n s + c_1 + c_2 = 5 c_1 c_2 q s$ holds as an identity between polynomials in $k$ after
  substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-two]].

Each identity is checked by expanding both sides and comparing coefficients. In the row $a = 3$ (type one): $n = 290k + 61$, $c_1 t = (2)(145k^2 + 90k + 14) = 290k^2 + 180k + 28 = (29k + 9) + (290k^2 + 151k + 19) = c_2 + s$, and $nt + 1 = (290k + 61)(145k^2 + 90k + 14) + 1 = 42050k^3 + 34945k^2 + 9550k + 855 = 5 \cdot (29k + 9) \cdot (1) \cdot (290k^2 + 151k + 19) = 5 c_2 q s$. In the row $a = 9$ (type two): $n = 29k + 9$ and $ns + c_1 + c_2 = (29k + 9)(3) + (2) + (3k + 1) = 90k + 30 = 5 \cdot (2) \cdot (3k + 1) \cdot (1) \cdot (3) = 5 c_1 c_2 q s$.

| $a$ | $W$ | $g$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 290 | 10 | 61 | one | $2$ | $29k + 9$ | $1$ | $145k^2 + 90k + 14$ | $290k^2 + 151k + 19$ |
| 4 | 6090 | 210 | 3571 | one | $7$ | $174k + 107$ | $1$ | $870k^2 + 1070k + 329$ | $6090k^2 + 7316k + 2196$ |
| 7 | 435 | 15 | 181 | one | $k + 1$ | $87$ | $1$ | $149$ | $149k + 62$ |
| 9 | 29 | 1 | 9 | two | $2$ | $3k + 1$ | $1$ |  | $3$ |
| 10 | 435 | 15 | 271 | one | $3$ | $29k + 20$ | $1$ | $145k^2 + 200k + 69$ | $435k^2 + 571k + 187$ |
| 12 | 870 | 30 | 331 | one | $1$ | $29k + 12$ | $6$ | $870k^2 + 720k + 149$ | $870k^2 + 691k + 137$ |
| 13 | 29 | 1 | 13 | two | $3$ | $2k + 1$ | $1$ |  | $2$ |
| 14 | 29 | 1 | 14 | two | $1$ | $2k + 1$ | $3$ |  | $2$ |
| 16 | 145 | 5 | 16 | one | $1$ | $29k + 9$ | $1$ | $145k^2 + 90k + 14$ | $145k^2 + 61k + 5$ |
| 17 | 870 | 30 | 481 | one | $1$ | $29k + 17$ | $6$ | $870k^2 + 1020k + 299$ | $870k^2 + 991k + 282$ |
| 19 | 29 | 1 | 19 | two | $1$ | $3k + 2$ | $2$ |  | $3$ |
| 20 | 174 | 6 | 49 | two | $5$ | $7k + 2$ | $1$ |  | $7$ |
| 23 | 29 | 1 | 23 | two | $6$ | $k + 1$ | $1$ |  | $1$ |
| 24 | 29 | 1 | 24 | two | $1$ | $6k + 5$ | $1$ |  | $6$ |
| 25 | 435 | 15 | 286 | one | $k + 1$ | $87$ | $1$ | $254$ | $254k + 167$ |
| 26 | 29 | 1 | 26 | two | $3$ | $k + 1$ | $2$ |  | $1$ |
| 27 | 29 | 1 | 27 | two | $2$ | $k + 1$ | $3$ |  | $1$ |
| 28 | 29 | 1 | 28 | two | $1$ | $k + 1$ | $6$ |  | $1$ |

## An n that is 1 modulo 278460 is solvable unless its residue modulo 43 is one of 9 [residual-mod-43] - verified (Lean)

Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ whose residue modulo $43$ is not one of the
$9$ numbers $1$, $2$, $5$, $10$, $13$, $20$, $22$, $26$, $28$ is solvable in the sense of [[solvable]]. Here
$278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$, which is coprime to the prime $43$.

**Proof.** Let $n \ge 2$ with $n \equiv 1 \pmod{278460}$, and let $a$ be the residue of $n$ modulo $43$, so
$0 \le a \le 42$ and $a$ is none of $1$, $2$, $5$, $10$, $13$, $20$, $22$, $26$, $28$.

**The case $a = 0$.** Then $n = 43k$ with an integer $k \ge 1$. Put $x = 9k$, $y = 194k$,
$z = 75078k$; these are positive integers. Now $5 \cdot 9 \cdot 194 \cdot 75078 = 655430940$ and
$194 \cdot 75078 + 9 \cdot 75078 + 9 \cdot 194 = 15242580$ with $43 \cdot 15242580 = 655430940$, so

$$5xyz = 655430940\,k^3 = 43k \cdot 15242580\,k^2 = n\,(yz + xz + xy),$$

that is $\frac5n = \frac1x + \frac1y + \frac1z$. By [[solvable]], $n$ is solvable.

**The case $a \ne 0$.** Then $a$ is one of the $33$ numbers from $1$ to $42$ other than
$1$, $2$, $5$, $10$, $13$, $20$, $22$, $26$, $28$, and the table below has a row for $a$. The row names a modulus $W$, a number $g$ and a residue
$\rho$, and one checks for each row:

- $W = 43 g$, and $g$ divides $278460$ (the values of $g$ that occur are $3$, $5$, $10 = 2 \cdot 5$, $15 = 3 \cdot 5$, $18 = 2 \cdot 3^2$, $30 = 2 \cdot 3 \cdot 5$, $68 = 2^2 \cdot 17$, $90 = 2 \cdot 3^2 \cdot 5$, $170 = 2 \cdot 5 \cdot 17$, $195 = 3 \cdot 5 \cdot 13$, $315 = 3^2 \cdot 5 \cdot 7$, $390 = 2 \cdot 3 \cdot 5 \cdot 13$); so $g$ is coprime to
  $43$;
- $0 \le \rho < W$, $\rho \equiv 1 \pmod g$ and $\rho \equiv a \pmod{43}$.

Since $g$ divides $278460$, we have $n \equiv 1 \equiv \rho \pmod g$; also $n \equiv a \equiv \rho
\pmod{43}$. As $g$ and $43$ are coprime, $n \equiv \rho \pmod W$. As $0 \le \rho < W$ and $n \ge 0$,
we get $n = Wk + \rho$ with an integer $k \ge 0$. The row then gives $c_1, c_2, q, s$ and, for type one, $t$
as polynomials in $k$. Their coefficients are non-negative integers, and the constant terms of
$c_1, c_2, q, s$ are positive; so for $k \ge 0$ the numbers $c_1, c_2, q, s$ are positive integers and $t$ is a
non-negative integer. Also $n \ge 2$ is positive.

- In a row of type one, $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ hold as identities between polynomials in
  $k$ after substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-one]].
- In a row of type two, $n s + c_1 + c_2 = 5 c_1 c_2 q s$ holds as an identity between polynomials in $k$ after
  substituting $n = Wk + \rho$. Hence $n$ is solvable by [[type-two]].

Each identity is checked by expanding both sides and comparing coefficients. In the row $a = 3$ (type one): $n = 7310k + 7141$, $c_1 t = (k + 1)(31619) = 31619k + 31619 = (731) + (31619k + 30888) = c_2 + s$, and $nt + 1 = (7310k + 7141)(31619) + 1 = 231134890k + 225791280 = 5 \cdot (731) \cdot (2) \cdot (31619k + 30888) = 5 c_2 q s$. In the row $a = 4$ (type two): $n = 774k + 649$ and $ns + c_1 + c_2 = (774k + 649)(31) + (5) + (31k + 26) = 24025k + 20150 = 5 \cdot (5) \cdot (31k + 26) \cdot (1) \cdot (31) = 5 c_1 c_2 q s$.

| $a$ | $W$ | $g$ | $\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 7310 | 170 | 7141 | one | $k + 1$ | $731$ | $2$ | $31619$ | $31619k + 30888$ |
| 4 | 774 | 18 | 649 | two | $5$ | $31k + 26$ | $1$ |  | $31$ |
| 6 | 3870 | 90 | 1081 | one | $k + 1$ | $129$ | $6$ | $179$ | $179k + 50$ |
| 7 | 2924 | 68 | 953 | two | $65$ | $3k + 1$ | $3$ |  | $3$ |
| 8 | 8385 | 195 | 3706 | one | $1$ | $129k + 59$ | $13$ | $8385k^2 + 7670k + 1754$ | $8385k^2 + 7541k + 1695$ |
| 9 | 645 | 15 | 181 | one | $1$ | $129k + 62$ | $1$ | $645k^2 + 620k + 149$ | $645k^2 + 491k + 87$ |
| 11 | 774 | 18 | 613 | two | $31$ | $5k + 4$ | $1$ |  | $5$ |
| 12 | 8385 | 195 | 7021 | one | $13$ | $129k + 110$ | $1$ | $645k^2 + 1100k + 469$ | $8385k^2 + 14171k + 5987$ |
| 14 | 430 | 10 | 401 | two | $1$ | $86$ | $k + 1$ |  | $3$ |
| 15 | 129 | 3 | 58 | two | $13$ | $2k + 1$ | $1$ |  | $2$ |
| 16 | 16770 | 390 | 1951 | one | $2$ | $129k + 16$ | $13$ | $8385k^2 + 2080k + 129$ | $16770k^2 + 4031k + 242$ |
| 17 | 129 | 3 | 103 | two | $26$ | $k + 1$ | $1$ |  | $1$ |
| 18 | 1290 | 30 | 61 | one | $2$ | $129k + 19$ | $1$ | $645k^2 + 190k + 14$ | $1290k^2 + 251k + 9$ |
| 19 | 215 | 5 | 191 | one | $k + 1$ | $1$ | $43$ | $9$ | $9k + 8$ |
| 21 | 129 | 3 | 64 | two | $1$ | $2k + 1$ | $13$ |  | $2$ |
| 23 | 129 | 3 | 109 | two | $2$ | $13k + 11$ | $1$ |  | $13$ |
| 24 | 16770 | 390 | 8581 | one | $26$ | $129k + 67$ | $1$ | $645k^2 + 670k + 174$ | $16770k^2 + 17291k + 4457$ |
| 25 | 1290 | 30 | 541 | one | $2$ | $129k + 67$ | $1$ | $645k^2 + 670k + 174$ | $1290k^2 + 1211k + 281$ |
| 27 | 16770 | 390 | 8971 | one | $2$ | $129k + 70$ | $13$ | $8385k^2 + 9100k + 2469$ | $16770k^2 + 18071k + 4868$ |
| 29 | 7310 | 170 | 4931 | one | $k + 5$ | $731$ | $2$ | $169$ | $169k + 114$ |
| 30 | 13545 | 315 | 13231 | one | $k + 1$ | $387$ | $7$ | $16694$ | $16694k + 16307$ |
| 31 | 8385 | 195 | 3901 | one | $13$ | $129k + 62$ | $1$ | $645k^2 + 620k + 149$ | $8385k^2 + 7931k + 1875$ |
| 32 | 215 | 5 | 161 | one | $k + 1$ | $1$ | $43$ | $4$ | $4k + 3$ |
| 33 | 13545 | 315 | 10396 | one | $k + 2$ | $387$ | $7$ | $314$ | $314k + 241$ |
| 34 | 215 | 5 | 206 | one | $k + 1$ | $1$ | $43$ | $24$ | $24k + 23$ |
| 35 | 8385 | 195 | 7216 | one | $1$ | $129k + 113$ | $13$ | $8385k^2 + 14690k + 6434$ | $8385k^2 + 14561k + 6321$ |
| 36 | 3870 | 90 | 3691 | one | $k + 1$ | $129$ | $6$ | $2789$ | $2789k + 2660$ |
| 37 | 2924 | 68 | 2789 | two | $3$ | $65k + 62$ | $3$ |  | $65$ |
| 38 | 129 | 3 | 124 | two | $1$ | $26k + 25$ | $1$ |  | $26$ |
| 39 | 215 | 5 | 211 | one | $k + 1$ | $1$ | $43$ | $54$ | $54k + 53$ |
| 40 | 430 | 10 | 341 | one | $3$ | $1$ | $29k + 23$ | $29$ | $86$ |
| 41 | 129 | 3 | 127 | two | $2$ | $k + 1$ | $13$ |  | $1$ |
| 42 | 215 | 5 | 171 | one | $1$ | $1$ | $44k + 35$ | $44$ | $43$ |

# What it does not present as proved

- Every n in the 18900 classes that the identities leave is solvable [residual-class]: open
- Every n at least 2 is solvable [main]: open
