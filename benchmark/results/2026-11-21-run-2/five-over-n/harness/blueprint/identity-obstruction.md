---
kind: theorem
title: No polynomial identity covers a residue class that contains 1
uses: [solvable]
---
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

## Proof
**(a)** Let $x, y, z$ be a polynomial identity for the class of $\rho$ modulo $W$.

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

## Notes
**What it says about this project.** Every theorem `mod_M_r` proved here is a finite case distinction whose
cases are polynomial identities in the sense above (the rows of the tables are identities of type one or two
with integer polynomials, and the identities for the multiples of a prime are of the kind
$x = \lambda_1 n$, $y = \lambda_2 n$, $z = \lambda_3 n$ in the variable $k = n/p$). By (c) a proof of this
kind can never show that every $n \ge 2$ in the class of $1$ modulo $M$ is solvable, for any $M$: the class of
$1$ modulo the least common multiple of all moduli involved is always left over. So with this method, and
whatever primes are added, at least one residue class coprime to $L$ stays without a theorem - the class of
$1$ modulo $L$ - and the open conjecture "Every n that is 1 modulo 278460 and in one of 35 classes modulo
54625 is solvable" cannot be finished by further identities: its class $1$ modulo $54625$ needs an argument
of another kind, one that is not a finite list of polynomial identities.

**Why the class of 1.** The reason is (a): a polynomial identity cannot have exceptions among the positive
members of its class, and $1$ is not solvable because $5 > 1 + 1 + 1$. The mechanism in Step 2 is that the
largest real zero of the denominators can only sit where $n \le 0$: to the right of it all three unit
fractions are positive, and one of them would be unbounded while $5/n$ stays bounded. Quadratic residues play
no part: squares are reached by identities (for example $n \equiv 4 \pmod 9$), and the only obstruction
proved here is the class of $1$ itself.

**What it does not show.** Nothing about the other $34$ classes of the open conjecture, which do not contain
$1$ modulo $3042175500$: for them no obstruction is known, only that the search has not closed them. Nothing
about arguments that are not finite lists of polynomial identities. The proof of (a) uses of $n$ only that it
is increasing, and of the numerator $5$ only that it is positive; (b) uses $5 > 3$.

**History of the proof.** The first proof of (a) went through the classification of all polynomial
identities (the lemmas "A polynomial identity for 5/n with n linear is of type one or of type two, or all
three denominators are multiples of n" and "In a polynomial identity of type one or two the parameters are
positive wherever n is positive") and was reviewed in that form. Its referee pointed out the direct argument
of Step 2, which needs no classification; the proof above is that argument written out. The two lemmas stay
in the blueprint for what they say about the shape of the identities.

The statement was tested before it was proved: `python3 code/explore_obstruction.py 3 5 1500` enumerates
identities of both types with small coefficients (constant terms of either sign), quadratic ones, and the
candidates of `code/famlib.py` for the moduli $5m$, $m \le 1500$, and some large ones - about $1.2$ million
identities; none is for a class containing $1$, and none has a non-positive parameter at a $k$ with
$n(k) \ge 1$.
