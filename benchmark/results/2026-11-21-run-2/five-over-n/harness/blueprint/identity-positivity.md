---
kind: lemma
title: In a polynomial identity of type one or two the parameters are positive wherever n is positive
uses: [type-one, type-two]
---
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

## Proof
We write $\deg f$ for the degree and $\operatorname{lc} f$ for the leading coefficient of a non-zero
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

## Notes
The proof also lists all polynomial identities of the two types with $n$ of degree $1$: up to the symmetries
($c_1 \leftrightarrow c_2$ in type two, $c_2 \leftrightarrow s$ in type one) there are three shapes of type two
($q$ of degree $1$; $c_2$ of degree $1$ with $s$ constant; $c_2$ and $s$ of degree $1$) and four of type one
($c_1$ and $s$ of degree $1$; $q$ of degree $1$ with $t$, $s$ constant; $q$, $t$, $s$ of degree $1$; $c_2$ of
degree $1$ with $s$, $t$ of degree $2$). These are the seven one-parameter families that the search in
`code/famlib.py` enumerates; the degree count that was only a remark before is the argument around (4) and
the two impossibility steps for type two.

Why it matters: the positivity is what makes an identity hold for *every* positive member of its residue
class, down to the smallest one - which is how the class of $1$ is excluded in the theorem "No polynomial
identity covers a residue class that contains 1".

`python3 code/explore_obstruction.py` looked for a counterexample (an identity with a parameter that is not
positive at some $k$ with $n(k) \ge 1$) among all identities with linear parameters in a box of small
coefficients, among the quadratic ones, and among the candidates of `code/famlib.py`; it found none. That is
a test, not part of the proof.
