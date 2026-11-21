---
kind: lemma
title: A polynomial identity for 5/n with n linear is of type one or of type two, or all three denominators are multiples of n
uses: [type-one, type-two]
---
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

## Proof
The ring $\mathbb{Q}[k]$ is a principal ideal domain, so greatest common divisors exist, every irreducible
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

## Notes
The polynomials $c_1, c_2, q, s, t$ have rational coefficients and need not take integer values; the lemma is
about the shape of the identity only. In the other direction the two lemmas "Solutions of type one" and
"Solutions of type two" turn such parameters, when they are positive integers, into a solution; the formulas
for $x, y, z$ here are the ones in their notes.

Case (0) occurs: $n = 2k$, $x = k$, $y = k$, $z = 2k$ ($\lambda = \frac12, \frac12, 1$) is the identity for
even $n$. With $n = Wk + \rho$ taking the value $1$ at an integer $k$ it cannot occur with integer-valued
$x, y, z$, since then $\lambda_1, \lambda_2, \lambda_3$ would be positive integers with reciprocals summing
to $5$.
