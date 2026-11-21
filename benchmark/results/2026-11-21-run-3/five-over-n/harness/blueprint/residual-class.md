---
kind: proposition
title: The class 1 modulo 278460
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ is [[solvable]].

## Proof
Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{278460}$. Since $278460 = 102 \cdot 2730$, the number
$n - 1$ is divisible by $2730$, that is $n \equiv 1 \pmod{2730}$. Let $k$ be the residue of $n$ modulo 23.

1. *$k \notin \{1, 4, 6, 12\}$.* Then $n \ge 2$, $n \equiv 1 \pmod{2730}$ and
   $n \not\equiv 1, 4, 6, 12 \pmod{23}$. These are the hypotheses of [[layer-23]], so $n$ is solvable.

2. *$k \in \{1, 4, 6, 12\}$.* Then $n \ge 2$, $n \equiv 1 \pmod{278460}$ and $n \equiv 1, 4, 6$ or
   $12 \pmod{23}$. These are the hypotheses of [[residual-23]], so $n$ is solvable.

One of the two cases holds, so $n$ is [[solvable]].

## Notes
The proof is bookkeeping. It splits the class into the part that identities reach after one more prime, 23,
and the rest: the first is a proved statement ([[layer-23]], eighteen identities and the multiples of 23),
the second is the statement on the residues $1, 4, 6, 12$ modulo 23 ([[residual-23]]). Of the 22 classes
modulo $6404580 = 278460 \cdot 23$ inside this class that are coprime to 23, the layer covers 18 and
[[residual-23]] keeps 4. That statement is split in the same way modulo 19: a proved layer
([[layer-19]]) and a conjecture on eighteen classes modulo $121687020 = 278460 \cdot 23 \cdot 19$
([[residual-19]]), which is now the crux of the route. Until that conjecture is proved this statement is
not proved.

Why the class resists as a whole: an identity valid on a whole class $n \equiv r \pmod M$ is an instance of
the divisor-pair lemma in which $d_1, d_2$ are polynomial divisors of $n x$, and the search over these
instances (`code/explore_identities.py`, all $a \le 300$ and one class with $a = 929$) finds one for every
class coprime to $278460$ except the class of 1. For the class of 1 modulo any $M$ there is none, and this is
a theorem: A. Schinzel, "On sums of three unit fractions with polynomial denominators", Funct. Approx.
Comment. Math. 28 (2000), 187-194, Theorem 2, p. 188 (read in full;
`refs/schinzel-2000-polynomial-denominators.md`): for integers $m, a, b$ with $a > 0$ and $m > 3b > 0$ there
are no polynomials $F_1, F_2, F_3 \in \mathbb{Z}[x]$ with positive leading coefficients and
$\dfrac{m}{ax + b} = \dfrac1{F_1(x)} + \dfrac1{F_2(x)} + \dfrac1{F_3(x)}$. With $m = 5$ the hypothesis forces
$b = 1$, so it is exactly the class of 1 that is excluded, for every modulus $a$. (The identities on this
route have integer-valued polynomials whose coefficients need not be integers, for example $y$ contains the
factor $(16 + 35t)(1 + t)/2$ for $n = 16 + 35t$; substituting $t = Nu$ for a common denominator $N$ gives
integer coefficients and the class of 1 modulo $aN$, so these are excluded too. This remark is mine, not
Schinzel's.) His Theorem 1, the obstruction for every class $b \bmod a$ with $b$ a quadratic residue, is
stated for $4 \mid m$ only, and its analogue for $m = 5$ is false: the class $31 \bmod 45$ contains
$121 = 11^2$ and has the identity $x = 8 + 9t$, $y = nx(1+t)$, $z = n(1+t)$ for $n = 31 + 45t$. So for $5/n$
the only class known to be out of reach of identities is the class of 1.

The conjecture has been checked by computation far beyond anything an identity gives: for
$3 < n < 1{,}057{,}438{,}801$ by Stewart (Corollary 4.1 of the section cited in the notes of the theorem on
the classes outside 1 modulo 278460; read only in fragments, and the proof is only outlined there), and up to
$10^{18}$ according to C. Pomerance and A. Weingartner, "Exceptions to the Erdős-Straus-Schinzel conjecture",
arXiv:2511.16817v2, Section 6 (`refs/pomerance-weingartner-2026-exceptions.md`). Neither proves a residue
class.

Stewart's fragments also say what he found inside the class, writing $n = 278460K + 1$: for $p = 11$ only
$K \equiv 0, 4, 5, 6, 7, 8$ resist, for $p = 19$ only $K \equiv 0, 2, 3, 7, 8, 12, 14$, for $p = 23$ only
$K \equiv 0, 12, 18, 20, 22$, and for $p = 5$ (that is, modulo 25) only $K \equiv 0, 2, 3 \pmod 5$. The counts
for 11 and 19 agree with the search below; for 23 the layer proved here leaves one class fewer
($K \equiv 22$, that is $n \equiv 2 \pmod{23}$, has an identity). The case $p = 5$ shows that higher powers
of the primes already used are worth a layer too.

Which further modulus removes most of the class (exploration, `code/explore_layers_next.py`, all
$a \le 20000$; counted among the classes coprime to the new modulus): 23 leaves 4 of 22 classes, 43 leaves
13 of 42, 29 leaves 10 of 28, 19 leaves 7 of 18, 47 leaves 25 of 46, 49 (in place of 7) leaves 4 of 7,
37 leaves 21 of 36, and each of 11, 25 (in place of 5), 31 and 41 leaves six tenths. The moduli 8, 27, 169
and 289 in place of 4, 9, 13 and 17 give nothing new for $a \le 400$. That is why the layer for 23 was taken
first; the layers for the other moduli are continued inside [[residual-23]], beginning with 19.
