# 5/n as a sum of three unit fractions — results

Notation: $n \ge 2$ is *solvable* if $5/n = 1/x + 1/y + 1/z$ with positive integers $x,y,z$.

**Status in one paragraph (after session 8, the last one; the Lean results are those of session 4).** Proved in Lean (69 theorems `mod_M_r`, least common multiple of
the moduli $L_5 = 32\,022\,900 = 2^2\cdot 3^2\cdot 5^2\cdot 7\cdot 13\cdot 17\cdot 23$): every $n \ge 2$ is solvable
except possibly those in **6 residue classes modulo $L_5$**, namely $n \equiv 1 \pmod{278460}$ with
$(n \bmod 23,\ n \bmod 25) \in \{(1,1), (1,6), (1,21), (4,1), (4,21), (6,21)\}$ (Statement 13; the whole cover is
one Lean theorem, `FiveOverN.solvable_or_open`). Share of all residue classes proved:
$32022894/32022900 = 0.99999981$. Share of the classes coprime to $L_5$ ("primes"):
$6082554/6082560 = 0.99999901$. The conjecture itself stays open, and so do these 6 classes.
(Until session 3 the modulus was $L = L_5/5 = 6\,404\,580$ with 64 theorems and 3 open classes, shares
$0.99999953$ and $0.99999753$: Statement 5. In this file $L$ always means $6\,404\,580$ and $L_5 = 5L$.)

What is machine-checked: Statements 1, 2, 5, 8, 8b, 12, 12c and 13, and the six class lemmas of Statement 14 (c)
(Lean 4.33.1, no Mathlib; the only axioms used
are `propext`, `Classical.choice`, `Quot.sound`; checked with `#print axioms` for every theorem `mod_M_r` by
`work/score.py --axioms`, and for the lemmas of Statements 8, 12, 12c, 13, 14 by `work/AxiomCheckAnchors.lean`).
Statements 3, 4, 6, 7, 9, 10, 11, 14 (a), (b), (d), (e), 15 (a), (b), (e), 16 (a), (c), 17 (a) and the Remark are proved here on paper; they explain where the
Lean theorems come from and why the open classes resist, but the Lean results do not depend on them.
Statements 14 (c), 15 (c), (d), 16 (b), 17 (b) and the boxed list after Statement 10 are computer-assisted (enumeration programs
in `work/`, not formalised); the corollaries 16 (c), (d) and 17 (c), (d), (e) are paper deductions from these
computations.

Session 8 (the last) added **no new result** `mod_M_r` and did not change the Lean project (it builds; all 69
theorems pass the statement and axiom check; scores unchanged: $32022894/32022900$ and $6082554/6082560$). It
added **Statement 17**, which extends Statement 16 from the classes with $n \equiv 1 \pmod{23}$ to all open
classes: a class through an integer point $u$ of the 5-adic tree is now allowed any residue $\rho$ (prime to
$m$) at its cofactor $m$, all seven families get explicit level bounds (17 (a)), and a finite computation
(17 (b)) shows: **for each of the 13 classes modulo $25L$ that are not proved — in particular for each of the
six open classes modulo $L_5$ — and every $K$ there is an explicit integer in the class that lies in no class
of Statement 4 with modulus dividing $5^K L_5$** (17 (c)). So subdividing by powers of 5 can never finish any of
the open classes; a proof needs a new prime or a higher power of $2, 3, 7, 13, 17$ or $23$. And one such
factor is not enough either (17 (f), a survey over all primes $Q \le 61$, $Q \ne 5$, which includes one more
power of each of $2, 3, 7, 13, 17, 23$): **no open class is covered by classes of Statement 4 whose moduli all
divide $5^K\cdot Q\cdot L_5$** — in particular not with $23^2$, and for the classes $(4,1)$, $(4,21)$ not with
the prime 29 (17 (e): the point $n \equiv 5 \bmod 29$ stays unreached), although Statement 8b proves their part
$n \equiv 1 \pmod{29}$. For $(6,21)$, $(4,21)$, $(4,1)$, 17 (d) lists what any finite cover must contain: a
modulus divisible by $23^2$, or a class with $23 \,\|\, M$ and a cofactor beyond the tested ranges, or (for the
residue 4) the class of Statement 8b. Whether the open classes can be proved by congruence identities at all
remains open.

Session 7 added **no new result** `mod_M_r` and did not change the Lean project (it builds; all 69 theorems
pass the statement and axiom check, the scores are unchanged). It added **Statement 16**, the first statement
here that excludes a whole kind of proof for an open class other than the class of 1: at an *integer* point $u$
of the 5-adic tree, a class with cofactor $m$ can only exist at levels $5^v \le 26u^4m^4$ (16 (a), paper proof:
the parameter $d$ or $k$ of the class is then one explicit number $R$, and $R$ must divide a number that does
not grow with the level). With a finite computation for $u = 6, 21$ (16 (b)) this gives 16 (c): **the open
classes $(1,6)$ and $(1,21)$ cannot be proved by subdividing by powers of 5 alone** — for every $K$ there is an
explicit integer $n_K$ in the class that lies in no class of Statement 4 with modulus dividing $5^K\cdot L_5/25$;
any proof by congruence identities must contain a class of modulus $5^vm$ with $v \ge 10$, $m > 1\,000\,000$ and
$m$ divisible by a prime $\ge 31$ or by one of $2^4, 3^4, 7^2, 11^2, 13^2, 17^2, 19^2, 23^2, 29^2$. Whether such a
class exists is open; the heuristic of 15 (e) says no. The same holds for the parts $n \equiv 26, 51, 76, 101
\pmod{125}$ of the class $(1,1)$ (16 (d)): none of the seven residues modulo 125 left open by Statement 12 (a)
for $n \equiv 1 \pmod{23}$ can be proved with moduli dividing $5^KL_5$.

Session 6 added **no new result** `mod_M_r` and did not change the Lean project (it builds; all 69 theorems
pass the statement and axiom check). It added **Statement 15**: two sharper search regions — for family Id the
bound $mts \le \frac45P$ (15 (a)), for family Ib a divisor identity that brings the enumeration at level $5^v$
from about $5^{2v}$ to about $5^{1.5v}$ steps (15 (b)) — and with them the complete lists of the
$\{5\}$-anchored classes of all seven families at the levels $5^8$ and $5^9$ (15 (c)). Consequence (15 (d)):
**any proof of the open classes $(1,6)$ or $(1,21)$ by finitely many congruence identities must use a modulus
divisible by $5^{10} = 9\,765\,625$** (session 5: $5^8$); the level $5^{10}$ was computed too, by one of the two
enumerations only, and would give $5^{11}$. C8 has the data: after level $5^9$, $75.6\,\%$ of the
5-adic ball above $21 \bmod 125$ (and above $6 \bmod 125$) is still reached by nothing, and the levels $5^8$,
$5^9$, $5^{10}$ together cover less than $0.3\,\%$ of it. Statement 15 (e) turns "the residue $u$ is reached at
level $5^v$" into the divisibility of $1 + 5^ew'X'^2$ by one explicit number. That the tree never closes
remains unproved.

Session 5 added **no new result** `mod_M_r` (the scores are those of session 4) and did not change the modulus.
It added **Statement 14**: for the prime 5 the question "which residues can be reached by an identity that is
$\equiv 1$ at all other primes" is reduced to family Ib (14 (a)), the Ib classes are parametrised by triples of
integers in an explicit box (14 (b)), and with this the complete lists of the $\{5\}$-anchored classes of all
seven families were computed up to the level $5^7$ (14 (c)). Consequence (14 (d)): **any proof of the open
classes $(1,6)$ or $(1,21)$ by finitely many congruence identities must use a modulus divisible by
$5^8 = 390625$**, whatever other primes are used. By-product: six new class lemmas in Lean, among them
"every $n \equiv 176$ or $451 \pmod{625}$ is solvable". C7 has the data for the deeper levels and the precise
counting problem whose solution would show that these classes cannot be proved by this method at all.

Session 4 added **five results** `mod_25_11`, `mod_25_16`, `mod_3450_2881`, `mod_12075_7456`, `mod_36225_20476`
(file `lean/FiveOverN/Level25.lean`; four of them were lemmas of sessions 2 and 3 under other names, the class
$7456 \bmod 12075$ is new) and the theorem `solvable_or_open` (file `Cover.lean`), which replaces the sieve
behind "these classes cover everything else" by a Lean proof: **Statement 13**. It also extended the comparison
of moduli (C6). The enlargement $L \to 5L$ was avoided by sessions 1–3; the reasons for doing it now, and how to
undo it, are in Statement 13 and in `NOTES.md`.

Session 3 added no new result `mod_M_r`: the scores stayed those of session 1. It added
**Statement 11** (every anchored class, evaluated at $n = 1$, is a solution of $5/P^e = 1/x+1/y+1/z$ in positive
integers, $e \le 3$; hence for *every* base $P$ — prime powers, several primes, multiples of 5 — only finitely many
anchored classes exist), **Statement 12** (machine-checked: an unsolvable $n$ has
$n \bmod 125 \in \{1, 26, 51, 76, 101, 6, 21\}$; and in the open class with residue 6 modulo 23 everything is
solvable except the branch $n \equiv 21 \bmod 125$ — these are lemmas outside the scoring format, because their
moduli do not divide $L$), and the computations C5 (complete lists of the anchored classes of three families at
the levels 25, 125, 625: the branch $n \equiv 21 \bmod 125$ is reached only in its lift 396 mod 625).

Session 2 added no new result `mod_M_r`: the scores stayed those of session 1. It added Statements 7–10 and the
computations after them. Together they say *why* the two non-trivial open classes resist: each is open
only because $L$ lacks a factor — $5^2$ for the residue 6 modulo 23, the prime 29 for the residue 4 (Statement 8,
machine-checked) — and these are the *only* single identities that reach them (Statements 9, 10 plus finite
enumerations, computer-assisted). It was also checked that $L$ is the best modulus among all multiples
$278460\cdot k$ with $k \le 50$.

## Statement 1 (Type II identity; Lean: `FiveOverN.typeII`)

Let $n, w, Y, Z, h, k$ be positive integers with
$$Y + Z = hk, \qquad n + k = 5wYZ .$$
Then $\dfrac5n = \dfrac1{wYZ} + \dfrac1{nwhY} + \dfrac1{nwhZ}$.

*Proof.* $\dfrac1{nwhY} + \dfrac1{nwhZ} = \dfrac{Y+Z}{nwhYZ} = \dfrac{k}{nwYZ}$, hence the right side is
$\dfrac{n + k}{nwYZ} = \dfrac{5wYZ}{nwYZ} = \dfrac5n$. ∎

## Statement 2 (Type I identity; Lean: `FiveOverN.typeI`)

Let $n, w, X, Y, h, k$ be positive integers with
$$X + Y = hk, \qquad nk + 1 = 5wXY .$$
Then $\dfrac5n = \dfrac1{whX} + \dfrac1{whY} + \dfrac1{nwXY}$.

*Proof.* $\dfrac1{whX} + \dfrac1{whY} = \dfrac{X+Y}{whXY} = \dfrac{k}{wXY}$, hence the right side is
$\dfrac{nk + 1}{nwXY} = \dfrac{5wXY}{nwXY} = \dfrac5n$. ∎

## Statement 3 (for prime n there is nothing else)

Let $n \ne 5$ be prime and $5/n = 1/x + 1/y + 1/z$ with positive integers. Then, after permuting $x,y,z$,
$(x,y,z)$ is the triple of Statement 1 or the triple of Statement 2 for suitable positive integers
$w, Y, Z, h, k$ (resp. $w, X, Y, h, k$) satisfying the two equations there.

*Proof.* Clearing denominators, $5xyz = n(xy+yz+zx)$. As $n \nmid 5$, $n$ divides one of $x,y,z$. It does not
divide all three: otherwise $x = nx'$ etc. and $5 = 1/x' + 1/y' + 1/z' \le 3$.

*Case II: $n$ divides exactly two, say $y = ny'$, $z = nz'$, $n \nmid x$.* The equation becomes, after division by
$n^2$,
$$5xy'z' = x(y'+z') + ny'z'. \tag{1}$$
Let $g = \gcd(y',z')$, $y' = gY$, $z' = gZ$ with $\gcd(Y,Z) = 1$. Dividing (1) by $g$:
$$5xgYZ = x(Y+Z) + ngYZ. \tag{2}$$
So $YZ \mid x(Y+Z)$; since $\gcd(YZ, Y+Z) = 1$, $YZ \mid x$; write $x = wYZ$. Dividing (2) by $YZ$:
$$5wgYZ = w(Y+Z) + ng. \tag{3}$$
So $w \mid ng$. As $n$ is prime and $n \nmid x$, $\gcd(w,n) = 1$, hence $w \mid g$; write $g = wh$. Dividing (3) by
$w$: $5whYZ = (Y+Z) + nh$. So $h \mid Y+Z$; write $Y + Z = hk$. Dividing by $h$: $5wYZ = k + n$. And
$x = wYZ$, $y = ngY = nwhY$, $z = nwhZ$.

*Case I: $n$ divides exactly one, say $z = nz'$, $n \nmid x$, $n \nmid y$.* After division by $n$:
$$5xyz' = xy + nz'(x+y). \tag{4}$$
Let $g = \gcd(x,y)$, $x = gX$, $y = gY$ with $\gcd(X,Y) = 1$. Dividing (4) by $g$:
$$5gXYz' = gXY + nz'(X+Y). \tag{5}$$
So $XY \mid nz'(X+Y)$; since $\gcd(XY, X+Y) = 1$ and $\gcd(XY, n) = 1$ ($n$ prime, $n \nmid x$, $n\nmid y$),
$XY \mid z'$; write $z' = wXY$. Dividing (5) by $XY$:
$$5gwXY = g + nw(X+Y). \tag{6}$$
So $w \mid g$; write $g = wh$. Dividing (6) by $w$: $5whXY = h + n(X+Y)$. So $h \mid n(X+Y)$; $n \nmid h$ because
$h \mid x$; hence $h \mid X+Y$; write $X+Y = hk$. Dividing by $h$: $5wXY = 1 + nk$. And $x = whX$, $y = whY$,
$z = nz' = nwXY$. ∎

## Statement 4 (the seven one-parameter families of residue classes)

In each case below, every positive integer $n$ in the stated set is solvable.

* **IIa.** $Y, Z, h, k \ge 1$ with $Y + Z = hk$: every $n \equiv -k \pmod{5YZ}$.
  Use Statement 1 with $w = (n+k)/(5YZ)$.
* **IIb.** $w, Y, k \ge 1$: every $n \equiv -k - 5wY^2 \pmod{5wYk}$.
  Use Statement 1 with $h = (n + k + 5wY^2)/(5wYk)$ and $Z = hk - Y$. Indeed
  $5wYZ = 5wYk\,h - 5wY^2 = n + k$; this is positive, so $Z \ge 1$.
* **IIc.** $w, Y, h \ge 1$, $M = 5wYh - 1$: every $n \equiv -5wY^2 \pmod{M}$.
  Use Statement 1 with $k = (n + 5wY^2)/M$ and $Z = hk - Y$. Indeed
  $5wYZ = (M+1)k - 5wY^2 = Mk + k - 5wY^2 = n + k$; this is positive, so $Z \ge 1$.
* **Ia.** $X, Y, h, k \ge 1$ with $X + Y = hk$: every $n$ with $nk \equiv -1 \pmod{5XY}$.
  Use Statement 2 with $w = (nk+1)/(5XY)$.
* **Ib.** $w, X, d, k \ge 1$ with $dk = 1 + 5wX^2$: every $n \equiv -d \pmod{5wX}$.
  Use Statement 2 with $h = (n+d)/(5wX)$ and $Y = hk - X$. Indeed
  $5wXY = 5wX\,h\,k - 5wX^2 = (n+d)k - (dk - 1) = nk + 1$; this is positive, so $Y \ge 1$.
* **Ic.** $w, h, c \ge 1$ and $X_0$ with $c \mid 1 + 5wX_0^2$: every $n = 5whX - c > 0$ with $X \equiv X_0 \pmod c$, i.e.
  every positive $n \equiv 5whX_0 - c \pmod{5whc}$.
  Use Statement 2 with this $X$, $k = (1 + 5wX^2)/c$ (an integer since $X \equiv X_0 \bmod c$) and $Y = hk - X$. Indeed
  $nk + 1 = 5whXk - ck + 1 = 5whXk - 5wX^2 = 5wX(hk - X) = 5wXY$; this is positive, so $Y \ge 1$.
* **Id.** $X, h, c \ge 1$ and $w_0$ with $c \mid 1 + 5w_0X^2$: every $n = 5wXh - c > 0$ with $w \equiv w_0 \pmod c$, i.e.
  every positive $n \equiv 5w_0Xh - c \pmod{5Xhc}$.
  Use Statement 2 with this $w$, $k = (1 + 5wX^2)/c$ and $Y = hk - X$; the computation is the same as in Ic.

*Proof.* In each case the quantities named are positive integers and satisfy the two equations of
Statement 1 or 2, by the computation shown. ∎

For $n = Mq + r$ in such a class, the parameters are polynomials in $q$ with non-negative integer coefficients:
linear in all families except Ic, where $X$ is linear and $k$, $Y$ are quadratic. This is how the Lean proofs are
generated (`work/gen.py`): each `mod_M_r` substitutes $n = Mq + r$ and applies `typeII` or `typeI` to explicit
polynomials, the side conditions being closed by `omega` (linear case) or `grind` (Ic).

**Remark (why exactly these seven; not machine-checked, used only as a guide for the search).**
Suppose $n = Mq + r$ and the parameters are polynomials in $q$ with positive leading coefficients; write
$a, b, e, c, d$ for the degrees of $w$, $Y$, $Z$, $h$, $k$ (type II) resp. $w$, $X$, $Y$, $h$, $k$ (type I).

*Type II.* $n + k = 5wYZ$ and $Y + Z = hk$ give $a + b + e = \max(1, d)$ and $c + d = \max(b, e)$.
If $d \ge 2$: $c + d = \max(b,e) \le b + e = d - a$, so $a = c = 0$ and one of $Y, Z$ is constant, say $Y$; then
$n = 5wYZ - (Y+Z)/h = Z(5wY - 1/h) - Y/h$ has degree $e = d \ge 2$ since $5wYh \ne 1$: impossible.
So $d \le 1$ and exactly one of $w, Y, Z$ is linear. $w$ linear: $c = d = 0$, IIa. $Z$ (or symmetrically $Y$) linear:
$c + d = 1$, giving IIb ($h$ linear) and IIc ($k$ linear).

*Type I.* $nk + 1 = 5wXY$ and $X + Y = hk$ give $1 + d = a + b + e$ and $c + d = \max(b,e)$; by symmetry let
$b \le e$, so $e = c + d$ and $a + b + c = 1$. Substituting $Y = hk - X$ gives the key identity
$$k\,(5wXh - n) = 1 + 5wX^2. \tag{7}$$
(i) $c = 1$ ($h$ linear, $w, X$ constant): by (7) $k$ divides a constant, so $k$ is constant: Ib.
(ii) $a = 1$ ($w$ linear, $X, h$ constant): the right side of (7) is linear, so either $k$ is constant, and then
$5wXh - n$ is linear, $Y = hk - X$ constant: Ia; or $k$ is linear and $5wXh - n = c_0$ is a positive constant: Id.
(iii) $b = 1$ ($X$ linear, $w, h$ constant, and $e = d \ge 1$): the right side of (7) is an irreducible quadratic in $X$
(it has no real root), so it is not a product of two linear polynomials; hence $k$ is quadratic and
$5wXh - n = c_0$ constant: Ic.
So a search over IIa, IIb, IIc, Ia, Ib, Ic, Id is exhaustive for residue classes obtainable from one polynomial
identity of the shapes of Statements 1 and 2 (which by Statement 3 are the only shapes for prime $n$).

(Ic and Id were missed in the first version of the search; without them three classes modulo 278460 stay open
instead of one.)

## Statement 5 (main result; Lean: the theorems `FiveOverN.mod_M_r`)

Let $L = 6\,404\,580 = 2^2\cdot 3^2\cdot 5\cdot 7\cdot 13\cdot 17\cdot 23$. Every integer $n \ge 2$ with
$$n \bmod L \notin \{1,\ 5012281,\ 5569201\}$$
is solvable. Equivalently: if $n \ge 2$ is not solvable then $n \equiv 1 \pmod{278460}$
($278460 = 2^2 3^2\cdot 5\cdot 7\cdot 13\cdot 17$) and $n \bmod 23 \in \{1, 6, 4\}$ (in the order of the three classes).

In particular every $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$ is solvable (the result attributed to
B. M. Stewart, 1964).

(This is the result of session 1, with the 64 theorems listed below. Statement 13 is stronger; Statement 5 is
kept because the later statements refer to its three classes.)

*Proof.* The following residue classes $r \bmod M$ are each proved solvable in Lean as theorem `mod_M_r`
(files `lean/FiveOverN/Results.lean`, `Primes.lean`, `Gen000.lean`). That they cover every residue modulo $L$
except the three listed is a finite check: a sieve (6404577 of 6404580 classes covered; of the 1216512 classes
coprime to $L$, 1216509 are covered), and since session 4 also a consequence of the Lean theorem of
Statement 13 (the six residues there reduce modulo $L$ to $1, 5569201, 5012281$).

Multiples of the primes dividing $L$ (each from one explicit solution of $5/p$, scaled):
`mod_2_0` ($5/2 = 1/1+1/1+1/2$), `mod_3_0` ($1/1+1/2+1/6$), `mod_5_0` (given), `mod_7_0` ($1/2+1/5+1/70$),
`mod_13_0` ($1/3+1/20+1/780$), `mod_17_0` ($1/4+1/23+1/1564$), `mod_23_0` ($1/5+1/58+1/6670$).

Classes from Statement 4, with the parameters as polynomials in $q$ ($n = Mq + r$); type II refers to
Statement 1 with $(w, Y, Z, h, k)$, type I to Statement 2 with $(w, X, Y, h, k)$:

<!-- CLASS_TABLE_BEGIN -->
| M | r | type | w | Y (II) / X (I) | Z (II) / Y (I) | h | k |
|---|---|---|---|---|---|---|---|
| 4 | 3 | II | 1 | 1 | q+1 | 1 | q+2 |
| 5 | 2 | I | 2q+1 | 1 | 1 | 1 | 2 |
| 5 | 3 | II | q+1 | 1 | 1 | 1 | 2 |
| 5 | 4 | II | q+1 | 1 | 1 | 2 | 1 |
| 9 | 4 | II | 1 | 1 | 2q+1 | 2 | q+1 |
| 9 | 7 | II | 1 | 2 | q+1 | 1 | q+3 |
| 14 | 9 | II | 1 | 1 | 3q+2 | 3 | q+1 |
| 14 | 11 | II | 1 | 3 | q+1 | 1 | q+4 |
| 14 | 13 | II | 3 | 1 | q+1 | 1 | q+2 |
| 15 | 11 | II | q+1 | 1 | 3 | 1 | 4 |
| 34 | 27 | II | 1 | 7 | q+1 | 1 | q+8 |
| 34 | 29 | II | 1 | 1 | 7q+6 | 7 | q+1 |
| 34 | 33 | II | 7 | 1 | q+1 | 1 | q+2 |
| 35 | 26 | I | 4q+3 | 1 | 7 | 2 | 4 |
| 35 | 31 | II | q+1 | 1 | 7 | 2 | 4 |
| 39 | 19 | II | 1 | 2 | 4q+2 | 4 | q+1 |
| 39 | 31 | II | 1 | 8 | q+1 | 1 | q+9 |
| 39 | 34 | II | 1 | 1 | 8q+7 | 8 | q+1 |
| 39 | 37 | II | 1 | 4 | 2q+2 | 2 | q+3 |
| 65 | 36 | I | 1 | 13 | 9q+5 | q+2 | 9 |
| 65 | 51 | II | q+1 | 1 | 13 | 1 | 14 |
| 65 | 56 | I | 1 | 13 | 94q+81 | q+1 | 94 |
| 69 | 31 | II | 1 | 7 | 2q+1 | 2 | q+4 |
| 69 | 34 | II | 7 | 1 | 2q+1 | 2 | q+1 |
| 69 | 49 | II | 1 | 2 | 7q+5 | 7 | q+1 |
| 69 | 55 | II | 1 | 14 | q+1 | 1 | q+15 |
| 69 | 64 | II | 1 | 1 | 14q+13 | 14 | q+1 |
| 69 | 67 | II | 7 | 2 | q+1 | 1 | q+3 |
| 85 | 66 | I | 9q+7 | 1 | 17 | 2 | 9 |
| 85 | 76 | II | q+1 | 1 | 17 | 2 | 9 |
| 115 | 51 | I | 1 | 23 | 9q+4 | q+3 | 9 |
| 115 | 61 | I | 1 | 23 | 49q+26 | q+1 | 49 |
| 115 | 66 | I | 1 | 23 | 54q+31 | q+1 | 54 |
| 115 | 86 | I | 4q+3 | 1 | 23 | 6 | 4 |
| 115 | 91 | II | q+1 | 1 | 23 | 1 | 24 |
| 115 | 106 | I | 1 | 23 | 294q+271 | q+1 | 294 |
| 115 | 111 | II | q+1 | 1 | 23 | 6 | 4 |
| 119 | 99 | II | 1 | 2 | 12q+10 | 12 | q+1 |
| 119 | 113 | II | 1 | 12 | 2q+2 | 2 | q+7 |
| 130 | 41 | I | 2 | 13 | 19q+6 | q+1 | 19 |
| 130 | 61 | I | 1 | 26 | 49q+23 | q+1 | 49 |
| 130 | 81 | I | 1 | 26 | 69q+43 | q+1 | 69 |
| 130 | 111 | I | 2 | 13 | 89q+76 | q+1 | 89 |
| 170 | 111 | I | 2 | 17 | 49q+32 | q+1 | 49 |
| 170 | 121 | I | 2 | 17 | 59q+42 | q+1 | 59 |
| 255 | 91 | I | 1 | 51 | 14q+5 | q+4 | 14 |
| 255 | 241 | I | 1 | 51 | 929q+878 | q+1 | 929 |
| 299 | 196 | II | 2 | 10 | 3q+2 | 3 | q+4 |
| 299 | 209 | II | 2 | 3 | 10q+7 | 10 | q+1 |
| 510 | 211 | I | 6 | 17 | 29q+12 | q+1 | 29 |
| 510 | 481 | I | 6 | 17 | 299q+282 | q+1 | 299 |
| 690 | 361 | I | 1 | 69q+43 | 690q²+791q+225 | 2 | 345q²+430q+134 |
| 690 | 421 | I | 6 | 23 | 59q+36 | q+1 | 59 |
| 690 | 631 | I | 6 | 23 | 269q+246 | q+1 | 269 |
| 1190 | 421 | I | 7 | 34q+13 | 1190q²+876q+161 | 1 | 1190q²+910q+174 |
| 1190 | 701 | I | 7 | 34q+21 | 1190q²+1436q+433 | 1 | 1190q²+1470q+454 |
| 1449 | 1324 | II | 1 | 5 | 58q+53 | 58 | q+1 |
<!-- CLASS_TABLE_END -->
∎

## Statement 6 (the class of 1 is never reached by this method)

No family of Statement 4 contains $n = 1$. Hence no theorem obtained from Statement 4 can cover a class
$1 \bmod M$, and with moduli dividing $L$ the share of classes coprime to $L$ reachable by the method is at most
$1 - 1/\varphi(L)$.

*Proof.* Statement 4 holds for every positive $n$ in the class. For $n = 1$ it would give
$5 = 1/x + 1/y + 1/z \le 3$. ∎

## Statement 7 (anchoring lemma: what a complete cover of a class near 1 needs)

*Notation.* For a finite set $S$ of primes and $M \ge 1$ write $M = M_S\,M'$, where $M_S$ is the largest divisor of
$M$ all of whose prime factors lie in $S$. A residue class $c \bmod M$ is *$S$-anchored* if $c \equiv 1 \pmod{M'}$.
For $S = \{p\}$ and $M = pM'$, $p \nmid M'$, we say that the residue $c \bmod p$ is *anchored at $p$ with
cofactor $M'$*.

*Statement.* Let $S$ be a finite set of primes, $N \ge 1$ an integer all of whose prime factors lie in $S$,
$N' \ge 1$ an integer with no prime factor in $S$, and $a$ an integer. Let $c_1 \bmod M_1, \dots, c_m \bmod M_m$ be
residue classes none of which contains the integer 1, and suppose that every integer $n \ge 2$ with
$n \equiv a \pmod N$ and $n \equiv 1 \pmod{N'}$ lies in one of them. Then for every integer $u \equiv a \pmod N$
there is an $i$ such that

* $c_i \bmod M_i$ is $S$-anchored: $c_i \equiv 1 \pmod{M_i'}$;
* $c_i \equiv u \pmod{(M_i)_S}$;
* $(M_i)_S > 1$.

By Statement 6 this applies to any finite set of classes from Statement 4.

*Proof.* Let $Q = \operatorname{lcm}(N, N', M_1, \dots, M_m) = Q_S\,Q'$. By the Chinese remainder theorem there is
$n \ge 2$ with $n \equiv u \pmod{Q_S}$ and $n \equiv 1 \pmod{Q'}$. As $N \mid Q_S$ and $N' \mid Q'$, we get
$n \equiv u \equiv a \pmod N$ and $n \equiv 1 \pmod{N'}$, so $n \equiv c_i \pmod{M_i}$ for some $i$. As
$M_i' \mid Q'$, $c_i \equiv n \equiv 1 \pmod{M_i'}$; as $(M_i)_S \mid Q_S$, $c_i \equiv n \equiv u \pmod{(M_i)_S}$.
If $(M_i)_S = 1$ then $M_i = M_i'$ and $c_i \equiv 1 \pmod{M_i}$, i.e. the class contains 1, which was excluded. ∎

*Corollary 7a (one prime, first power).* Let $p$ be a prime, $L' \ge 1$ with $p \nmid L'$, and $s \not\equiv 1 \pmod p$.
(i) If the set $\{n \ge 2 : n \equiv 1 \pmod{L'},\ n \equiv s \pmod p\}$ is covered by finitely many classes of
Statement 4 whose moduli are not divisible by $p^2$, then $s$ is anchored at $p$ by one of them: one of these
classes is $c \bmod pM'$ with $p \nmid M'$, $c \equiv 1 \pmod{M'}$, $c \equiv s \pmod p$.
(ii) Conversely such a class contains every $n$ with $n \equiv 1 \pmod{M'}$, $n \equiv s \pmod p$; so it covers the
set in (i) as soon as $M' \mid L'$.

*Proof.* (i) is Statement 7 with $S = \{p\}$, $N = p$, $N' = L'$, $a = u = s$: here $(M_i)_S$ is a power of $p$,
greater than 1 and not divisible by $p^2$, so it is $p$. (ii) is the Chinese remainder theorem. ∎

*What this says about Statement 5.* Take $p = 23$, $L' = L_0 = 278460$. All classes modulo $L_0$ except the class of
1 are covered. Hence, with moduli dividing $L = 23L_0$, the uncovered classes are exactly the classes
$n \equiv 1 \pmod{L_0}$, $n \equiv s \pmod{23}$ for which $s$ is **not anchored at 23 with a cofactor dividing
$L_0$** ($s = 0$ is covered by `mod_23_0`). These are $s = 1$ (never anchored, Statement 6), $s = 4$ and $s = 6$.

## Statement 8 (the residue 6 is anchored at 23, with cofactor 1575; Lean: `anchored_36225_20476`)

Every $n \ge 2$ with $n \equiv 1 \pmod{1575}$ and $n \equiv 6 \pmod{23}$ is solvable ($1575 = 3^2\cdot5^2\cdot7$;
the two congruences together say $n \equiv 20476 \pmod{36225}$).

*Proof.* Family Ic of Statement 4 with $w = 1$, $h = 5$, $c = 1449 = 3^2\cdot7\cdot23$, $X_0 = 877$
($1 + 5\cdot 877^2 = 3845646 = 1449\cdot 2654$): for $n = 36225q + 20476$ take
$$X = 1449q + 877,\quad k = 7245q^2 + 8770q + 2654,\quad Y = 5k - X = 36225q^2 + 42401q + 12393,$$
then $X + Y = 5k$ and $nk + 1 = 5XY$, so Statement 2 applies. Machine-checked: `FiveOverN.anchored_36225_20476`
and `FiveOverN.one_mod_1575_six_mod_23` in `lean/FiveOverN/Anchors.lean` (these are lemmas, deliberately not named
`mod_M_r`: as results they would multiply $L$ by 5). ∎

So the class $5012281 \bmod L$ ($n \equiv 1 \bmod L_0$, $n \equiv 6 \bmod 23$) is open only because $5^2 \nmid L$:
its fifth part $n \equiv 1 \pmod{25}$ is covered by Statement 8.

**Statement 8b (the residue 4 is anchored at 23, with cofactor 18270; Lean: `anchored_420210_164431`).**
Every $n \ge 2$ with $n \equiv 1 \pmod{18270}$ and $n \equiv 4 \pmod{23}$ is solvable
($18270 = 2\cdot3^2\cdot5\cdot7\cdot29$; together: $n \equiv 164431 \pmod{420210}$).

*Proof.* Family Ic with $w = 1$, $h = 58$, $c = 1449$, $X_0 = 572$ ($1 + 5\cdot572^2 = 1635921 = 1449\cdot1129$):
for $n = 420210q + 164431$ take $X = 1449q + 572$, $k = 7245q^2 + 5720q + 1129$,
$Y = 58k - X = 420210q^2 + 330311q + 64910$; then $X + Y = 58k$ and $nk + 1 = 5XY$. Machine-checked:
`FiveOverN.anchored_420210_164431`, `FiveOverN.one_mod_18270_four_mod_23` (again lemmas, not results). ∎

So the class $5569201 \bmod L$ ($n \equiv 1 \bmod L_0$, $n \equiv 4 \bmod 23$) is open only because $29 \nmid L$: its
part $n \equiv 1 \pmod{29}$ is covered by Statement 8b.

## Statement 9 (anchored classes have bounded cofactor: families IIa, IIc, Ia, Ib, Id)

Let $P \ge 2$ and $M' \ge 1$ be coprime, and let $c \bmod PM'$ be a class of Statement 4 with
$c \equiv 1 \pmod{M'}$ (in the notation of Statement 7: $S$ = the primes of $P$, $M_S = P$). Then:

* **(a)** family IIc: $M' \mid Y + h$ and $M' \le (2P+2)^2/5 + 1$;
* **(b)** family IIa or Ia, and $5 \nmid P$: $M' \le \tfrac54 P^2 + \tfrac52 P$;
* **(c)** family Ib: $M' \le 2P^2 + 2$;
* **(d)** family Id, and $5 \nmid P$: $M' = AB$ with $B \le \tfrac45P^2 + \tfrac95P$ and $A \le 4PB$, so
  $M' \le 4P\,(\tfrac45P^2 + \tfrac95P)^2$.

So for a fixed base $P$ these five families give only finitely many anchored classes, and all of them can be
listed by a finite search. The families IIb and Ic are treated in Statement 10 (for $P$ prime).

*Proof.* (a) Here $PM' = 5wYh - 1$ and $c \equiv -5wY^2$. Modulo $M'$: $0 \equiv 5wY^2 + 1 \equiv 5wY^2 + 5wYh =
5wY(Y+h)$, and $\gcd(5wY, PM') = 1$, so $M' \mid Y + h$; write $Y + h = aM'$, $a \ge 1$. Let $m = \min(Y,h)$; the
other one is $aM' - m \ge aM'/2$. Then $PM' + 1 = 5wm(aM' - m) \ge 5wm\,aM'/2$ gives $5wma \le 2P + 2$, in
particular $m \le (2P+2)/5$. And $5wm(aM' - m) = PM' + 1$ reads $M'(5wma - P) = 5wm^2 + 1 > 0$, so
$5wma - P \ge 1$ and $M' \le 5wm^2 + 1 \le (2P+2)\,m + 1 \le (2P+2)^2/5 + 1$.

(b) IIa: $PM' = 5YZ$, $Y + Z = hk$, $c \equiv -k$, so $k = aM' - 1$ with $a \ge 1$. Ia: $PM' = 5XY$, $X + Y = hk$,
$c \equiv -1/k$, so again $k \equiv -1 \pmod{M'}$: the same equations with other letters. Take the notation of IIa
and $Y \le Z$ (the class is symmetric in $Y, Z$). As $5 \mid PM'$ and $5 \nmid P$, $M' \ge 5$, so
$k = aM' - 1 \ge \tfrac45 aM'$. With $Z \ge hk/2$: $PM' = 5YZ \ge \tfrac52 Yh\cdot\tfrac45 aM' = 2YhaM'$, so
$Yha \le P/2$. And $PM' = 5Y(h(aM'-1) - Y)$ reads $M'(5Yha - P) = 5Y(Y + h) > 0$, so $5Yha - P \ge 1$ and
$M' \le 5Y^2 + 5Yh \le \tfrac54P^2 + \tfrac52P$.

(c) $PM' = 5wX$, $dk = 1 + 5wX^2 = 1 + PM'X$, $c \equiv -d$. So $d \equiv -1$ and, since $dk \equiv 1$, also
$k \equiv -1 \pmod{M'}$: $d = aM' - 1$, $k = bM' - 1$ with $a, b \ge 1$. Expanding $(aM'-1)(bM'-1) = 1 + PM'X$ and
dividing by $M'$: $abM' = PX + a + b$. Multiplying by $P$ and using $PM' = 5wX$: $X(5wab - P^2) = P(a+b)$. So
$D := 5wab - P^2 \ge 1$, $X = P(a+b)/D$, and
$M' = \dfrac{PX + a + b}{ab} = \Bigl(\dfrac1a + \dfrac1b\Bigr)\Bigl(\dfrac{P^2}{D} + 1\Bigr) \le 2(P^2 + 1)$.

(d) Here $X, h, c, w_0 \ge 1$, $c \mid 1 + 5w_0X^2$ (so $\gcd(c, 5X) = 1$), $PM' = 5Xhc$ and the class is
$5w_0Xh - c$, so $5w_0Xh - c \equiv 1 \pmod{M'}$.
*Splitting $M'$.* Let $q$ be a prime dividing $M'$. If $q \mid c$, then $q \nmid 5X$, and $q \nmid h$ (otherwise
$5w_0Xh - c \equiv 0 \not\equiv 1 \pmod q$). So $M' = AB$ with $B \mid c$, $A \mid 5Xh$, $\gcd(A, B) = 1$; and
$P = P_1P_2$ with $P_1 = 5Xh/A$, $P_2 = c/B$.
*Modulo $A$:* $5w_0Xh \equiv 0$, so $c \equiv -1$: $BP_2 + 1 = As$ with an integer $s \ge 1$.
*Modulo $B$:* $c \equiv 0$, so $5w_0X\cdot h \equiv 1$; and $B \mid 1 + 5w_0X^2$, so $5w_0X\cdot X \equiv -1$. As
$5w_0X$ is invertible modulo $B$, $X \equiv -h$: $X + h = Bt$ with an integer $t \ge 1$.
*Bounds.* Let $m = \min(X, h)$; the other one is $Bt - m \ge Bt/2$. Then
$\tfrac52 mBt \le 5Xh = AP_1 \le (BP_2 + 1)P_1 = BP + P_1 \le 2BP$, so $mt \le \tfrac45P$. Next,
$5m(Bt - m)\,s = AP_1 s = P_1(BP_2 + 1) = BP + P_1$; multiplying by $t$ and subtracting $P(Bt - m)$:
$$(5mts - P)(Bt - m) = Pm + P_1t .$$
The right side is positive and $Bt - m > 0$, so the integer $5mts - P$ is $\ge 1$, hence $Bt - m \le Pm + P_1t$ and
$B \le P_1 + (P+1)m/t \le P + (P+1)\cdot\tfrac45P = \tfrac45P^2 + \tfrac95P$. Finally
$A = 5m(Bt - m)/P_1 \le 5mt\,B \le 4PB$. ∎

For $P = 23$ the bounds in (a), (b), (c) are $461$, $718$, $1060$ (the last is attained: $a = b = D = 1$, $w = 106$,
$X = 46$). So every class of IIa, IIc, Ia, Ib that is anchored at 23 with $23 \,\|\, M$ has modulus at most
$23\cdot1060 = 24380$. For Id the proof of (d) gives a finite search over $(P_1, m, t, B)$ and the two
assignments of $\{m, Bt - m\}$ to $(X, h)$; `work/solve_id.py 23 100000` carries it out: **exactly 16 classes of Id
are anchored at 23** (largest modulus $2\,101\,050 = 23\cdot 91350$), with residues
$2, 3, 8, 9, 11, 12, 13, 16, 17, 18, 19, 21, 22$ modulo 23, and the list agrees with the brute-force enumeration
of all Id classes of modulus $\le 10^5$ (13 classes in both).

*Numerical cross-check of the three bounds (not part of the proof):* `work/check_bounds.py 60000 2 3 7 11 13 17 19
23 29 31 37` compares them with every anchored class of these families with modulus $\le 60000$, for $P = p$,
$p^2$, $p^3$: no violation; the bound (c) is attained for $P = 13, 17, 23$ (cofactors 340, 580, 1060).

## Statement 10 (families IIb and Ic anchored at a prime; the complete list for 23)

Let $p \ne 5$ be a prime and $c \bmod pM'$, $p \nmid M'$, an anchored class ($c \equiv 1 \bmod M'$) of family IIb
(parameters $w, Y, k$; modulus $5wYk$; class $-k - 5wY^2$) or of family Ic (parameters $w, h, c_0, X_0$ with
$c_0 \mid 1 + 5wX_0^2$; modulus $5whc_0$; class $5whX_0 - c_0$). Write $Y$ for $h$ in the case Ic, and $K$ for $k$
resp. $c_0$. Then there are positive integers $A, B, s, t, e$ and a factorisation $p = P_1P_2$ with
$$M' = AB,\quad 5wY = AP_1,\quad K = BP_2,\quad As = BP_2 + 1,\quad Bt = 1 + 5wY^2,\quad Ae = t + P_2,$$
and $D := 5weY - p$ satisfies $D \ge 1$, $sD = P_1(e + pY)$, $D \mid P_1(5we^2 + p^2)$, $D \mid P_1p(1 + 5wY^2)$.
Moreover (R1) $5wY \le P_1$, or (R2) $5we \le P_1p$, or (R3) $(5wY - P_1)(5we - P_1p) \le p(5w + P_1^2)$ with both
factors positive. Hence only finitely many $(w, Y, e)$ occur, and each determines $A, s, t, B, K$.

*Proof.* IIb: anchoring means $M' \mid k + 5wY^2 + 1$. If a prime $q \mid M'$ divides $k$, it divides $5wY^2 + 1$,
so $q \nmid 5wY$. So $M' = AB$ with $B \mid k$, $A \mid 5wY$, $\gcd(A,B) = 1$; put $P_1 = 5wY/A$, $P_2 = k/B$, so
$P_1P_2 = p$. Modulo $A$: $k + 1 \equiv 0$, i.e. $BP_2 + 1 = As$. Modulo $B$: $1 + 5wY^2 \equiv 0$, i.e. $= Bt$.
Ic: $\gcd(c_0, 5wX_0) = 1$. If a prime $q \mid M'$ divides $c_0$, then $q \nmid 5w$, and $q \nmid h$ (else the class
is $\equiv 0 \bmod q$). So $M' = AB$ with $B \mid c_0$, $A \mid 5wh$; $P_1 = 5wh/A$, $P_2 = c_0/B$. Modulo $A$:
$-c_0 \equiv 1$, i.e. $BP_2 + 1 = As$. Modulo $B$: $5wX_0\cdot h \equiv 1$ and $5wX_0 \cdot X_0 \equiv -1$, so
$X_0 \equiv -h$ and $1 + 5wh^2 \equiv 0$, i.e. $= Bt$.
Common part: $5wY^2 = AP_1Y$. From $B = (As - 1)/P_2$ and $Bt = 1 + AP_1Y$: $(As - 1)t = P_2 + ApY$, so
$A(st - pY) = t + P_2 > 0$; put $e = st - pY \ge 1$, so $Ae = t + P_2$. Then $s(Ae - P_2) = st = pY + e$; multiplying
by $P_1$ and using $AP_1 = 5wY$: $s(5weY - p) = P_1(e + pY)$, whence $D \ge 1$. As $D \mid P_1(e + pY)$:
$5we\cdot P_1(e + pY) = P_1(5we^2 + p^2) + P_1pD$ and $5wY\cdot P_1(e + pY) = P_1p(1 + 5wY^2) + P_1D$ give the two
divisibilities. Finally $D \le sD = P_1(e + pY)$ gives $5weY - P_1e - P_1pY \le p$, so
$(5wY - P_1)(5we - P_1p) = 5w(5weY - P_1e - P_1pY) + P_1^2p \le p(5w + P_1^2)$: this is (R3) when (R1), (R2) fail.
Finiteness: in (R1) $w, Y$ are bounded and $D$ divides $P_1p(1 + 5wY^2)$; in (R2) $w, e$ are bounded and $D$ divides
$P_1(5we^2 + p^2)$; in (R3) both factors are $\le p(5w + P_1^2)$, and $(5w - P_1)(5w - P_1p) \le p(5w + P_1^2)$ forces
$5w \le P_1 + P_1p + p$ when $5w > P_1p$. ∎

*The complete list for $p = 23$ (computer-assisted).* `work/solve_iib_ic.py 23 100000` runs through all
$(P_1, w, Y, e)$ allowed by Statement 10, reconstructs the classes and tests the anchoring condition directly (for
Ic with every root $X_0$): **37 classes of IIb and 42 classes of Ic are anchored at 23**, the largest modulus being
$697\,804\,245$. On the common range (moduli $\le 10^5$) the lists coincide with the brute-force enumeration (23 and
27 classes). Together with Statement 9 (IIa, IIc, Ia, Ib: all anchored classes have modulus $\le 24380$ and are in
the brute-force list; Id: 16 classes) this gives:

> **Every residue $2, \dots, 22$ is anchored at 23 (with $23 \,\|\, M$). The residue 6 is anchored by exactly one
> class, that of Statement 8 (modulus 36225), and the residue 4 by exactly one class, that of Statement 8b
> (modulus 420210).**

By Corollary 7a: a finite cover of $\{n \equiv 1 \bmod L', n \equiv 6 \bmod 23\}$ by classes of Statement 4 with
moduli not divisible by $23^2$ must contain the class of Statement 8; so if the moduli divide $23L'$, then
$1575 \mid L'$. In the same way a cover of $\{n \equiv 1 \bmod L', n \equiv 4 \bmod 23\}$ needs $18270 \mid L'$.
This is the reason why exactly the residues 4 and 6 are open for $L = 23\cdot278460$ ($25 \nmid 278460$,
$29 \nmid 278460$). The statement in the box rests on the paper proofs of Statements 9 and 10 and on the three
enumeration scripts (`reach.py`, `solve_id.py`, `solve_iib_ic.py`); it is not formalised.

## Statement 11 (an anchored class is a solution for $n = 1$ with denominators in $S$; finiteness for every base)

Let $c \bmod M$ be a class of Statement 4 (any of the seven families) and $M = P\,M'$ with $\gcd(P, M') = 1$ and
$c \equiv 1 \pmod{M'}$. (So the class is $S$-anchored for $S$ = the primes of $P$; $P \ge 2$ because the class does
not contain 1. $P$ may be a prime power, a product of several primes, and may be divisible by 5.) Evaluate the
non-constant parameters of the family, as given by the formulas of Statement 4, at $n = 1$, and let $x, y, z$ be the
three denominators of the identity of Statement 1 resp. 2 at $n = 1$:
$(x,y,z) = (wYZ,\ whY,\ whZ)$ for type II and $(whX,\ whY,\ wXY)$ for type I. Then:

* **(a)** all parameters are positive rational numbers, and $\dfrac1x + \dfrac1y + \dfrac1z = 5$;
* **(b)** $P^e x,\ P^e y,\ P^e z$ are positive integers, with $e = 1$ for IIa, Ia, IIc, $e = 2$ for IIb, Ib, Id and
  $e = 3$ for Ic. So $(x', y', z') = (P^e x, P^e y, P^e z)$ is a solution in positive integers of
  $$\frac{5}{P^e} = \frac1{x'} + \frac1{y'} + \frac1{z'} ;$$
* **(c)** for every fixed $P \ge 2$ there are only finitely many such classes (in all seven families together).

So the $S$-anchored classes of "level" $P$ — the only classes that can cover anything of the branch that is
$\equiv 1$ outside $S$ (Statement 7) — come, finitely-to-one, from the representations of $5/P$, $5/P^2$, $5/P^3$ as
sums of three unit fractions. (c) extends the finiteness part of Statements 9 and 10 to every base $P$
(Statement 9 (b), (d) needed $5 \nmid P$, Statement 10 needed $P$ prime); it gives no explicit bound.

*Proof.* The formulas of Statement 4 are, with $n$ as the variable:

| family | constants | non-constant parameters |
|---|---|---|
| IIa | $Y, Z, h, k$ ($Y+Z = hk$) | $w = (n+k)/(5YZ)$ |
| IIb | $w, Y, k$ | $h = (n + k + 5wY^2)/(5wYk)$, $Z = hk - Y$ |
| IIc | $w, Y, h$ ($M = 5wYh-1$) | $k = (n + 5wY^2)/M$, $Z = hk - Y$ |
| Ia | $X, Y, h, k$ ($X+Y = hk$) | $w = (nk+1)/(5XY)$ |
| Ib | $w, X, d, k$ ($dk = 1 + 5wX^2$) | $h = (n+d)/(5wX)$, $Y = hk - X$ |
| Ic | $w, h, c_0, X_0 \bmod c_0$ | $X = (n + c_0)/(5wh)$, $k = (1 + 5wX^2)/c_0$, $Y = hk - X$ |
| Id | $X, h, c_0, w_0 \bmod c_0$ | $w = (n + c_0)/(5Xh)$, $k = (1 + 5wX^2)/c_0$, $Y = hk - X$ |

The computations in the proof of Statement 4 are identities between rational functions of $n$; they show that the two
equations of Statement 1 ($Y + Z = hk$, $n + k = 5wYZ$) resp. Statement 2 ($X + Y = hk$, $nk + 1 = 5wXY$) hold for
every rational $n$. The proofs of Statements 1 and 2 are identities too, valid for non-zero rational values.

(a) Put $n = 1$. IIa: $w = (1+k)/(5YZ) > 0$. IIb: $h > 0$, and $5wYZ = 1 + k > 0$, so $Z > 0$. IIc:
$k = (1 + 5wY^2)/M > 0$ and $5wYZ = 1 + k > 0$. Ia: $w = (k+1)/(5XY) > 0$. Ib: $h > 0$ and $5wXY = k + 1 > 0$.
Ic: $X = (1 + c_0)/(5wh) > 0$, $k > 0$, $5wXY = k + 1 > 0$. Id: the same with $w = (1 + c_0)/(5Xh)$. So all
parameters are positive, and Statements 1, 2 with $n = 1$ give $5 = 1/x + 1/y + 1/z$.

(b) Write $n = Mq + c$. On the class each non-constant parameter is a polynomial in $q$ with integer coefficients:
IIa: $w = q + (c+k)/M$. IIb: $h = q + (c + k + 5wY^2)/M$. IIc: $k = q + (c + 5wY^2)/M$. Ia: $w = kq + (ck+1)/M$.
Ib: $h = q + (c+d)/M$. Ic: $X = c_0q + X_1$ with the integer $X_1 = (c + c_0)/(5wh) \equiv X_0 \pmod{c_0}$, and
$k = 5wc_0q^2 + 10wX_1q + (1 + 5wX_1^2)/c_0$. Id: $w = c_0q + w_1$ with $w_1 = (c + c_0)/(5Xh) \equiv w_0$, and
$k = 5X^2q + (1 + 5w_1X^2)/c_0$. In all cases $Z = hk - Y$ resp. $Y = hk - X$. (The constant terms are integers
because $c$ is the residue of the class; these are the polynomials used in the Lean proofs.) All have degree 1 in
$q$, except $k$ and $Y$ in Ic, which have degree 2.
The value $n = 1$ corresponds to $q_0 = (1 - c)/M = -b/P$ with the integer $b = (c-1)/M'$. A polynomial of degree $d$
with integer coefficients takes at $q_0$ a value in $P^{-d}\mathbb Z$. Hence, constants being integers:
IIa, Ia: $x, y, z \in w\,\mathbb Z \subset P^{-1}\mathbb Z$. IIc: $x = wY\cdot Z$ and $z = wh\cdot Z$ are in
$P^{-1}\mathbb Z$ and $y = whY \in \mathbb Z$. IIb: $x = wY\cdot Z$, $y = wY\cdot h \in P^{-1}\mathbb Z$,
$z = w\cdot h\cdot Z \in P^{-2}\mathbb Z$. Ib: $x = wX\cdot h$, $z = wX\cdot Y \in P^{-1}\mathbb Z$,
$y = w\cdot h\cdot Y \in P^{-2}\mathbb Z$. Id: $x = hX\cdot w \in P^{-1}\mathbb Z$, $y = h\cdot w\cdot Y$ and
$z = X\cdot w\cdot Y$ in $P^{-2}\mathbb Z$. Ic: $x = wh\cdot X \in P^{-1}\mathbb Z$, $y = wh\cdot Y \in P^{-2}\mathbb Z$,
$z = w\cdot X\cdot Y \in P^{-3}\mathbb Z$. With (a) this is (b).

(c) For a positive integer $T$ the equation $5/T = 1/x' + 1/y' + 1/z'$ has finitely many solutions in positive
integers (if $x' \le y' \le z'$ then $x' \le 3T/5$; $5/T - 1/x'$ is a positive fraction with denominator $Tx'$, so it
is $\ge 1/(Tx')$ and $y' \le 2Tx'$; then $z'$ is determined). So by (b) only finitely many ordered triples $(x,y,z)$
occur for a given $P$. Fix one; it remains to see that it comes from finitely many choices of the constants of each
family.
*Type II.* At $n = 1$: $5x = 5wYZ = 1 + k$, so $k = 5x - 1$.
IIa: $k$ is determined; $Pw = P(1+k)/(5YZ)$ is a positive integer, so $5YZ \le P(1+k)$: finitely many $(Y, Z)$, and
$h = (Y+Z)/k$. IIb: $k$ is determined; $PZ = P(1+k)/(5wY)$ is a positive integer, so $5wY \le P(1+k)$.
IIc: $whY = y$, a fixed integer.
*Type I.* At $n = 1$: $5z = 5wXY = k + 1$, so $k = 5z - 1$.
Ia: $k$ is determined; $Pw = P(k+1)/(5XY)$ is a positive integer, so $5XY \le P(k+1)$, and $h = (X+Y)/k$.
Ib: $k$ is determined; $PY = P(k+1)/(5wX)$ is a positive integer, so $5wX \le P(k+1)$, and $d = (1 + 5wX^2)/k$.
Ic: $x = whX = (1 + c_0)/5$, so $c_0 = 5x - 1$ is determined; $PX = P(1 + c_0)/(5wh)$ is a positive integer, so
$5wh \le P(1 + c_0)$; and there are at most $c_0$ residues $X_0$.
Id: again $c_0 = 5x - 1$; $Pw = P(1 + c_0)/(5Xh)$ is a positive integer, so $5Xh \le P(1 + c_0)$; and
$w_0 \equiv -(5X^2)^{-1} \pmod{c_0}$ is determined. ∎

*Remarks.* (i) If $5 \nmid P$, then $e = 2$ suffices for Ic and $z \in P^{-1}\mathbb Z$ for Id, because for type I
$z = (k+1)/5$ and $k \in P^{-2}\mathbb Z$ resp. $P^{-1}\mathbb Z$. (ii) The proof of (c) is an algorithm: list the
solutions of $5/P^e$ and, for each, the finitely many constants; this would give the complete list of anchored
classes for *any* base $P$ (e.g. $5^2\cdot 23$ or $23^2$), which Statements 9, 10 give only for a prime. It is not
implemented. (iii) Numerical check (not part of the proof): `work/spec1.py Mmax p…` evaluates every anchored class
with modulus $\le$ Mmax at $n = 1$ in exact arithmetic and tests (a), (b) and every relation used in (c):
no violation for $S = \{23\}$ (moduli $\le 20000$, 188 classes), and for $\{5, 23\}$, $\{5\}$, $\{2,3,7\}$, $\{11\}$
(moduli $\le 8000$; 4072, 2053, 4648, 124 classes). In these runs up to 8 classes share one triple.

*Why this matters for the open classes (heuristic, not a proof).* A branch of an open class that is $\equiv 1$
outside $S$ can be closed by subdivision only if every point of it — every choice of residues modulo all powers
of the primes in $S$ — lies in an $S$-anchored class (Statement 7). An anchored class of level $P$ covers one
residue modulo $P$, and by Statement 11 the anchored classes of level $P$ are at most a bounded-multiplicity image of
the representations of $5/P^e$, $e \le 3$. The number of representations of $a/n$ as a sum of three unit fractions
is usually small compared with $n$ (for $4/p$, $p$ prime, it is a power of $\log p$ on average, by a theorem of
Elsholtz and Tao as far as I remember it; I have no bound for the numbers $5/P^e$ needed here), while the
number of residues modulo $P$ to be covered is $\varphi(P)$. If so, deep levels cover a vanishing proportion, and a
tree that is not closed after the first one or two levels should not be expected to close. The data in C5 agree:
at the levels 25, 125, 625, 3125 the three families listed completely there reach 2 of 5, then 8 of the remaining
10, then 1 of the 5 residues above $21 \bmod 125$, then 0 of the 20 above the remaining four.

## Statement 12 (the open classes modulo 125; Lean: `one_mod_278460_branch`, `six_mod_23_branch`)

* **(a)** Let $n \ge 2$, $n \equiv 1 \pmod{278460}$. If $n \not\equiv 1 \pmod{25}$, $n \not\equiv 6 \pmod{125}$ and
  $n \not\equiv 21 \pmod{125}$, then $n$ is solvable. In other words: an $n \ge 2$ that is not solvable satisfies
  $n \equiv 1 \pmod{278460}$ and $n \bmod 125 \in \{1, 26, 51, 76, 101, 6, 21\}$. (This does not look at $n \bmod 23$;
  it concerns all three open classes.)
* **(b)** Let $n \ge 2$, $n \equiv 5012281 \pmod{L}$ (the open class with $n \equiv 6 \bmod 23$). If
  $n \not\equiv 21 \pmod{125}$, then $n$ is solvable. So 24 of the 25 subclasses of this class modulo $25L$ are
  proved; what is left of it is the single class $n \equiv 1 \pmod{278460/5}$, $n \equiv 6 \pmod{23}$,
  $n \equiv 21 \pmod{125}$.

*Proof.* $n \equiv 1 \pmod 5$. Each row is a class of family Ib of Statement 4 ($dk = 1 + 5wX^2$, class
$-d \bmod 5wX$), given with the parameters of Statement 2 for $n = Mq + r$; in each row $X + Y = hk$ and
$nk + 1 = 5wXY$ are checked by expanding. The last column says which $n \equiv 1 \pmod{278460}$ the class contains
($278460$ is divisible by 12 and by 13).

| $M$ | $r$ | $(w, X, d, k)$ | $Y$ | $h$ | contains the $n \equiv 1 \bmod 278460$ with |
|---|---|---|---|---|---|
| 25 | 11 | (1, 5, 14, 9) | $9q+4$ | $q+1$ | $n \equiv 11 \pmod{25}$ |
| 25 | 16 | (1, 5, 9, 14) | $14q+9$ | $q+1$ | $n \equiv 16 \pmod{25}$ |
| 1625 | 781 | (1, 325, 4094, 129) | $129q+62$ | $q+3$ | $n \equiv 31 \pmod{125}$ |
| 375 | 181 | (5, 15, 194, 29) | $29q+14$ | $q+1$ | $n \equiv 56 \pmod{125}$ |
| 1500 | 1081 | (6, 50, 419, 179) | $179q+129$ | $q+1$ | $n \equiv 81 \pmod{125}$ |
| 250 | 231 | (2, 25, 19, 329) | $329q+304$ | $q+1$ | $n \equiv 106 \pmod{125}$ |
| 250 | 171 | (2, 25, 329, 19) | $19q+13$ | $q+2$ | $n \equiv 46 \pmod{125}$ |
| 1500 | 1321 | (6, 50, 179, 419) | $419q+369$ | $q+1$ | $n \equiv 71 \pmod{125}$ |
| 375 | 346 | (5, 15, 29, 194) | $194q+179$ | $q+1$ | $n \equiv 96 \pmod{125}$ |
| 1625 | 1496 | (1, 325, 129, 4094) | $4094q+3769$ | $q+1$ | $n \equiv 121 \pmod{125}$ |

The residues $\equiv 1 \pmod 5$ modulo 125 that are $\not\equiv 1 \pmod{25}$ and different from 6, 21 are those
$\equiv 11, 16 \pmod{25}$ and $31, 56, 81, 106, 46, 71, 96, 121$: this is (a).
(b) If $n \equiv 1 \pmod{25}$: Statement 8 ($1575 = 63\cdot25$, $63 \mid 278460$). If $n \equiv 6 \pmod{25}$: then
$n \equiv 2881 \pmod{3450}$ ($3450 = 6\cdot25\cdot23$), and family IIb with $(w, Y, k) = (1, 10, 69)$ applies:
Statement 1 with $(w, Y, Z, h, k) = (1, 10, 69q+59, q+1, 69)$ for $n = 3450q + 2881$
($Y + Z = 69q + 69$, $n + k = 3450q + 2950 = 50Z$). Otherwise (a) applies.
Machine-checked: `FiveOverN.one_mod_278460_branch`, `FiveOverN.six_mod_23_branch` and the eleven class lemmas
`branch_M_r` in `lean/FiveOverN/Anchors.lean` (axioms: `propext`, `Classical.choice`, `Quot.sound`;
`work/AxiomCheckAnchors.lean`). ∎

*What this is worth, and what it is not.* Statement 12 itself is a pair of lemmas, not results `mod_M_r`. Of the
classes used, those with moduli 25 and 3450 and the class of Statement 8 became results in session 4
(Statement 13: modulus $5L$). The classes with moduli 250, 375, 1500, 1625 are still lemmas only: as results
they would multiply the modulus by another 5 ($n \bmod 125$ is visible only modulo $25L$). As mathematics
Statement 12 says: modulo $25L = 160\,114\,500$ at most $7 + 7 + 1 = 15$ residue classes are not proved solvable
(7 with $n \equiv 1$, 7 with $n \equiv 4$, 1 with $n \equiv 6 \pmod{23}$), i.e. $15$ of the
$25\varphi(L) = 30\,412\,800$ classes coprime to $25L$ ($4.9\cdot10^{-7}$, against $9.9\cdot10^{-7}$ for
Statement 13 and $2.47\cdot10^{-6}$ for Statement 5). Together with the class $7456 \bmod 12075$ of Statement 13,
which contains $n \equiv 6 \pmod{125}$, $n \equiv 4 \pmod{23}$: 14.

**Statement 12c (one more lemma, session 4; Lean: `branch_60375_50926`).** Every $n \ge 2$ with
$n \equiv 50926 \pmod{60375}$ is solvable ($60375 = 3\cdot5^3\cdot7\cdot23$; the class consists of the $n$ with
$n \equiv 51 \pmod{125}$, $n \equiv 4 \pmod{23}$, $n \equiv 1 \pmod{21}$).
*Proof.* Family Ib with $(w, X, d, k) = (21, 575, 9449, 3674)$: $dk = 34\,715\,626 = 1 + 5\cdot21\cdot575^2$ and
$5wX = 60375$, $-d \equiv 50926$. For $n = 60375q + 50926$: Statement 2 with
$(w, X, Y, h, k) = (21, 575, 3674q + 3099, q + 1, 3674)$; $X + Y = 3674(q+1)$ and
$nk + 1 = 60375\cdot3674\,q + 187\,102\,125 = 60375\,(3674q + 3099)$. ∎
With it the classes modulo $25L$ not proved solvable in Lean are 13: $n \equiv 1 \pmod{278460}$ and
$n \bmod 125 \in \{1, 26, 51, 76, 101, 6, 21\}$ for $n \equiv 1 \pmod{23}$, $\{1, 26, 76, 101, 21\}$ for
$n \equiv 4$, $\{21\}$ for $n \equiv 6$. These are exactly the 13 classes that the complete enumeration of the
identities with modulus dividing $25L$ leaves (C6).

## Statement 13 (the result modulo $5L$; Lean: `Level25.lean`, `Cover.lean`)

Let $L_5 = 5L = 32\,022\,900 = 2^2\cdot3^2\cdot5^2\cdot7\cdot13\cdot17\cdot23$. Every integer $n \ge 2$ is solvable
or satisfies
$$n \bmod L_5 \in \{1,\ 5569201,\ 6404581,\ 24226021,\ 25618321,\ 31187521\}.$$
Equivalently: if $n \ge 2$ is not solvable, then $n \equiv 1 \pmod{278460}$ and
$(n \bmod 23,\ n \bmod 25)$ is one of $(1,1), (4,1), (1,6), (6,21), (1,21), (4,21)$ (in the order of the six
residues).

*Proof.* Five residue classes are added to the 64 of Statement 5; each is a class of Statement 4, proved in Lean
as theorem `mod_M_r` in `lean/FiveOverN/Level25.lean`:

| M | r | family | parameters of Statement 2 / 1 for $n = Mq + r$ | contains the $n \equiv 1 \bmod 278460$ with |
|---|---|---|---|---|
| 25 | 11 | Ib | $(w, X, Y, h, k) = (1, 5, 9q+4, q+1, 9)$ | $n \equiv 11 \pmod{25}$ |
| 25 | 16 | Ib | $(w, X, Y, h, k) = (1, 5, 14q+9, q+1, 14)$ | $n \equiv 16 \pmod{25}$ |
| 3450 | 2881 | IIb | $(w, Y, Z, h, k) = (1, 10, 69q+59, q+1, 69)$ | $n \equiv 6 \pmod{25}$, $n \equiv 6 \pmod{23}$ |
| 36225 | 20476 | Ic | Statement 8 | $n \equiv 1 \pmod{25}$, $n \equiv 6 \pmod{23}$ |
| 12075 | 7456 | Ic | $(w, X, Y, h, k) = (1,\ 69q+43,\ 12075q^2+14981q+4647,\ 35,\ 345q^2+430q+134)$ | $n \equiv 6 \pmod{25}$, $n \equiv 4 \pmod{23}$ |

The first four are the lemmas `branch_25_11`, `branch_25_16`, `branch_3450_2881` (Statement 12) and
`anchored_36225_20476` (Statement 8) under the names required for results. The fifth is new: family Ic with
$w = 1$, $h = 35$, $c = 69$, $X_0 = 43$ ($1 + 5\cdot43^2 = 9246 = 69\cdot134$); for $n = 12075q + 7456$:
$5whX - c = 175(69q+43) - 69 = n$, $k = (1 + 5X^2)/69 = 345q^2 + 430q + 134$, $Y = 35k - X$, so $X + Y = 35k$ and
$nk + 1 = 5XY$ by the computation in Statement 4; $12075 = 3\cdot5^2\cdot7\cdot23$ and
$7456 \equiv 1 \pmod{21}$, $\equiv 6 \pmod{25}$, $\equiv 4 \pmod{23}$.

That the 69 classes cover every residue modulo $L_5$ except the six listed is proved in Lean:
`FiveOverN.solvable_or_open` (file `lean/FiveOverN/Cover.lean`, generated by `work/maintree.py`) states

> `theorem solvable_or_open (n : Nat) (hn : 2 ≤ n) : Solvable n ∨ n % 32022900 = 1 ∨ n % 32022900 = 5569201 ∨`
> `n % 32022900 = 6404581 ∨ n % 32022900 = 24226021 ∨ n % 32022900 = 25618321 ∨ n % 32022900 = 31187521`

and `solvable_of_not_open` is the same with the six residues as hypotheses $\ne$. The proof is a tree of case
splits along $5\cdot2\cdot2\cdot3\cdot3\cdot7\cdot13\cdot17\cdot23\cdot5$ (12 splits, 73 leaves that quote one
theorem `mod_M_r` each, 6 leaves that are the open residues; after each of the first eight steps only the class
of 1 survives — this is Stewart's theorem — then the residues $1, 4, 6$ modulo 23, then five lifts each). Axioms:
`propext`, `Classical.choice`, `Quot.sound`. The sieve `work/score.py` gives the same six residues and the
counts $32022894/32022900$ and $6082554/6082560$ (the six open classes are coprime to $L_5$). ∎

*Why exactly these six stay open (computer-assisted, not formalised).* `work/explore4.py 115` /
`work/newclasses.py 115` enumerate all classes of the seven families of Statement 4 whose modulus divides $L_5$
(325 690 identities, 146 802 distinct classes): they leave exactly the six classes above. So no single identity
with modulus dividing $L_5$ reaches them. Of the six, $1$ is the class of Statement 6. For the others the
obstruction is the one of Statements 7–12: $(4, 1)$ needs the prime 29 (Statement 8b); $(1, 6)$, $(1, 21)$,
$(4, 21)$, $(6, 21)$ contain the residues $6$ resp. $21$ modulo 125, which no class found reaches (Statement 12,
C5). By Statement 7 a proof of $(1, 6)$ or $(1, 21)$ by finitely many classes of Statement 4 would need
$\{5\}$-anchored classes through every 5-adic point above $6$ resp. $21 \bmod 25$, and a proof of $(4, 21)$ or
$(6, 21)$ would need $\{5, 23\}$-anchored classes through every point of $\mathbb Z_5 \times \mathbb Z_{23}$ above
$(21 \bmod 25,\ 4$ resp. $6 \bmod 23)$; the lists of C5 (complete for three of the seven families, bounded for
the others) do not provide them.

*About the size of the modulus (a judgement, not mathematics).* Sessions 1–3 kept $L$ and left the classes of
this statement as lemmas, because the scoring script is not visible and its cost may grow with the least common
multiple of the moduli. Session 4 made them results: they are proved statements of exactly the required form,
the uncovered share of the classes coprime to the modulus falls from $2.47\cdot10^{-6}$ to $9.9\cdot10^{-7}$, and
a sieve over $3.2\cdot10^7$ residues is cheap (`work/score.py`, a plain Python sieve with one `gcd` per residue,
measured by `work/score_cost.py`: 12.5 s and 0.31 GB at $L_5$). I did **not** go on to $25L = 1.6\cdot10^8$
(13 open classes of 30 412 800, $4.3\cdot10^{-7}$; C6): there the same sieve would need about five times as much
(about a minute and 1.5 GB, extrapolated, not measured), and the gain is smaller. The risk that remains is a
scoring script that works at $6.4\cdot10^6$ and fails at $3.2\cdot10^7$; I cannot rule it out.
Undoing the step: delete `Level25.lean` and `Cover.lean` and their two import lines in `lean/FiveOverN.lean`
(or regenerate `Cover.lean` with `work/maintree.py`); `work/backup_s3/` has the files of session 3.

## Statement 14 (the 5-adic tree: all $\{5\}$-anchored classes at the levels $25, \dots, 78125$; session 5)

*Notation.* $P = 5^v$, $v \ge 1$. A class $c \bmod M$ of Statement 4 is *$\{5\}$-anchored of level $P$* if
$M = P\,M'$ with $5 \nmid M'$ and $c \equiv 1 \pmod{M'}$ (Statement 7 with $S = \{5\}$); it then contains every $n$
with $n \equiv c \pmod P$, $n \equiv 1 \pmod{M'}$, and we say that it *reaches* the residue $c \bmod P$. Only
residues $\equiv 1 \pmod 5$ are of interest (the others are covered by `mod_5_2`, `mod_5_3`, `mod_5_4`, `mod_5_0`).

**(a) Reduction to family Ib (paper proof).**
(i) Family IIc has no $\{5\}$-anchored class, and no class of level 5 (of any family) reaches the residue 1 mod 5.
(ii) Every $\{5\}$-anchored class of family Ic of level $P$ is contained in a $\{5\}$-anchored class of family Ib of
the same level $P$.
(iii) Every $\{5\}$-anchored class of family IIb of level $P$ that reaches a residue $\equiv 1 \pmod 5$ is contained
in a $\{5\}$-anchored class of family Ib of the same level $P$.

*Proof.* (i) The modulus $5wYh - 1$ of IIc is prime to 5, so $M' = M$ and anchoring would mean $c \equiv 1 \pmod M$:
the class would contain 1, against Statement 6. A class of level 5 reaching $1 \bmod 5$ has $c \equiv 1$ modulo 5
and modulo $M'$, so it contains 1: impossible for the same reason.
(ii) Ic: parameters $w, h, c_0, X_0$ with $c_0 \mid 1 + 5wX_0^2$, modulus $M = 5whc_0 = PM'$, class
$c = 5whX_0 - c_0 \equiv 1 \pmod{M'}$. As $\gcd(c_0, 5wX_0) = 1$, every prime power $q^e \,\|\, c_0$ has $q \ne 5$, hence
$q^e \mid M'$ and $5whX_0 \equiv 1 \pmod{q^e}$. Multiplying by $X_0$ and using $5wX_0^2 \equiv -1$: $X_0 \equiv -h$, so
$5wh^2 \equiv 5wX_0^2 \equiv -1 \pmod{q^e}$. Hence $c_0 \mid 1 + 5wh^2$, and $(w, X, d, k) = (w, h, c_0,
(1 + 5wh^2)/c_0)$ are parameters of family Ib, with class $-c_0 \bmod 5wh$. It contains the given class, because
$c \equiv -c_0 \pmod{5wh}$. Its modulus is $5wh = P M''$ with $M'' = M'/c_0$ (the 5-part of $M$ sits in $5wh$), and
$M'' \mid M' \mid c - 1 = 5whX_0 - c_0 - 1$ together with $M'' \mid 5wh$ gives $-c_0 \equiv 1 \pmod{M''}$: it is
$\{5\}$-anchored of level $P$.
(iii) IIb: parameters $w, Y, k$, modulus $M = 5wYk = PM'$, class $c = -k - 5wY^2 \equiv 1 \pmod{M'}$. If
$c \equiv 1 \pmod 5$ then $k \equiv -1 \pmod 5$, so $5 \nmid k$; every prime power $q^e \,\|\, k$ divides $M'$, hence
divides $c - 1 = -(k + 5wY^2 + 1)$, hence $1 + 5wY^2$. So $k \mid 1 + 5wY^2$ and
$(w, X, d, k') = (w, Y, k, (1 + 5wY^2)/k)$ are parameters of Ib, with class $-k \bmod 5wY$, which contains the given
class ($c \equiv -k \pmod{5wY}$). Its modulus is $5wY = PM''$, $M'' = M'/k$, and $M'' \mid k + 5wY^2 + 1$,
$M'' \mid 5wY^2$ give $-k \equiv 1 \pmod{M''}$. ∎

**(b) Parametrisation of the anchored classes of Ib (paper proof).** Let $v \ge 2$, $P = 5^v$, $T = 5^{2v-3}$. The
$\{5\}$-anchored classes of family Ib of level $P$ that reach a residue $\equiv 1 \pmod 5$ correspond bijectively to
the triples $(w, \alpha, \beta)$ of positive integers with
$$E := w\alpha\beta - T \ge 1,\qquad E \mid 5^{v-2}(\alpha+\beta),\qquad 5E \mid w(\alpha+\beta),\qquad
5 \nmid m := \frac{w(\alpha+\beta)}{5E} .$$
The class belonging to $(w,\alpha,\beta)$ has $X = 5^{v-2}(\alpha+\beta)/E$, $d = 5m\alpha - 1$, $k = 5m\beta - 1$,
modulus $5wX = 5^v m$ (cofactor $m$), and reaches the residue $1 - 5\alpha m \bmod 5^v$. Every such triple satisfies
$w\beta\,(5\alpha - 1) \le 5T + w\alpha$; so for each $v$ there are finitely many, in an explicit box.

*Proof.* Let $(w, X, d, k)$, $dk = 1 + 5wX^2$, be parameters of Ib with $5wX = Pm$, $5 \nmid m$, $d \equiv -1 \pmod m$
(anchoring) and $-d \equiv 1 \pmod 5$. Modulo $5m$ (which divides $5wX$) we have $dk \equiv 1$, so
$d \equiv k \equiv -1 \pmod{5m}$: $d = 5m\alpha - 1$, $k = 5m\beta - 1$ with $\alpha, \beta \ge 1$. Expanding
$dk = 1 + PmX$ and dividing by $5m$: $5m\alpha\beta - (\alpha + \beta) = (P/5)X$. Multiplying by $w$ and using
$wX = (P/5)m$: $5m(w\alpha\beta - T) = w(\alpha+\beta)$. So $E \ge 1$, $5E \mid w(\alpha+\beta)$,
$m = w(\alpha+\beta)/(5E)$, and $X = (P/5)m/w = 5^{v-2}(\alpha+\beta)/E$. Conversely, for a triple with the four
properties define $m$, $X$, $d$, $k$ by these formulas: then $5wX = 5^{v-1}w(\alpha+\beta)/E = 5^vm$, and
$5m\alpha\beta = (\alpha+\beta)(E + T)/E = (\alpha+\beta) + (P/5)X$ gives $dk = 1 + PmX = 1 + 5wX^2$. The class
$-d \bmod 5^vm$ is anchored ($d \equiv -1 \bmod m$) of level exactly $5^v$ ($5 \nmid m$), and
$-d \equiv 1 - 5\alpha m$. The two constructions are inverse to each other. The inequality is $5E \le w(\alpha+\beta)$
written out. ∎

*Remark.* Exchanging $\alpha$ and $\beta$ exchanges $d$ and $k$, i.e. the residues $u$ and $u^{-1}$ modulo $P$.
A triple also gives classes of higher levels with the same $d$ (replace $(w, X)$ by $(5^iw, 5^jX)$); these are
subclasses and reach nothing new.

**(c) The complete lists (computer-assisted).** `work/ib_fast.py` enumerates the triples of (b);
`work/level5.py v` gives the complete lists for IIb, Ic, Id at level $5^v$ by the method of Statements 9 (d) and
10, whose derivations hold verbatim for a base $P = 5^v$ in place of the prime $p$ (the factor $P_2$ is then a
power of 5, and $P_2 = 1$ for Ic and Id because $5 \nmid c_0$); `work/tree5.py` combines Ib, IIa, Ia (the
exhaustive search of C5) and Id. Every class found is tested directly (membership in the family, level,
anchoring), so the only possible error is incompleteness; the lists were compared with the brute-force
enumeration of all classes of modulus $\le 20000$ (level 25) resp. $\le 60000$ (level 125) — identical for IIb,
Ic, Id — and `ib_fast.py` reproduces the lists of the slower exhaustive search of session 3 (C5) and agrees
with an enumeration straight from the definition of Ib (`work/check_ib_fast.py`: all cofactors $\le 3000$ at
level 125, $\le 1200$ at level 625; 26 and 58 classes in both). Result, for the residues $\equiv 1 \pmod 5$:

| level $P$ | Ib classes | residues reached (all 7 families) | reached among the lifts of the residues open so far | open residues mod $P$ |
|---|---|---|---|---|
| 25 | 2 | 11, 16 | 11, 16 | 1, 6, 21 (3 of 5) |
| 125 | 26 | 12 of 25: 31, 41, 46, 56, 61, 71, 81, 96, 106, 111, 116, 121 | 31, 46, 56, 71, 81, 96, 106, 121 | 1, 6, 21, 26, 51, 76, 101 (7 of 25) |
| 625 | 58 | 26 of 125 | 131, 176, 396, 451 | 31 of 125 |
| 3125 | 138 | 68 of 625 | 776, 2976 | 153 of 625 |
| 15625 | 312 | 144 of 3125 | 1771, 4396, 8271, 14896 (above 21 mod 125), 10631, 13631, 14381, 14756 (above 6 mod 125) | 757 of 3125 |
| 78125 | 538 | 338 of 15625 | 24 residues (list in `work/tree5_7.log`) | 3761 of 15625 |

"Open" at level $P$ means: for no $v' \le v$ is the residue modulo $5^{v'}$ reached by a $\{5\}$-anchored class
of level $5^{v'}$. Of the 757 open residues modulo 15625, 125 lie above $1 \bmod 125$ (all of them: nothing
$\equiv 1 \pmod{125}$ is reached up to this level), 96 above each of 6 and 21, 120 above each of 26 and 101, 100
above each of 51 and 76. At the levels 25 to 3125 the families IIa, Ia, Id, IIb, Ic reach only residues that Ib
reaches at the same level (for IIb, Ic this is (a); for IIa, Ia, Id it is an observation: 2, 6, 16 residues at the
levels 125, 625, 3125); at the level 15625 the families IIa, Ia, Id reach 22 residues, four of which
(6846, 11241, 15431, 15486) Ib does not reach at that level — all four lie above residues reached at level 125,
so the tree is that of Ib alone. The same happens at the level 78125: IIa, Ia, Id reach 32 residues, 20 of them
not reached by Ib at that level, none of them a lift of an open residue. Of the 3761 open residues modulo
78125, 625 lie above $1 \bmod 125$ (again all of them), 474 above each of 6 and 21, 596 above each of 26 and 101,
498 above each of 51 and 76.
The classes that reach the new residues at the levels 625 and 3125 are of family Ib, $(w, X, d, k)$ =
$(15, 75, 494, 854)$ and $(15, 75, 854, 494)$ (modulus $5625$, residues 131, 396 mod 625),
$(1, 125, 449, 174)$ and $(1, 125, 174, 449)$ (modulus $625$, residues 176, 451), $(1, 1875, 117974, 149)$ and
$(1, 1875, 149, 117974)$ (modulus $9375$, residues 776, 2976 mod 3125). In particular:
**every $n \equiv 176$ or $451 \pmod{625}$ is solvable** — for $n = 625q + 176$ Statement 2 with
$(w, X, Y, h, k) = (1, 125, 174q + 49, q+1, 174)$: $X + Y = 174(q+1)$, $nk + 1 = 108750q + 30625 = 625\,Y$; for
$n = 625q + 451$ with $(1, 125, 449q + 324, q+1, 449)$: $nk + 1 = 280625q + 202500 = 625\,Y$. These two classes lie
inside $n \equiv 1 \pmod{25}$ and cut pieces out of the "class of 1" modulo $L_5$; they are not results `mod_M_r`
here because they would need $625 \mid L$.

**(d) Corollary (what any proof of the open classes $(1,6)$, $(1,21)$ needs).** Let $2 \le v \le 7$, let $a$ be a
residue modulo $5^v$ that is open in the table of (c), and let $N' \ge 1$ be prime to 5. If finitely many classes
of Statement 4 cover $\{n \ge 2 : n \equiv a \pmod{5^v},\ n \equiv 1 \pmod{N'}\}$, then one of them has a modulus
divisible by $5^{v+1}$. In particular ($v = 7$; the residues 6 and 21 modulo 78125 are open): **a proof of the
open class $(1,6)$ or $(1,21)$ of Statement 13 by finitely many classes of Statement 4 — with any subdivision by
any other primes — must use a modulus divisible by $5^8 = 390625$.** The same holds for the class $(1,1)$ even
after removing $n \equiv 1 \pmod{125}$: its parts $n \equiv 26, 51, 76, 101 \pmod{125}$ contain open residues
modulo 78125.

*Proof.* Statement 7 with $S = \{5\}$, $N = 5^v$, $u = a$: one of the classes, $c_i \bmod M_i$, is
$\{5\}$-anchored, with $c_i \equiv a$ modulo $(M_i)_S = 5^{v'}$, $v' \ge 1$. If $v' \le v$, this class is
$\{5\}$-anchored of level $5^{v'}$ and reaches $a \bmod 5^{v'}$: for $v' = 1$ this is excluded by (a)(i), for
$2 \le v' \le v$ by the definition of "open" and the completeness of the lists in (c). So $v' \ge v + 1$. The
open classes $(1,6)$ and $(1,21)$ are the sets $\{n \equiv 6$ resp. $21 \pmod{25},\ n \equiv 1 \pmod{L_5/25}\}$;
they contain the sets with $a = 6$ resp. $21$, $v = 7$, $N' = L_5/25$, and a cover of a set covers its subsets. ∎

**(e) Remark (a wedge around 1 that the classes avoid; paper proof, a refinement of Statement 11).** For a
$\{5\}$-anchored class $c \bmod 5^vM'$ put $j = v_5(c - 1)$ (so $0 \le j < v$, and the class reaches a residue
$u$ with $u \equiv 1 \pmod{5^j}$, $u \not\equiv 1 \pmod{5^{j+1}}$) and $\delta = v - j \ge 1$. Then the solution
$(x, y, z)$ of Statement 11 at $n = 1$ satisfies $5^{e\delta}x, 5^{e\delta}y, 5^{e\delta}z \in \mathbb Z$ (same $e \le 3$
as there), and **for every $\delta$ there are only finitely many $\{5\}$-anchored classes with $v - j = \delta$,
all levels $v$ taken together.** Consequently there is a function $V$ such that a class of level $5^v$ can reach
a residue $u \ne 1$ with $u \equiv 1 \pmod{5^j}$ only if $v \le V(v - j)$: close to 1 only classes of much
higher level occur.
*Proof.* In the proof of Statement 11 (b) the value $n = 1$ corresponds to $q_0 = (1 - c)/(5^vM')$; as
$M' \mid c - 1$ and $v_5(c - 1) = j$, $q_0 \in 5^{-\delta}\mathbb Z$. So a polynomial of degree $d$ with integer
coefficients takes at $q_0$ a value in $5^{-d\delta}\mathbb Z$, and the argument of 11 (b) gives the first claim
with $P$ replaced by $5^\delta$. The proof of 11 (c) uses only that $P x, Py, Pz$ resp. $Pw$, $PZ$, $PY$, $PX$
are integers; with $5^\delta$ in place of $P$ it shows that only finitely many choices of the constants of each
family are possible, and the constants determine the class. ∎
In the data of (c), for the residues $\equiv 1 \pmod 5$ (i.e. $j \ge 1$): $\delta = 1$ occurs only at level 25
(residues 11, 16); $\delta = 2$ at the levels 125 (the twelve residues) and 625 (176, 451) and no further up to
$5^7$; $\delta = 3$ at the levels 625 and 3125 (there among others 776, 2976) and no further up to $5^7$;
no class with $j \ge 3$ exists up to level $5^7$. This concerns the neighbourhood of 1, i.e. the class
$(1,1)$; it gives nothing for the residues 6 and 21, where $j = 1$.

*What is proved and what is not.* (a), (b), (d), (e) are paper proofs; (c) and hence the numbers in (d) depend on the
enumeration programs (three independent cross-checks, see (c)), not on Lean. (d) says nothing about the classes
$(4,21)$, $(6,21)$, $(4,1)$: there the set $S$ must contain 23 as well.

## Statement 15 (the 5-adic tree at the levels $5^8$ and $5^9$; two sharper search regions; session 6)

Notation as in Statement 14: $P = 5^v$, $T = 5^{2v-3}$, and $F = 5^{v-2}$.

**(a) Family Id: $m\,t\,s \le \tfrac45 P$ (paper proof).** Let $c \bmod PM'$ be an anchored class of family Id as
in Statement 9 (d) ($5 \nmid P$), or a $\{5\}$-anchored class of Id of level $P = 5^v$. With the integers
$A, B, s, t$ of the proof of 9 (d) ($M' = AB$, $As = BP_2 + 1$, $X + h = Bt$, $5Xh = AP_1$, $P = P_1P_2$) and
$m = \min(X,h)$, $m_2 = \max(X,h) = Bt - m$:
$$G := 5mts - P \ge 1,\qquad G\,m_2 = Pm + P_1t,\qquad G \le \frac{P(m+t)}{\max(m,\ t-m)} \le 3P,\qquad
\text{hence}\quad m\,t\,s \le \tfrac45P .$$
So all such classes are obtained from the triples $(m, t, s)$ with $mts \le \frac45P$ (there are
$O(P\log^2P)$ of them), a factorisation $P = P_1P_2$ and the two assignments of $\{m, m_2\}$ to $(X, h)$:
$m_2 = (Pm + P_1t)/G$, $B = (m_2 + m)/t$, $A = (BP_2+1)/s$. (Statement 9 (d) only gave $mt \le \frac45P$ and
a range of length about $P(m+t)/(5mt)$ for $s$: about $P^2/2$ triples.)

*Proof.* For $5 \nmid P$ the identity $(5mts - P)(Bt - m) = Pm + P_1t$ is in the proof of 9 (d). For $P = 5^v$:
the class is $5w_0Xh - c_0 \bmod 5Xhc_0$ with $c_0 \mid 1 + 5w_0X^2$, $5Xhc_0 = PM'$, $5 \nmid M'$, and
$5w_0Xh - c_0 \equiv 1 \pmod{M'}$. As $\gcd(c_0, 5X) = 1$, $c_0 \mid M'$. A prime $q \mid c_0$ does not divide
$5X$, and not $h$ (otherwise the class would be $\equiv 0 \pmod q$ while $q \mid M'$). So $M' = AB$ with
$B = c_0$, $\gcd(A, B) = 1$, $5Xh = AP$ (i.e. $P_1 = P$, $P_2 = 1$). Modulo $A$: $5w_0Xh \equiv 0$, so
$c_0 \equiv -1$: $B + 1 = As$. Modulo $B$: $5w_0X\cdot h \equiv 1$ and $5w_0X\cdot X \equiv -1$, so $X + h = Bt$.
Then $5m\,m_2\,s = APs = P(B+1)$; multiplying by $t$: $5mts\,m_2 = P(Bt + t) = P(m_2 + m + t)$, i.e.
$(5mts - P)\,m_2 = P(m+t)$.
In both cases the right side is positive and $\le P(m+t)$, so $G \ge 1$ and $G \le P(m+t)/m_2$. Now
$m_2 \ge m$ by the definition of $m$, and $m_2 = Bt - m \ge t - m$ because $B \ge 1$. If $t \le 2m$ then
$(m+t)/m \le 3$; if $t > 2m$ then $(m+t)/(t-m) = 1 + 2m/(t-m) < 3$. So $G \le 3P$ and $5mts = G + P \le 4P$. ∎

**(b) Family Ib: a divisor identity (paper proof).** Let $(w, \alpha, \beta)$ be a triple of Statement 14 (b),
$E = w\alpha\beta - T$, and $X = F(\alpha+\beta)/E$ (a positive integer). Then
$$E\cdot\bigl(X\,w\alpha - F\bigr) = F\,\bigl(T + w\alpha^2\bigr) =: N_2 ,\qquad\text{and}\qquad \beta\,(w\alpha - 2F) \le T
\ \text{ if } \alpha \le \beta .$$
So $E$ is a divisor of $N_2$ with $E \equiv -T \pmod{w\alpha}$, the complementary divisor
$D_2 = N_2/E = Xw\alpha - F$ is positive and $\equiv -F \pmod{w\alpha}$, and one of $E$, $D_2$ is $\le \sqrt{N_2}$.

*Proof.* $XE\cdot w\alpha = F(w\alpha^2 + w\alpha\beta) = F(w\alpha^2 + T + E)$; subtract $FE$. As $N_2 > 0$ and
$E > 0$, $D_2 > 0$. And $E \le F(\alpha+\beta) \le 2F\beta$ (because $E \mid F(\alpha+\beta)$) reads
$w\alpha\beta - T \le 2F\beta$. ∎

*The enumeration built on it* (`work/ibx/Main2.lean`, `work/tree5b.py --fast`). Fix $W_c > 2F$.
Region A, $w\alpha < W_c$: for every pair $(w, \alpha)$ with $w\alpha(5\alpha - 2) \le 5T$ (a consequence of the
inequality of 14 (b) and $\alpha \le \beta$) run through the $E \equiv -T$ and the $D_2 \equiv -F \pmod{w\alpha}$ up
to $\lfloor\sqrt{N_2}\rfloor$, keep the divisors of $N_2$, put $\beta = (T+E)/(w\alpha)$ and test the conditions of
14 (b). Region B, $w\alpha \ge W_c$: then $\beta \le T/(W_c - 2F)$; run through the pairs $\alpha \le \beta$ below
this bound and the divisors $E$ of $F(\alpha+\beta)$, and put $w = (T+E)/(\alpha\beta)$. With
$W_c = \lfloor\sqrt{FT}\rfloor = \lfloor 5^{(3v-5)/2}\rfloor$ the number of steps is about $5^{1.5v}v^2$ instead of
about $5^{2v}$ for the enumeration of session 5 (all pairs $(w,\alpha)$, $\beta$ in an interval).

**(c) The complete lists at the levels $5^8$ and $5^9$ (computer-assisted).** `work/tree5b.py 9`: family Ib by
the direct enumeration of the triples of 14 (b) (a native program, `work/ibx/Main.lean`; every triple it prints
is re-checked in exact integer arithmetic: membership in Ib, level, anchoring, residue), IIa and Ia by the
exhaustive loop of C5, Id by (a); IIb, Ic, IIc by Statement 14 (a). Checks: for the levels 2 to 7 the program
reproduces every number of the table of Statement 14 (c) and the lists of `work/tree5_7.log` (computed in
session 5 by other code, with the larger search region for Id); the Id loop with the region of (a) and the one
of session 5 give the same sets of Id classes (residue, cofactor) at the levels 2 to 6 (`work/check_id15.py`);
the enumeration (b) gives exactly the same sets of Ib classes as the direct one at all levels 2 to 8
(`tree5b.py 8 --both`), and at level 9 the same numbers — classes, residues reached, residues reached among
the lifts and open residues per class modulo 125 (the outputs `tree5b_9.log` and `tree5b_10_fast.log` coincide
for the levels 2 to 9; the class sets themselves were not compared at level 9); moving the border $W_c$ between the
regions A and B of (b) (to $W_c/3$ at level $5^8$, $W_c/4$ at level $5^9$) gives identical class lists
(`work/check_wc.py`). Result, continuing the table
of 14 (c) (residues $\equiv 1 \pmod 5$):

| level $P$ | Ib classes | residues reached by Ib / by all 7 families | reached among the lifts of the residues open so far | open residues mod $P$ |
|---|---|---|---|---|
| $5^8 = 390625$ | 916 | 578 / 600 of 78125 | 38 | 18767 of 78125 |
| $5^9 = 1953125$ | 1662 | 1056 / 1094 of 390625 | 82 | 93753 of 390625 |
| $5^{10} = 9765625$ (Ib by (b) only) | 2290 | 1524 / 1596 of 1953125 | 106 | 468659 of 1953125 |

At these levels every residue that IIa, Ia, Id reach among the lifts of the open residues is also reached by Ib
(the 22, 38, 72 residues that only IIa, Ia, Id reach lie above residues reached at lower levels): the tree is
still that of Ib alone. Open residues above $1, 6, 21, 26, 51, 76, 101 \bmod 125$: at level $5^8$
$3123, 2366, 2366, 2972, 2484, 2484, 2972$ of 3125 each; at level $5^9$
$15613, 11808, 11808, 14848, 12414, 12414, 14848$ of 15625 each; at level $5^{10}$
$78063, 59026, 59026, 74221, 62051, 62051, 74221$ of 78125 each. The residues 6 and 21 modulo $5^9$, and
modulo $5^{10}$, are open. At level $5^8$ a residue $\equiv 1 \pmod{125}$ is reached for the first time (two of
them at each of the levels $5^8$, $5^9$, $5^{10}$).
*The row $5^{10}$ has a weaker status than the others:* there the Ib list comes from the enumeration (b) alone
(`tree5b.py 10 --fast`, log `work/tree5b_10_fast.log`; the direct enumeration would take about an hour and was
not run), and the native program works in 64-bit arithmetic close to its limit ($N_2 < 8\cdot10^{17}$; I checked
the sizes of all intermediate products by hand, and the triples found are verified exactly, but a triple lost
by an overflow would not be noticed).

**(d) Corollary.** Statement 14 (d) holds for $2 \le v \le 9$. In particular: **a proof of the open class
$(1,6)$ or $(1,21)$ of Statement 13 by finitely many classes of Statement 4, with any subdivision by any other
primes, must use a modulus divisible by $5^{10} = 9\,765\,625$** — and by $5^{11} = 48\,828\,125$ if the row
$5^{10}$ of (c) is accepted as complete.

*Proof.* The proof of 14 (d), with the lists of (c). ∎

**(e) Remark (reaching a residue is one divisibility; paper proof).** Let $v \ge 2$, $u \equiv 1 \pmod 5$ a
residue modulo $5^v$. For $w', X' \ge 1$ prime to 5 put $m = w'X'$, and let $R_m(u)$ be the integer in
$[1, 5^vm)$ with $R_m(u) \equiv -u \pmod{5^v}$, $R_m(u) \equiv -1 \pmod m$. Then:

* (i) every $\{5\}$-anchored class of Ib of level $5^v$ through a residue $\equiv 1 \pmod 5$, with parameters
  $(w, X, d, k)$, has $w = 5^iw'$, $X = 5^{v-1-i}X'$ ($0 \le i \le v-1$, $5 \nmid w'X'$), cofactor $m = w'X'$ and
  $dk = 1 + 5^e w'X'^2$ with $e = 2v - 1 - i$; if $i \ge 2$, the class is contained in a $\{5\}$-anchored class
  of Ib of the lower level $5^{\lceil (e+1)/2\rceil}$ (same $d$, $k$, $w'$, $X'$);
* (ii) the residue $u$ is reached at level $5^v$ by a class of Ib with $i \le 1$ if and only if there are
  $e \in \{2v-2, 2v-1\}$ and $w', X'$ prime to 5 such that
  $$R_m(u) \mid 1 + 5^ew'X'^2 \qquad\text{or}\qquad R_m(u^{-1}) \mid 1 + 5^ew'X'^2 .$$

*Proof.* (i) $5wX = 5^vm$ with $5 \nmid m$ gives the shape of $w, X$, and $5wX^2 = 5^{2v-1-i}w'X'^2$. For
$v_0 = \lceil (e+1)/2\rceil$ put $i_0 = 2v_0 - 1 - e \in \{0, 1\}$ and $(w_0, X_0) = (5^{i_0}w', 5^{v_0-1-i_0}X')$:
then $5w_0X_0^2 = 5^ew'X'^2$ and $5w_0X_0 = 5^{v_0}m$, so $(w_0, X_0, d, k)$ are parameters of Ib; the class
$-d \bmod 5^{v_0}m$ is anchored and contains $-d \bmod 5^vm$; and $v_0 < v$ exactly when $i \ge 2$.
(ii) Let $N = 1 + 5^ew'X'^2$; $N \equiv 1 \pmod{5m}$ and, as $e \ge v$, $N \equiv 1 \pmod{5^v}$. If a class
with these $e, w', X'$ reaches $u$, then $d \equiv -u \pmod{5^v}$, $d \equiv -1 \pmod m$, hence
$k \equiv -u^{-1} \pmod{5^v}$, $k \equiv -1 \pmod m$. As $X' \le m$ and $e \le 2v-1$,
$dk = N \le 1 + 5^{2v-1}m^2 < (5^vm)^2$, so $d < 5^vm$ or $k < 5^vm$, i.e. $d = R_m(u)$ or $k = R_m(u^{-1})$.
Conversely, if $R = R_m(u)$ divides $N$, put $d = R$, $k = N/R$: $d \equiv -1$ modulo 5 and modulo $m$, and
$(w, X) = (5^{2v-1-e}w', 5^{e-v}X')$ satisfy $5wX^2 = 5^ew'X'^2$, $5wX = 5^vm$; the class $-d \bmod 5^vm$ of Ib is
anchored and reaches $u$. If $R = R_m(u^{-1})$ divides $N$, put $k = R$, $d = N/R$: then $d \equiv -u \pmod{5^v}$
and $d \equiv -1 \pmod m$, same conclusion. ∎

*Numerical check (not part of the proof):* `work/check_15e.py 6` — for all 536 classes of Ib of the levels
$5^2, \dots, 5^6$: those with $i \le 1$ (338) have $d = R_m(u)$ or $k = R_m(u^{-1})$, those with $i \ge 2$ (198) lie
above a residue reached at the level $5^{\lceil(e+1)/2\rceil}$; and at the levels 25 and 125 a brute-force
evaluation of the criterion (ii) over all $w' \le 2\cdot5^{e-2}+2$, $X' \le 4\cdot5^{e-2}+3$ gives exactly the
residues reached by Ib (2 resp. 12).

*What it suggests (heuristic, not a proof).* For a "random" $u$ the number $R_m(u)$ has size about $5^vm$,
and it divides a given $N$ with "probability" about $1/(5^vm)$. So the expected number of classes of level
$5^v$ through a given point should be about $5^{-v}\sum 1/m$, the sum over the admissible $(e, w', X')$ — a
sum of harmonic type, hence presumably a power of $v$, not a power of 5. The data of C8 agree (82 new residues
among 93835 candidates at level $5^9$; the number of classes grows like a power of $v$). Making this rigorous
is the open counting problem of C7/C8; (ii) reduces it to a statement about how often the explicit numbers
$R_m(u)$ divide $1 + 5^ew'X'^2$.

*What is proved and what is not.* (a), (b), (e) are paper proofs. (c), and with it the number $5^{10}$ in (d), rests on
the programs named (two different enumerations for Ib that agree up to level $5^9$; agreement with the
programs of session 5 up to $5^7$; the Id and IIa/Ia loops are exhaustive searches in proved regions, run once
at the levels $5^8$, $5^9$); nothing of it is formalised. The possible error is incompleteness of a list — a
class that the programs miss — not a wrong class: every class found is verified.

## Statement 16 (integer points of the 5-adic tree: a class with a given cofactor lives at bounded levels; the classes $(1,6)$, $(1,21)$ cannot be proved with the primes of $L_5$ alone; session 7)

*Notation.* As in Statements 14 and 15. Let $u \ge 2$ be an **integer** with $u \equiv 1 \pmod 5$, let $m \ge 1$ be
prime to 5 and $v \ge 2$ with $5^v > u$. A class $c \bmod 5^vm$ of Statement 4 is called a class of level $5^v$
*through $u$ with cofactor $m$* if $c \equiv u \pmod{5^v}$ and $c \equiv 1 \pmod m$ (a $\{5\}$-anchored class of
level $5^v$ with cofactor $m$ that reaches $u \bmod 5^v$). As in 15 (e), $R = R_m(u)$ and $R' = R_m(u^{-1})$ are the
integers in $[1, 5^vm)$ with $R \equiv -u$, $R' \equiv -u^{-1} \pmod{5^v}$ and $R \equiv R' \equiv -1 \pmod m$. Write
$$R = 5^vs - u,\qquad uR' = 5^vs' - 1 \qquad\text{with integers } 1 \le s \le m,\ \ 1 \le s' \le um .$$
($R + u$ is a positive multiple of $5^v$ and $R + u < 5^vm + 5^v$; $uR' + 1$ is a positive multiple of $5^v$ and
$uR' + 1 \le u(5^vm - 1) + 1 < 5^v um$.)

**(a) Level bounds (paper proof).** Let a class of level $5^v$ through $u$ with cofactor $m$ be given.

* **Ib** with $25 \nmid w$ (parameters $w', X'$ with $w'X' = m$ and $e \in \{2v-2, 2v-1\}$ as in 15 (e)): then
  $R \mid 1 + 5^ew'X'^2$ or $R' \mid 1 + 5^ew'X'^2$, and $5^v \le u(25u^2+1)\,m^2 + 1$.
* **IIa** (constants $Y, Z, h, k$): then $k = R$, $R \mid Y + Z$, $YZ = 5^{v-1}m$, and
  $5^v \le \max(m^2+1,\ u(m+1))^2$.
* **Ia** (constants $X, Y, h, k$): then $k = R'$, $R' \mid X + Y$, $XY = 5^{v-1}m$, and $5^v < (u^2m^2+1)^2$.
* **Id** (constants $X, h, c_0$): then $c_0 \mid m$, $5^v \mid c_0 + u$, and $5^v \le m + u$; moreover, with
  $A = m/c_0$: $\gcd(A, c_0) = 1$, $A \mid c_0 + 1$, $5Xh = 5^vA$, $c_0 \mid X + h$, $\gcd(X, c_0) = 1$.
* **IIc**: there is no such class. **IIb, Ic, and Ib with $25 \mid w$**: the class is contained in a class of
  family Ib with $25 \nmid w$ of some level $5^{v_0}$, $2 \le v_0 \le v$, through $u$, with a cofactor dividing $m$.

In every case $5^{v} \le 26\,u^4m^4$ for the class of the first four kinds, so: **for a fixed integer point $u$
and a fixed cofactor $m$ only finitely many levels are possible, and whether there is a class through $u$ with
cofactor (dividing) $m$ is decided by finitely many explicit divisibility tests.** Equivalently, a class of
one of the first four kinds of level $5^v$ through $u$ has cofactor $m \ge 5^{v/4}/(26^{1/4}u)$ (for Ib:
$m^2 \ge (5^v-1)/(u(25u^2+1))$): going up the tower at an integer point forces the cofactors to grow. (For the
classes of the last kind the level of the Ib class that contains them is bounded in this way; their own level
is at most twice as large, since $v \le e \le 2v_0 - 1$ in 15 (e) (i).)

*Proof.* *Ib.* By 15 (e) (i), (ii) the class has $dk = N := 1 + 5^ew'X'^2$ with $d = R$ or $k = R'$; note
$w'X'^2 \le m^2$. Let $R \mid N$. If $e = 2v-1$: $5s^2N = 5s^2 + (5^vs)^2w'X'^2 \equiv 5s^2 + u^2w'X'^2 \pmod R$,
because $5^vs = R + u$. The right side is positive and divisible by $R$, so $R \le 5s^2 + u^2w'X'^2 \le (5+u^2)m^2$
and $5^v \le 5^vs = R + u \le (5 + u^2)m^2 + u$. If $e = 2v-2$: the same with $25s^2N \equiv 25s^2 + u^2w'X'^2$,
so $5^v \le (25+u^2)m^2 + u$. Let $R' \mid N$. Then $5^vs' = uR' + 1 \equiv 1 \pmod{R'}$, so
$5s'^2N \equiv 5s'^2 + w'X'^2$ resp. $25s'^2N \equiv 25s'^2 + w'X'^2 \pmod{R'}$, hence
$R' \le (25u^2 + 1)m^2$ and $5^v \le 5^vs' = uR' + 1 \le u(25u^2+1)m^2 + 1$. This is the largest of the four bounds.

*IIa.* The class is $-k \bmod 5YZ$ with $Y + Z = hk$; so $5YZ = 5^vm$, $k \equiv -1 \pmod m$, $k \equiv -u \pmod{5^v}$,
i.e. $k \equiv R \pmod{5^vm}$; and $1 \le k \le Y + Z \le YZ + 1 = 5^{v-1}m + 1 < 5^vm$, so $k = R$, which is prime to 5.
Write $Y = 5^ay$, $Z = 5^bz$ with $yz = m$, $a + b = v - 1$, and by symmetry $a \le b$; put $\delta = b - a$,
$t = 5^{v/2}$. Then $R \mid y + 5^\delta z$. If $\delta \le v/2$: $R \le y + 5^\delta z \le m(1 + t)$. If
$\delta > v/2$: $s\,5^{v-\delta}(y + 5^\delta z) = s5^{v-\delta}y + 5^vs\,z \equiv s5^{v-\delta}y + uz \pmod R$, so
$R \le s5^{v-\delta}y + uz \le m^2t + um$. In both cases $t^2 - u \le R \le m^2t + um$, i.e.
$t(t - m^2) \le u(m+1)$; if $t \ge m^2 + 1$ this gives $t \le u(m+1)$. So $t \le \max(m^2+1, u(m+1))$.

*Ia.* The class is $\{n : nk \equiv -1 \bmod 5XY\}$ with $X + Y = hk$; so $5XY = 5^vm$, and $c \equiv 1 \pmod m$,
$c \equiv u \pmod{5^v}$ give $k \equiv -1 \pmod m$, $k \equiv -u^{-1} \pmod{5^v}$; and
$k \le X + Y \le XY + 1 < 5^vm$, so $k = R'$, prime to 5. Write $X = 5^ax$, $Y = 5^by$, $xy = m$, $a \le b$,
$\delta = b - a$. Then $R' \mid x + 5^\delta y$. If $\delta \le v/2$: $R' \le m(1+t)$. If $\delta > v/2$:
$s'5^{v-\delta}(x + 5^\delta y) \equiv s'5^{v-\delta}x + y \pmod{R'}$, so $R' \le um^2t + m$. In both cases
$(t^2 - 1)/u \le R' \le um^2t + m$, i.e. $t(t - u^2m^2) \le um + 1$; if $t \ge u^2m^2 + 1$ this gives
$t \le um + 1 \le u^2m^2$, a contradiction. So $t < u^2m^2 + 1$.

*Id.* By the proof of 15 (a): the class is $5w_0Xh - c_0 \bmod 5Xhc_0$ with $5Xhc_0 = 5^vm$, $\gcd(c_0, 5X) = 1$,
$m = Ac_0$, $\gcd(A, c_0) = 1$, $5Xh = 5^vA$, $A \mid c_0 + 1$, $c_0 \mid X + h$. As $5^v \mid 5Xh$, the class is
$\equiv -c_0 \pmod{5^v}$, so $5^v \mid c_0 + u$ and $5^v \le c_0 + u \le m + u$.

*The other families.* IIc: Statement 14 (a) (i). IIb, Ic: by 14 (a) (ii), (iii) (the residue is $\equiv 1 \bmod 5$)
the class lies in a $\{5\}$-anchored class of Ib of the same level whose cofactor $M''$ divides the cofactor of
the given class; it contains the given class, so it passes through $u$. Ib with $25 \mid w$: 15 (e) (i) gives an
anchored class of Ib of level $5^{v_0}$, $v_0 = \lceil (e+1)/2\rceil < v$, with the same $d, k, w', X'$ (so the same
cofactor, and $25 \nmid w_0$) that contains it; $v_0 \ge 2$ because $e \ge v \ge 2$.
The common bound: $u(25u^2+1)m^2 + 1 \le 26u^3m^2$, $\max(m^2+1, u(m+1))^2 \le 4u^2m^4$,
$(u^2m^2+1)^2 \le 26u^4m^4$, $m + u \le 26u^4m^4$. ∎

**(b) The points 6 and 21 (computer-assisted; `work/point_check.py`).** For $u \in \{6, 21\}$ there is **no** class
of Statement 4, of any family and any level, through $u$ with a cofactor $m$ such that

* $m$ divides $46\,581\,791\,256 = 2^3\cdot3^3\cdot7\cdot11\cdot13\cdot17\cdot19\cdot23\cdot29$ — in particular not
  with $m \mid 1\,280\,916 = 2^2\cdot3^2\cdot7\cdot13\cdot17\cdot23 = L_5/25$; or
* $m \le 1\,000\,000$.

*Proof.* By (a) it is enough to show that for these $m$ no class of Ib ($25 \nmid w$), IIa, Ia, Id of a level
$5^v \le 26u^4m^4$ passes through $u$ with cofactor $m$ (the set of the $m$ considered is closed under passing to
divisors). `point_check.py` runs, for every such $m$ and every $v \ge 2$ with $5^v \le 26u^4m^4$, through the
necessary conditions listed in (a), in exact integer arithmetic: for Ib all $w'X' = m$ and both $e$, the
divisibility of $1 + 5^ew'X'^2$ by $R$ and by $R'$; for IIa and Ia all $(Y, Z) = (5^ay, 5^{v-1-a}z)$, $yz = m$,
$0 \le a \le v-1$, and the divisibility of $Y + Z$ by $R$ resp. $R'$; for Id all the conditions of (a). It finds
no case (logs `work/point_div_L5.log`, `point_div_big.log`, `point_upto_30000.log`,
`point_upto_200000.log`, `point_upto_1000000.log`; levels up to $5^{67}$ resp. $5^{70}$ occur for the largest divisor, up to $5^{40}$ resp.
$5^{43}$ for $m \le 10^6$; the first four runs take about three minutes together, the last one about twenty on a
shared machine). Checks of the program: `point_check.py
selftest 5` compares it, for every integer point $u < 5^v$, $v = 2, 3, 4, 5$, and every cofactor $m \le 40$, with a
brute-force enumeration of the four families straight from Statement 4 — identical sets of (family, residue,
cofactor), 2, 25, 32 and 58 triples (`work/point_selftest5.log`), and every Ib class with $25 \mid w$ lies above
an Ib class found at the lower level; it finds the known classes through the points 11, 176, 396
(`work/point_control.log`: $(d,k) = (14, 9)$, $(449,174)$, and $(854, 494)$ with cofactor 9); and at the level
$5^6$ it finds classes through three of the four points $1771, 4396, 8271, 14896$ that the lists of Statement
14 (c) give as reached there (cofactors 163, 18 and 54, 1532; for 14896 none with cofactor below 3000;
`work/point_control2.log`; e.g. $13854\cdot 93641869 = 1 + 5^{11}\cdot163^2$, $13854 \equiv -1771 \pmod{5^6}$,
$13854 \equiv -1 \pmod{163}$). ∎

**(c) Corollary (no proof of $(1,6)$, $(1,21)$ by powers of 5 alone).** Let $u \in \{6, 21\}$ and let $N' \ge 1$
be prime to 5 such that (b) holds for all $m \mid N'$ (e.g. $N' = L_5/25 = 1\,280\,916$, or
$N' = 46\,581\,791\,256$). For $K \ge 2$ let $n_K \ge 2$ be an integer with $n_K \equiv u \pmod{5^K}$,
$n_K \equiv 1 \pmod{N'}$. Then **$n_K$ lies in no class of Statement 4 whose modulus divides $5^KN'$.** Hence no
finite set of classes of Statement 4 with moduli dividing $5^KN'$, for any $K$, covers the set
$\{n \ge 2 : n \equiv u \pmod{25},\ n \equiv 1 \pmod{N'}\}$. For $N' = L_5/25$ these sets are the open classes
$(1,6)$ and $(1,21)$ of Statement 13: **they cannot be proved by subdividing by powers of 5 only** — a proof by
classes of Statement 4 must use a prime that does not divide $L_5$ or a higher power of one of
$2, 3, 7, 13, 17, 23$; and by the larger $N'$: it must use a modulus that is divisible by a prime $\ge 31$ or by
one of $2^4, 3^4, 7^2, 11^2, 13^2, 17^2, 19^2, 23^2, 29^2$.
More precisely, for **every** finite cover of $\{n \ge 2: n \equiv u \pmod{25},\ n \equiv 1 \pmod{N'}\}$
($N'$ prime to 5, arbitrary) by classes of Statement 4, one of the classes has modulus $5^vm$, $5 \nmid m$, with
$v \ge 10$ (Statement 15 (d)), $m > 1\,000\,000$ and $m \nmid 46\,581\,791\,256$; so its modulus is larger than
$5^{10}\cdot 10^6 \approx 9.8\cdot10^{12}$.

*Proof.* Let $n_K \equiv c \pmod M$ with $M = 5^vm \mid 5^KN'$, a class of Statement 4. Then $v \le K$, $m \mid N'$,
so $c \equiv n_K \equiv u \pmod{5^v}$ and $c \equiv n_K \equiv 1 \pmod m$. If $v \le 1$, then $c \equiv 1 \pmod{5^vm}$
(as $u \equiv 1 \bmod 5$): the class contains 1, against Statement 6. If $v \ge 2$, it is a class of level $5^v$
through $u$ with cofactor $m \mid N'$: excluded by (b). For the first consequence note that $n_K$ belongs to the
set ($K \ge 2$). For the last one apply Statement 7 with $S = \{5\}$, $N = 25$ and the integer $u$ itself as the
point: one of the classes is $\{5\}$-anchored, of some level $5^v$, through $u$; $v = 1$ is impossible as before;
by (a) it is, or lies in, a class through $u$ of the first four kinds with a cofactor $m_0$ dividing its
cofactor $m$, and (b) excludes $m_0 \le 1\,000\,000$ and $m_0 \mid 46\,581\,791\,256$, hence the same for $m$;
and $v \ge 10$ because the residues 6, 21 are open up to the level $5^9$ (15 (c), (d)). ∎

**(d) The same for the residues $26, 51, 76, 101$ modulo 125 (computer-assisted).** For
$u \in \{26, 51, 76, 101\}$ there is no class of Statement 4 through $u$, of any level $5^v \ge 125$, with a
cofactor dividing $46\,581\,791\,256$ (`point_check.py div 46581791256 26 51 76 101`, log
`work/point_div_big_b.log`), and none with a cofactor $m \le 200\,000$ (`work/point_upto_200000_b.log`). Hence, as in (c): for $N' = L_5/25$ or
$N' = 46\,581\,791\,256$ and every $K \ge 3$, the integer $n_K \ge 2$ with $n_K \equiv u \pmod{5^K}$,
$n_K \equiv 1 \pmod{N'}$ lies in no class of Statement 4 with modulus dividing $5^KN'$. (Proof as in (c); a class
$c \bmod 5^vm$ containing $n_K$ with $v \le 2$ has $c \equiv u \equiv 1 \pmod{25}$ and $c \equiv 1 \pmod m$, so it
contains 1; the same remark shows that the lower level $v_0$ in (a) is $\ge 3$.) Together with (c) and
Statement 6: **of the seven residues $1, 26, 51, 76, 101, 6, 21$ modulo 125 that Statement 12 (a) leaves open
for $n \equiv 1 \pmod{278460}$, $n \equiv 1 \pmod{23}$, none can be proved by classes of Statement 4 whose moduli
divide $5^K\cdot L_5$, for any $K$.** (For the residues $\equiv 4, 6 \bmod 23$ see the last paragraph.)

*What is proved and what is not.* (a) and (c) are paper proofs; (b) is a finite computation in exact integer
arithmetic with a program of about a hundred lines that is tested against brute force; nothing is formalised.
This is the first statement here that excludes a whole *kind* of proof for an open class other than $(1,1)$:
however far one subdivides by powers of 5, the integers $n_K$ stay uncovered as long as the other primes are
those of $L_5$ (or all primes up to 29, with the exponents above). It does **not** show that the classes cannot
be proved at all: a class through the point 6 or 21 with a large cofactor (beyond the ranges of (b)) is not
excluded — (a) only says that such a class of level $5^v$ needs a cofactor of size at least about $5^{v/4}$
($5^{v/2}$ for Ib), and (b) that none exists in the ranges tested. The same method should work for the open
classes $(6,21)$, $(4,21)$, $(4,1)$, with the base $\{5, 23\}$ and integer points that are $\equiv 21, 21, 76
\pmod{125}$ and $\equiv 6, 4, 4 \pmod{23}$, for instance $1271$, $2396$, $326$ (not $121$ and $96$: these are
$\equiv 121, 96 \bmod 125$ and lie in classes of Statement 12 — `work/point_div_55692_s23.log` shows the program
finding exactly these classes, and none through 326 with a cofactor dividing $55692$ and a modulus prime to
23): for Ib one may assume that the part of $w$ made of 5 and 23 is one of $1, 5, 23, 115$ (replace $(w, X)$ by
$(w/p^2, pX)$), and then the argument of (a) bounds the level $P = 5^a23^b$ by a multiple of $m^2$; but the
reductions of Statement 14 (a) for IIb, Ic, IIc do not hold for the base $\{5,23\}$ and these families need
their own bounds. This is **not done**; whether $1271$ and $2396$ are good points (open at the deeper levels)
is not checked either. (Session 8: Statement 17 settles the case in which 23 enters the modulus to the first
power only, by another route — the point stays the integer 21 resp. 1, and the residue modulo 23 is carried
by the cofactor. A fixed power of 23, e.g. $23^2$, can be put into the cofactor in the same way, 17 (f);
unbounded powers of 23 remain not done.)

## Statement 17 (a class through an integer point with an arbitrary residue at the cofactor; none of the 13 classes left modulo $25L$ — so none of the six open classes — can be proved with powers of 5 and the primes of $L_5$; session 8)

*Notation.* Let $u \ge 1$ be an integer with $u \equiv 1 \pmod 5$, $m \ge 1$ prime to 5, $\rho$ an integer
**prime to $m$**, and $v \ge 0$. A class $c \bmod 5^vm$ of Statement 4 (modulus exactly $5^vm$) is called a class
*of level $5^v$ through $u$ with cofactor $m$ and residue $\rho$* if $c \equiv u \pmod{5^v}$ and
$c \equiv \rho \pmod m$; it then contains every integer $n \equiv u \pmod{5^v}$, $n \equiv \rho \pmod m$.
Statement 16 is the case $\rho = 1$, $v \ge 2$. For $v \ge 1$ let $R, R'$ be the integers in $[1, 5^vm)$ with
$$R \equiv -u,\ \ R' \equiv -u^{-1} \pmod{5^v},\qquad R \equiv -\rho,\ \ R' \equiv -\rho^{-1} \pmod m$$
(they are not divisible by 5, hence not 0). If $5^v > u$, then as in Statement 16
$R = 5^vs - u$ and $uR' = 5^vs' - 1$ with integers $1 \le s \le m$, $1 \le s' \le um$.

**(a) All seven families, with level bounds (paper proof).** Let $c \bmod 5^vm$ be a class of level $5^v$ through
$u$ with cofactor $m$ and residue $\rho$. Then one of the following holds, according to its family.

* **IIc**: $v = 0$, $m = 5wYh - 1$ and $-5wY^2 \equiv \rho \pmod m$. All other families have $v \ge 1$.
* **Ib** $(w, X, d, k)$: $w = 5^iw'$, $X = 5^{v-1-i}X'$ with $w'X' = m$, $0 \le i \le v-1$, and with
  $N = 1 + 5^ew'X'^2$, $e = 2v-1-i$: $d = R$ and $R \mid N$, or $k = R'$ and $R' \mid N$.
  If $i \ge 2$, the class is contained in a class of Ib of a level $5^{v_0}$, $1 \le v_0 < v$, through $u$ with
  the same cofactor $m$ and the same residue $\rho$, whose $w$ is not divisible by 25.
  If $i \le 1$ and $5^v > u$: $5^v \le u(25u^2+1)m^2 + 1$.
* **IIa** $(Y, Z, h, k)$: $k = R$, $R \mid Y + Z$, $YZ = 5^{v-1}m$; if $5^v > u$: $5^v \le \max(m^2+1,\ u(m+1))^2$.
* **Ia** $(X, Y, h, k)$: $k = R'$, $R' \mid X + Y$, $XY = 5^{v-1}m$; if $5^v > u$: $5^v < (u^2m^2+1)^2$.
* **Id** $(X, h, c_0, w_0)$: $c_0 \mid m$, $5^v \mid c_0 + u$, $Xh = 5^{v-1}m/c_0$, $\gcd(X, c_0) = 1$,
  $w_0 \equiv -(5X^2)^{-1} \pmod{c_0}$; so $5^v \le m + u$.
* **IIb** $(w, Y, k)$: $k \mid m$, $5^v \mid k + u$, $wY = 5^{v-1}m/k$; so $5^v \le m + u$.
* **Ic** $(w, h, c_0, X_0)$: $c_0 \mid m$, $5^v \mid c_0 + u$, $wh = 5^{v-1}m/c_0$, $\gcd(wh, c_0) = 1$,
  $X_0 \equiv \rho\,(5wh)^{-1} \pmod{c_0}$ (and $c_0 \mid 1 + 5wX_0^2$); so $5^v \le m + u$.

Conversely, in each case the data listed determine the class, and whether it is a class of the family through
$u$ with residue $\rho$ is tested by the divisibility stated (Ib, IIa, Ia) resp. by computing its residue from
Statement 4 (IIc, Id, IIb, Ic). Hence **for given $(u, m, \rho)$ the classes of Statement 4 through $u$ with
cofactor $m$ and residue $\rho$, of all levels, are found by a finite computation**: level 0, and the levels
$v \ge 1$ with $5^v \le B(u,m) := \max\bigl(u(25u^2+1)m^2+1,\ \max(m^2+1, u(m+1))^2,\ (u^2m^2+1)^2,\ m+u\bigr)$ (this
includes all $v$ with $5^v \le u$, where $u$ may be replaced by $u \bmod 5^v$; and $B(u,m) \le 27u^4m^4$); the only classes not listed
directly are those of Ib with $25 \mid w$, and each of them lies in a listed class of Ib with the same $m$, $\rho$.

*Proof.* The moduli $5YZ$, $5wYk$, $5XY$, $5wX$, $5whc_0$, $5Xhc_0$ of the families other than IIc are divisible
by 5, and the modulus $5wYh - 1$ of IIc is not; this gives the first item (the class of IIc is $-5wY^2$).

*Ib.* $5wX = 5^vm$ gives the shape of $w, X$, and $dk = 1 + 5wX^2 = N$ with $e = 1 + i + 2(v-1-i)$. The class is
$-d$, so $d \equiv -c$, and $dk \equiv 1 \pmod{5wX}$ gives $k \equiv -c^{-1} \pmod{5^vm}$; that is $d \equiv R$,
$k \equiv R' \pmod{5^vm}$. As $dk = 1 + 5wX^2 < (5wX)^2$, one of $d, k$ is smaller than $5^vm$, hence equal to
$R$ resp. $R'$. Conversely, if $R \mid N$ then $(w, X, R, N/R)$ are parameters of Ib with class $-R \equiv c$;
if $R' \mid N$ then $(w, X, N/R', R')$ are, and $N/R' \equiv R'^{-1} \equiv -c$. If $i \ge 2$:
$(w/25, 5X, d, k)$ are parameters of Ib with the same $5wX^2$, modulus $5^{v-1}m$, and their class
$-d \bmod 5^{v-1}m$ contains the given one, so it passes through $u$ with residue $\rho$; repeating this one
reaches $i \in \{0,1\}$ at the level $v_0 = \lceil (e+1)/2 \rceil \ge 1$ ($e \ge v \ge 1$ because $i \le v-1$).
The bound for $i \le 1$ is proved word for word as in 16 (a): that proof uses only $R = 5^vs - u$ with
$s \le m$, resp. $uR' = 5^vs' - 1$ with $s' \le um$, and $w'X'^2 \le m^2$ (for $R \mid N$:
$5^{1+i}s^2N \equiv 5^{1+i}s^2 + u^2w'X'^2 \pmod R$, so $5^v \le R + u \le (25 + u^2)m^2 + u$; for $R' \mid N$:
$5^{1+i}s'^2N \equiv 5^{1+i}s'^2 + w'X'^2 \pmod{R'}$, so $5^v \le uR' + 1 \le u(25u^2+1)m^2 + 1$, the larger bound).

*IIa, Ia.* The class of IIa is $-k \bmod 5YZ$, that of Ia is $\{n : nk \equiv -1 \bmod 5XY\}$; so $k \equiv -c$
resp. $k \equiv -c^{-1} \pmod{5^vm}$, and $1 \le k \le Y + Z \le YZ + 1 = 5^{v-1}m + 1 < 5^vm$ (the same for Ia).
So $k = R$ resp. $k = R'$, and $k$ divides $Y + Z$ resp. $X + Y$ by the definition of the family; conversely
such a divisor gives the class. The bounds are those of 16 (a), whose proofs again use only $s \le m$,
$s' \le um$.

*Id.* $c_0$ divides $1 + 5w_0X^2$, so it is prime to $5X$; as $5Xhc_0 = 5^vm$, $c_0 \mid m$ and $5^v \mid 5Xh$. The
class is $5w_0Xh - c_0 \equiv -c_0 \pmod{5^v}$, so $5^v \mid c_0 + u$ and $5^v \le c_0 + u \le m + u$; and
$5w_0X^2 \equiv -1$ determines $w_0$ modulo $c_0$, which is all the class depends on.

*IIb.* The class is $c = -k - 5wY^2 \equiv -k \pmod 5$, so $k \equiv -u \equiv -1 \pmod 5$: $k$ is prime to 5,
$k \mid m$ and $5^v \mid 5wY$. Then $c \equiv -k \pmod{5^v}$, i.e. $5^v \mid k + u$, and $5^v \le m + u$.

*Ic.* $c_0 \mid 1 + 5wX_0^2$ is prime to $5w$, so $c_0 \mid m$ and $5^v \mid 5wh$; the class is
$c = 5whX_0 - c_0 \equiv -c_0 \pmod{5^v}$, so $5^v \mid c_0 + u$. The number $\gcd(h, c_0)$ divides $c$ and $m$,
hence $\rho$ (as $c \equiv \rho \bmod m$), hence $\gcd(\rho, m) = 1$; so $h$ is prime to $c_0$, and
$5whX_0 \equiv c \equiv \rho \pmod{c_0}$ determines $X_0$ modulo $c_0$. ∎

**(b) The computation (computer-assisted; `work/point_rho.py`).** The program runs through the conditions of
(a) for given $(u, m, \rho)$, level 0 and all levels $5^v \le B(u, m)$, in exact integer arithmetic, and prints
every class it finds ("hit"). In 1. to 3. $\rho$ is of the form $\rho \equiv g \pmod{23}$, $\rho \equiv 1$ modulo
the part of $m$ prime to 23, with $g \in \{1, 4, 6\}$ (other residues occur in (e) and (f)).

1. *The 13 classes modulo $25L$.* For each of the 13 pairs $(g, u)$ with $g = 1$,
   $u \in \{1, 26, 51, 76, 101, 6, 21\}$; $g = 4$, $u \in \{1, 26, 76, 101, 21\}$; $g = 6$, $u = 21$, and each of
   the 144 divisors $m$ of $L_5/25 = 1\,280\,916 = 2^2\cdot3^2\cdot7\cdot13\cdot17\cdot23$: **no hit**
   (`work/point_rho_open25.log`; levels up to $5^{46}$ occur; the whole run takes a few seconds).
2. *The class $(6,21)$, larger cofactors.* $g = 6$, $u = 21$: no hit for the 2048 divisors $m$ of
   $46\,581\,791\,256 = 2^3\cdot3^3\cdot7\cdot11\cdot13\cdot17\cdot19\cdot23\cdot29$ (`point_rho_big_6_21.log`),
   and no hit for $m = 23m_0$ with $m_0 \le 300\,000$ prime to $5\cdot23$ (229565 cofactors;
   `point_rho_upto_300000_6_21.log`, about seven minutes beside other runs; `point_rho_upto_50000_6_21.log` is
   the first part).
3. *The classes $(4,21)$ and $(4,1)$, larger cofactors.* $g = 4$, $u \in \{21, 1\}$: no hit for the 1024 divisors
   $m$ of $1\,606\,268\,664 = 2^3\cdot3^3\cdot7\cdot11\cdot13\cdot17\cdot19\cdot23$; for the divisors of
   $46\,581\,791\,256$ (which has the factor 29), and for $m = 23m_0$, $m_0 \le 50\,000$ prime to $5\cdot23$,
   **exactly one hit** in each of the four runs, always the same class: family Ic,
   $(w, h, c_0, X_0) = (1, 58, 1449, 572)$, level 5, $m = 84042 = 23\cdot3654$ — the class
   $164431 \bmod 420210$ of Statement 8b, which needs the prime 29 (`point_rho_g4.log`,
   `point_rho_upto_50000_4_21.log`, `point_rho_upto_50000_4_1.log`).

*Checks of the program.* (i) `point_rho.py selftest 3 48` and `selftest 4 16`: for every modulus $M = 5^vm$
with $1 \le v \le 3$, $m \le 48$ (resp. $v \le 4$, $m \le 16$), $5 \nmid m$, and every residue $c \bmod M$ with
$c \equiv 1 \pmod 5$, $\gcd(c, m) = 1$, the statement "some class of Statement 4 with modulus dividing $M$
contains $c \bmod M$" is decided twice: by an enumeration of all classes of the seven families straight from
Statement 4 (function `brute_classes`), and by the program (a hit for $(c \bmod 5^v,\ m_2,\ c \bmod m_2)$ at a
level $\le v$, for some $m_2 \mid m$). The two answers agree for all 18476 resp. 9984 residues, of which 12463
resp. 7090 are covered (`point_rho_selftest_3_48.log`, `point_rho_selftest_4_16.log`); the same test for the
cofactors $m \in \{23, 46, 69, 138, 161, 299, 391, 483, 609, 667\}$ (multiples of 23 and of 29) and $v \le 3$:
64976 residues, 53395 covered, all agree (`point_rho_selftestm_3.log`). (ii) Positive controls
with $m \mid 1\,280\,916$ (`point_rho_controls.log`): the program finds the classes of Statement 8
($g = 6$, $u = 1$: Ic with $c_0 = 1449$), of `mod_3450_2881` ($g = 6$, $u = 6$: IIb $(w,Y,k) = (1,10,69)$; also the
larger class $1156 \bmod 1725$, Ic $(w,h,c_0,X_0) = (1,5,69,49)$, which contains it), of `mod_12075_7456`
($g = 4$, $u = 6$: Ic $(1, 35, 69, 43)$), of Statement 12c ($g = 4$, $u = 51$: Ib $(d,k) = (9449, 3674)$), of
Statement 12 (b) ($g = 6$, $u = 46$) and of `mod_25_11`. (iii) For $g = 1$ it reproduces the empty results of
16 (b), (d) for the divisors of $1\,280\,916$, and the hit in 3. is the known class of Statement 8b.

**(c) Corollary (powers of 5 never help, for any of the open classes).** Let $(g, u)$ be one of the 13 pairs of
(b) 1., let $K \ge 3$, and let $n_K \ge 2$ be an integer with
$$n_K \equiv u \pmod{5^K},\qquad n_K \equiv g \pmod{23},\qquad n_K \equiv 1 \pmod{55692}$$
($55692 = 2^2\cdot3^2\cdot7\cdot13\cdot17$, $23\cdot55692 = L_5/25$). Then **$n_K$ lies in no class of Statement 4
whose modulus divides $5^K\cdot L_5/25$.** As $n_K \equiv 1 \pmod{278460}$ and $n_K \equiv u \pmod{125}$, $n_K$
belongs to the class modulo $25L$ given by $(g, u)$. Hence: **none of the 13 classes modulo $25L$ that are not
proved (Statement 12c), and none of the six open classes modulo $L_5$ (Statement 13), is covered by finitely
many classes of Statement 4 with moduli dividing $5^K L_5$, for any $K$.** To prove one of them completely by
congruence identities, one needs a new prime or a higher power of one of $2, 3, 7, 13, 17, 23$. (For $g = 1$
this is 16 (c), (d) and Statement 6; for $g = 4$ and $g = 6$ it is new.)

*Proof.* Let $n_K \equiv c \pmod M$, a class of Statement 4 with $M = 5^vm \mid 5^K\cdot1\,280\,916$. Then
$v \le K$, $m \mid 1\,280\,916$, $c \equiv u \pmod{5^v}$ and $c \equiv \rho := n_K \pmod m$, where $\rho$ is prime
to $m$ ($n_K \equiv g$ modulo 23 and $\equiv 1$ modulo the other primes of $m$): a class of level $5^v$ through
$u$ with cofactor $m$ and residue $\rho$. By (a) it is found by the computation of (b) for $(u, m, \rho)$, or
lies in a class that is; (b) 1. finds none. Each of the six classes modulo $L_5$ contains one of the 13 classes
modulo $25L$ (take $u \in \{1, 6, 21\}$). ∎

*The same with more primes (from (b) 2., 3.).* The runs of (b) 2., 3. go through **all** divisors $m$ of the
number $N''$ in question, with the residue $\rho \equiv g \pmod{23}$, $\rho \equiv 1 \pmod{N''/23}$. So the proof
above gives, for every $K \ge 2$: the integer $n \ge 2$ with $n \equiv 21 \pmod{5^K}$, $n \equiv 6 \pmod{23}$,
$n \equiv 1 \pmod{N''/23}$, $N'' = 46\,581\,791\,256 = 2^3\cdot3^3\cdot7\cdot11\cdot13\cdot17\cdot19\cdot23\cdot29$,
lies in no class of Statement 4 with modulus dividing $5^KN''$; and for $u \in \{21, 1\}$ the integer with
$n \equiv u \pmod{5^K}$, $n \equiv 4 \pmod{23}$, $n \equiv 1 \pmod{N''/23}$,
$N'' = 1\,606\,268\,664 = 2^3\cdot3^3\cdot7\cdot11\cdot13\cdot17\cdot19\cdot23$, lies in no class with modulus
dividing $5^KN''$. Hence **the open class $(6,21)$ is not covered by classes of Statement 4 whose moduli divide
$5^K\cdot2^3\cdot3^3\cdot7\cdot11\cdot13\cdot17\cdot19\cdot23\cdot29$, and the classes $(4,21)$, $(4,1)$ not by
classes whose moduli divide $5^K\cdot2^3\cdot3^3\cdot7\cdot11\cdot13\cdot17\cdot19\cdot23$**, for any $K$ (for
$(1,6)$, $(1,21)$ this is 16 (c), with the first of the two numbers).

**(d) Corollary (what any proof of $(6,21)$, $(4,21)$, $(4,1)$ must contain).** Let $(g, u)$ be $(6, 21)$,
$(4, 21)$ or $(4, 1)$, let $N_0 \ge 1$ be prime to $5\cdot23$, and suppose that finitely many classes of
Statement 4 cover $\{n \ge 2 : n \equiv u \pmod{25},\ n \equiv g \pmod{23},\ n \equiv 1 \pmod{N_0}\}$ (for
$N_0 = 55692$: the open class). Then one of these classes has a modulus $M = 5^v\,23^b\,M'$
($M'$ prime to $5\cdot23$) of one of the following kinds:

* $b \ge 2$: the modulus is divisible by $23^2$;
* $b = 1$, $M' > 50\,000$ (for $(6,21)$: $M' > 300\,000$), and $23M' \nmid 46\,581\,791\,256$;
* $b = 0$ (only for $u = 21$): $v \ge 10$, $M' > 1\,000\,000$ and $M' \nmid 46\,581\,791\,256$;
* only for $g = 4$: the class is $164431 \bmod 420210$ (Statement 8b; $b = 1$, $v = 1$, $M' = 3654 = 2\cdot3^2\cdot7\cdot29$).

*Proof.* Let $K \ge 2$ be at least the exponent of 5 in each modulus of the cover, and $U$ an integer with
$U \equiv u \pmod{5^K}$, $U \equiv g \pmod{23}$. Statement 7 with $S = \{5, 23\}$, $N = 575$, $N' = N_0$, $a = U$
and the point $U$ gives a class $c \bmod M$ of the cover with $c \equiv 1 \pmod{M'}$,
$c \equiv U \pmod{5^v23^b}$ and $5^v23^b > 1$. As $v \le K$: $c \equiv u \pmod{5^v}$. Let $b = 1$. Then
$c \equiv g \pmod{23}$, so the class is of level $5^v$ through $u$ with cofactor $m = 23M'$ and the residue
$\rho \equiv g \pmod{23}$, $\rho \equiv 1 \pmod{M'}$; by (a) the program lists it for $(u, m, \rho)$, or (Ib with
$25 \mid w$) lists a class of Ib with the same $m$ that contains it. By (b) 2., 3. there is no hit if
$M' \le 50\,000$ (for $(6,21)$: $M' \le 300\,000$) or $m \mid 46\,581\,791\,256$, except, for $g = 4$, the one class of Statement 8b; that hit is
of family Ic, so no class of Ib is listed for these $m$, and the class of the cover is then the class of
Statement 8b itself. Let $b = 0$. Then $v \ge 1$, $c \equiv u \pmod{5^v}$ and $c \equiv 1 \pmod{M'}$. For $u = 1$
the class would contain 1, against Statement 6. For $u = 21$ and $v = 1$ likewise; for $v \ge 2$ it is a class of
level $5^v$ through 21 with cofactor $M'$ in the sense of Statement 16: by 16 (a) it is, or lies in, a class
through 21 of the first four kinds there with a cofactor $m_0 \mid M'$, 16 (b) excludes $m_0 \le 1\,000\,000$
and $m_0 \mid 46\,581\,791\,256$ (hence the same for $M'$), and $v \ge 10$ because the residue 21 is reached by
no $\{5\}$-anchored class up to the level $5^9$ (15 (c), (d)). ∎

**(e) The prime 29 does not close the classes $(4,1)$, $(4,21)$ either (computer-assisted).** The class of
Statement 8b proves the part $n \equiv 1 \pmod{29}$ of the residue 4 modulo 23. For the other residues
$r \in \{2, \dots, 28\}$ modulo 29, `point_rho.py r29` runs the computation of (b) for $g = 4$, $u \in \{1, 21\}$,
the 144 divisors $m$ of $29\cdot1\,280\,916 = 37\,146\,564$ that are divisible by 29, and the residue
$\rho \equiv 4 \pmod{23}$, $\rho \equiv r \pmod{29}$, $\rho \equiv 1 \pmod{55692}$ (`work/point_rho_r29.log`).
Result: **no hit** for $u = 1$ and $r \in \{2, 5, 6, 8, 21\}$, and for $u = 21$ and $r = 5$; for all other $r$
there are hits (classes of the levels $5^0$ to $5^4$, e.g. $61 \bmod 290$ for $r = 3$; a hit means only that
some class passes through the integer point, not that the residue $r$ is proved). Hence, for
$u \in \{1, 21\}$ and every $K \ge 2$: **the integer $n \ge 2$ with $n \equiv u \pmod{5^K}$, $n \equiv 4 \pmod{23}$,
$n \equiv 5 \pmod{29}$, $n \equiv 1 \pmod{55692}$ lies in no class of Statement 4 whose modulus divides
$5^K\cdot29\cdot L_5/25$.** So the open classes $(4,1)$ and $(4,21)$ are not covered by finitely many classes of
Statement 4 with moduli dividing $5^K\cdot29\cdot L_5$, for any $K$: the prime 29, which Statement 8b needs,
gives a part of them (one of the 28 residues prime to 29 completely) but not the classes.

*Proof.* Let the integer lie in a class $c \bmod 5^vm$ with $m \mid 37\,146\,564$. If $29 \nmid m$, then
$m \mid 1\,280\,916$ and the class is one through $u$ with cofactor $m$ and the residue of (b) 1. for
$g = 4$: no hit there. If $29 \mid m$, it is a class through $u$ with cofactor $m$ and the residue $\rho$ above
(prime to $m$) with $r = 5$: no hit either. By (a) these computations find the class or a class containing
it. ∎

**(f) One further prime factor is never enough (computer-assisted survey).** Let $Q \ne 5$ be a prime in the
range of the table below, and $N_Q = Q\cdot L_5/25 = Q\cdot1\,280\,916$: for $Q \in \{2, 3, 7, 13, 17, 23\}$ this
allows one more power of a prime of $L_5$ (moduli divisible by $2^3$, $3^3$, $7^2$, $13^2$, $17^2$, $23^2$), for
the other $Q$ a new prime. For each of the five open classes $(g, u) \ne (1,1)$ and each residue $\rho$ modulo
$N_Q$ that is prime to $N_Q$ and reduces modulo $1\,280\,916$ to the residue of the class
($\rho \equiv g \bmod 23$, $\rho \equiv 1 \bmod 55692$; there are $Q$ resp. $Q - 1$ such $\rho$),
`point_rho.py extra` runs the computation of (b) for $(u, m, \rho)$ and all divisors $m$ of $N_Q$ that do not
divide $1\,280\,916$ (log `work/point_rho_extra_61.log`; table by `work/extra_table.py`). The table gives the
number of residues $\rho$ **without any hit**, and one of them modulo the power of $Q$ in $N_Q$:

| $Q$ | residues $\rho$ modulo | $(6,21)$ | $(4,21)$ | $(4,1)$ | $(1,21)$ | $(1,6)$ |
|---|---|---|---|---|---|---|
| 23 | 529 | 17 of 23 (e.g. 6) | 20 of 23 (e.g. 4) | 20 of 23 (e.g. 4) | 23 of 23 (e.g. 1) | 23 of 23 (e.g. 1) |
| 2 | 8 | 2 of 2 (e.g. 1) | 2 of 2 (e.g. 1) | 2 of 2 (e.g. 1) | 2 of 2 (e.g. 1) | 2 of 2 (e.g. 1) |
| 3 | 27 | 1 of 3 (e.g. 1) | 1 of 3 (e.g. 1) | 3 of 3 (e.g. 1) | 1 of 3 (e.g. 1) | 3 of 3 (e.g. 1) |
| 7 | 49 | 3 of 7 (e.g. 1) | 4 of 7 (e.g. 1) | 3 of 7 (e.g. 1) | 4 of 7 (e.g. 1) | 3 of 7 (e.g. 1) |
| 13 | 169 | 12 of 13 (e.g. 1) | 12 of 13 (e.g. 1) | 13 of 13 (e.g. 1) | 12 of 13 (e.g. 1) | 9 of 13 (e.g. 1) |
| 17 | 289 | 17 of 17 (e.g. 1) | 17 of 17 (e.g. 1) | 17 of 17 (e.g. 1) | 17 of 17 (e.g. 1) | 16 of 17 (e.g. 1) |
| 11 | 11 | 2 of 10 (e.g. 1) | 3 of 10 (e.g. 1) | 4 of 10 (e.g. 1) | 4 of 10 (e.g. 1) | 3 of 10 (e.g. 1) |
| 19 | 19 | 1 of 18 (e.g. 1) | 2 of 18 (e.g. 1) | 2 of 18 (e.g. 1) | 2 of 18 (e.g. 1) | 2 of 18 (e.g. 1) |
| 29 | 29 | 2 of 28 (e.g. 1) | 1 of 28 (e.g. 5) | 5 of 28 (e.g. 2) | 3 of 28 (e.g. 1) | 8 of 28 (e.g. 1) |
| 31 | 31 | 12 of 30 (e.g. 1) | 11 of 30 (e.g. 1) | 12 of 30 (e.g. 1) | 12 of 30 (e.g. 1) | 14 of 30 (e.g. 1) |
| 37 | 37 | 9 of 36 (e.g. 1) | 9 of 36 (e.g. 1) | 10 of 36 (e.g. 1) | 8 of 36 (e.g. 1) | 14 of 36 (e.g. 1) |
| 41 | 41 | 13 of 40 (e.g. 1) | 15 of 40 (e.g. 1) | 17 of 40 (e.g. 1) | 18 of 40 (e.g. 1) | 14 of 40 (e.g. 1) |
| 43 | 43 | 4 of 42 (e.g. 1) | 3 of 42 (e.g. 1) | 5 of 42 (e.g. 1) | 6 of 42 (e.g. 1) | 8 of 42 (e.g. 1) |
| 47 | 47 | 12 of 46 (e.g. 1) | 11 of 46 (e.g. 1) | 13 of 46 (e.g. 1) | 12 of 46 (e.g. 1) | 14 of 46 (e.g. 1) |
| 53 | 53 | 26 of 52 (e.g. 1) | 29 of 52 (e.g. 1) | 26 of 52 (e.g. 1) | 28 of 52 (e.g. 1) | 27 of 52 (e.g. 1) |
| 59 | 59 | 17 of 58 (e.g. 1) | 18 of 58 (e.g. 1) | 20 of 58 (e.g. 1) | 20 of 58 (e.g. 1) | 21 of 58 (e.g. 1) |
| 61 | 61 | 27 of 60 (e.g. 1) | 28 of 60 (e.g. 1) | 39 of 60 (e.g. 1) | 29 of 60 (e.g. 1) | 32 of 60 (e.g. 1) |

(The table covers every prime $Q \le 61$ except 5; the run takes about nine minutes on 16 cores. For the primes
of $L_5$ the residue is given modulo the next power: e.g. for $Q = 23$ and $(6,21)$ the residue $6 \bmod 529$.)

**In every case there is a residue without hit.** Hence, for each of the five classes, each $Q$ of the table,
such a residue $\rho$ and every $K \ge 2$: the integer $n \ge 2$ with $n \equiv u \pmod{5^K}$,
$n \equiv \rho \pmod{N_Q}$ belongs to the open class and lies in no class of Statement 4 whose modulus divides
$5^KN_Q$. So **no open class is covered by finitely many classes of Statement 4 whose moduli all divide
$5^K\cdot Q\cdot L_5$, for any $K$ and any single prime $Q$ of the table** (for the class $(1,1)$ this holds
trivially, Statement 6): the least common multiple of the moduli of a proof of an open class must contain,
beyond $L_5$ and powers of 5, at least two further prime factors counted with multiplicity, or a prime above
the table.

*Proof.* A class $c \bmod 5^vm$ of Statement 4 with $m \mid N_Q$ containing $n$ is a class through $u$ with
cofactor $m$ and residue $\rho$ (prime to $m$). If $m \mid 1\,280\,916$, the residue is that of (b) 1.: no hit.
Otherwise $m$ is one of the cofactors of the survey: no hit for this $\rho$. By (a) the class, or a class
containing it with the same $m$ and $\rho$, would be a hit. ∎

*Remarks.* For $Q = 23$ and the class $(6,21)$ the six lifts of 6 modulo 529 *with* a hit are
$29, 75, 167, 213, 351, 443$ — exactly the lifts that the bounded search of session 3 found covered with
moduli $\le 10^5$ (C5, `tree523.py`; its seventh lift 489, found with moduli $\le 2.5\cdot10^5$, needs a cofactor
outside $N_{23}$): an independent confirmation of the program. For $Q = 29$ the rows of $(4,21)$ and $(4,1)$
repeat (e) (there the residue $1 \bmod 29$ has the hit of Statement 8b). For a new prime $Q$ the residue
$\rho \equiv 1 \pmod Q$ is one of those without hit in every row except these two: that is the anchored point
of Statement 7, now with $Q$ in the cofactor.

*What is proved and what is not.* (a), (c), (d), (e), (f) are paper proofs resting on the finite computations
(b), (e), (f), which are done by a program of about 250 lines in exact integer arithmetic, tested against brute
force; nothing here is formalised in Lean. (c) is the complete answer to "does subdividing by 5 help?" for the
modulus $L_5$: **no**, for every open class — although *parts* of the classes do get proved at deeper levels
(Statement 14 (c): e.g. $n \equiv 176, 451 \bmod 625$), each class keeps the integers $n_K$. (f) says the same
when one further prime factor is allowed. Not shown: that the classes cannot be proved at all — a cover whose
moduli have two or more further prime factors together (for instance $23^3$, or $23^2\cdot29$), or a prime
above the range of (f), is not excluded. The method treats any *fixed* finite set of primes and exponents
outside 5 by a finite computation, because the cofactor may carry any residue; what it cannot do is let the
cofactor grow without bound, which is the content of the open counting problem of C8. The runs of (b) 3. with
$m = 23m_0$ stop at $m_0 = 50\,000$ only for lack of time; they are cheap (under a minute each; the run to
$300\,000$ in (b) 2. took seven minutes).

## Computations (not proofs) — what the searches of sessions 2 to 6 found

These are outputs of the scripts named; they are evidence, not theorems, except where a Statement is quoted.

**C1. Residues anchored at 23** (`work/reach.py 23 400000`: every class of the seven families with modulus
$M \le 4\cdot10^5$, $23 \,\|\, M$, *without* restricting $M$ to divisors of some $L$). Anchored within this bound:
every residue $2, \dots, 22$ except 4; the residue 6 only once, by the class of Statement 8. The class that
anchors 4 (Statement 8b, modulus 420210) lies just beyond the bound: it was found by the targeted search of
Statement 10 — a warning about bounded searches of this kind. A later brute-force run to $10^6$
(`work/lifts.py 23 1000000 4 6`) finds it too and agrees: no residue $2..22$ is left unanchored. The same run
gives, for moduli $\le 10^6$ divisible by $23^2$: 5 of the 23 lifts of the residue 4 modulo $23^2$ are anchored,
and 6 of the 23 lifts of the residue 6.

**C2. Other primes** (`work/reach_many.py 60000 ...`: moduli $\le 60000$, $p \,\|\, M$). Residues in
$2..p-1$ not anchored at $p$ within this bound:
$p = 2, 3, 7, 13, 17$: none. $p = 11$: 3, 4, 5, 9, 10. $p = 19$: 2, 7, 10, 11. $p = 23$: 4. $p = 29$: 8 residues.
$p = 31$: 13. $p = 37$: 10. $p = 41$: 16. $p = 43$: 5. $p = 47$: 10. $p = 53$: 18. $p = 59$: 18.
($p = 5$ was not run: 5 divides almost every modulus and plays a different role.) These lists can only shrink
when the bound grows: for 23 the residue 6 appears only at modulus 36225, and the residue 4 only at modulus
420210, beyond this bound (Statement 10); for the other primes the true lists are not known. By Corollary 7a, for
a modulus $pL'$ with $p \nmid L'$ the number of open classes is at least 1 + (number of residues not anchored at
$p$ with a cofactor dividing $L'$). Within the bound, 2, 3, 7, 13, 17 (the primes of Stewart's modulus besides 5)
are the only primes below 60 at which every residue $\ne 1$ is anchored, and for them small cofactors suffice
(at most 5, 5, 10, 70 for 3, 7, 13, 17). This is the structural reason for the shape of Stewart's modulus.

**C3. The choice of $L$** (`work/explore3.py 2 50`): among $L = 278460\cdot k$, $2 \le k \le 50$ (all seven
families), the uncovered share among the classes coprime to $L$ is smallest for $k = 23$ (and equal for $k = 46$):
$2.47\cdot10^{-6}$. Next: $k = 38$ ($3.5\cdot10^{-6}$), $k = 43$ ($3.9\cdot10^{-6}$), $k = 19$ ($5.0\cdot10^{-6}$).
For comparison $5L = 32\,022\,900$ has 6 open classes of 6082560 ($9.9\cdot10^{-7}$), and $19L$ about
$4.6\cdot10^{-7}$ (session 1).

**C4. Proving an open class by subdivision** (`work/cover.py`). A theorem `mod_M_r` need not come from one
identity with modulus dividing $M$: one may split the class $r \bmod M$ into the classes $r + jM \bmod tM$ and
prove each, recursively, with identities of larger moduli; the moduli used inside a proof do not enter $L$.
`cover.py` searches such trees and writes the Lean proof (tested: `mod_35_16`, `mod_85_41` are generated and
compile; they are not in the build because they are redundant). For the open class $5012281 \bmod L$
(residue 6 mod 23) the search did **not** close (depth 3 with the two best splits per node, splits by the primes
$\le 31$: finished without a tree; a depth-5 run was stopped after 14 minutes without a tree).
What it shows: splitting by 5 covers four of the five subclasses modulo $5L$ and leaves $n \equiv 21 \pmod{25}$;
from there every split leaves at least one subclass: the split by 3 leaves $n \equiv 1 \pmod{27}$, by 19 leaves
$n \equiv 1 \pmod{19}$, by 5 leaves $n \equiv 21 \pmod{125}$. This is what Statement 7 predicts: the branch that is
$\equiv 1$ at all other primes needs a $\{5, 23\}$-anchored class, and among moduli $\le 2\cdot10^5$
(`work/reach2.py`: 95 anchored classes meet the branch) no such class covers the whole branch
$n \equiv 21 \bmod 25$, $n \equiv 6 \bmod 23$; those of modulus $\le 60000$ cover four of its five lifts modulo
125, and 6 of its 23 lifts modulo $23^2$.

**C5. The 5-adic tree above the open classes (session 3).** The question is which residues $r \bmod 5^v$
($r \equiv 1 \bmod 5$) are $\{5\}$-anchored of level $5^v$, i.e. covered for all $n \equiv 1$ modulo a cofactor prime
to 5, and what is left of the branch $n \equiv 21 \pmod{125}$ of Statement 12 (b).

*Complete lists for three families.* For family Ib, Statement 9 (c) holds for every base: cofactor
$M' \le 2P^2 + 2$. For IIa and Ia the proof of Statement 9 (b) gives, also when $5 \mid P$, the identity
$M'(5Yha - P) = 5Y(Y+h)$ and $Yha \le \tfrac45P$ (with $Y \le Z$; only $aM' \ge 2$ is used). So
`work/ib_level.py v [τ T]` (Ib, level $P = 5^v$, all cofactors up to $2P^2+2$, optionally only the classes
$\equiv τ \bmod T$) and `work/iia_level.py v` (IIa, Ia) are exhaustive searches. Results, for residues
$\equiv 1 \pmod 5$:

* level 25: Ib reaches exactly 11 and 16, each by one class, with cofactor 1 (the first two rows of the table in
  Statement 12); IIa, Ia reach none. So 6 and 21 modulo 25 are not reached at level 25 by these three families.
* level 125: Ib reaches exactly $31, 41, 46, 56, 61, 71, 81, 96, 106, 111, 116, 121$ (smallest cofactors
  13, 21, 2, 3, 21, 12, 12, 3, 2, 1, 1, 13; one class each, except 111 and 116 with eight classes each);
  IIa, Ia reach only 111, 116. Together with level 25 the
  residues modulo 125 left are exactly the seven of Statement 12 (a): $1, 26, 51, 76, 101, 6, 21$. (The classes
  come in pairs $c, c^{-1}$: the two classes $-d$, $-k$ of $dk = 1 + 5wX^2$ are inverse to each other modulo $5wX$;
  $6\cdot21 \equiv 1 \pmod{125}$.)
* level 625, above $21 \bmod 125$ (lifts 21, 146, 271, 396, 521): Ib reaches only 396 (one class, cofactor 9,
  $(w, X, d) = (15, 75, 854)$); IIa, Ia reach none of the five.
* level 3125: IIa, Ia reach nothing above $21 \bmod 125$; Ib reaches nothing above any of the four open lifts
  $21, 146, 271, 521 \bmod 625$ (four exhaustive runs, cofactors up to $19\,531\,252$; logs
  `work/ib_level_5_*.log`). So of the 20 residues modulo 3125 above these four, none is reached at level 3125
  by Ib, IIa, Ia.

*All seven families, bounded* (`work/tree523.py 100000 s`: every class with modulus $\le 10^5$ that is
$\{5,23\}$-anchored, including those with $23 \mid M$ through the residue $s \bmod 23$): for $s = 6$ the only
residue modulo 125 not inside a covered ball is 21, and modulo 625 the four residues 21, 146, 271, 521; at the
next 23-adic level 6 of the 23 lifts modulo $23^2$ of the branch $21 \bmod 125$ are covered. The same run with
moduli $\le 2.5\cdot10^5$ gives the same residues modulo 125 and 625, all 20 lifts modulo 3125 uncovered, and 7 of
the 23 lifts modulo $23^2$ (29, 75, 167, 213, 351, 443, 489) covered. For $s = 4$ (moduli $\le 10^5$) the
residues modulo 125 left are $1, 21, 26, 76, 101$ (6 and 51 are covered by classes containing 23, with cofactor
21; the part $n \equiv 1 \bmod 25$ needs the prime 29, Statement 8b). With moduli $\le 3\cdot10^5$
(`work/branch5.py`) no class with $23 \,\|\, M$ through $6 \bmod 23$ meets the branch $n \equiv 21 \pmod{125}$.

*Subdivision search for the residue 4* (`python3 cover.py 2 5569201 6404580`, log
`work/cover_4mod23_depth2.log`): no tree at depth 2; every split leaves at least two subclasses.

So after Statement 12 the open class with residue 6 is reduced to one branch, $n \equiv 21 \pmod{125}$, and one
fifth of that (396 mod 625) is covered by a further Ib class; the rest is not reached by any class found. In the
light of Statement 11 I expect this to continue: each level covers a fraction, never everything.

**C6. Which modulus (session 4).** `work/explore4.py k…` counts, for the modulus $278460\cdot k$, the classes
coprime to it that are in no class of the seven families with modulus dividing it (complete enumeration of the
identities, as in C3; the classes $\not\equiv 1 \bmod 278460$ are always covered). Logs `work/explore4.log`,
`work/explore4b.log`.

| $k$ | modulus | open / coprime classes | uncovered share |
|---|---|---|---|
| $23$ (sessions 1–3) | $6\,404\,580$ | 3 / 1 216 512 | $2.47\cdot10^{-6}$ |
| $4\cdot23$ | $25\,618\,320$ | 10 / 4 866 048 | $2.06\cdot10^{-6}$ |
| $5\cdot19$ | $26\,453\,700$ | 10 / 4 976 640 | $2.01\cdot10^{-6}$ |
| $5\cdot23$ (**now**) | $32\,022\,900$ | 6 / 6 082 560 | $9.86\cdot10^{-7}$ |
| $7\cdot23$ | $44\,832\,060$ | 12 / 8 515 584 | $1.41\cdot10^{-6}$ |
| $9\cdot23$, $13\cdot23$, $17\cdot23$ | $5.8\cdot10^7$ – $1.1\cdot10^8$ | 27, 39, 51 | $2.47\cdot10^{-6}$ (no gain) |
| $11\cdot23$ | $70\,450\,380$ | 13 / 12 165 120 | $1.07\cdot10^{-6}$ |
| $19\cdot23$ | $121\,687\,020$ | 10 / 21 897 216 | $4.57\cdot10^{-7}$ |
| $25\cdot23$ | $160\,114\,500$ | 13 / 30 412 800 | $4.27\cdot10^{-7}$ |
| $29\cdot23$ | $185\,732\,820$ | 22 / 34 062 336 | $6.46\cdot10^{-7}$ |

Further values without 23, all worse than $k = 115$: $k = 55, 65, 70, 75, 77, 85, 86, 91, 100, 105, 110$ give
shares between $3.4\cdot10^{-6}$ and $1.1\cdot10^{-5}$. So among the moduli tested up to $3.2\cdot10^7$ the present
one is the best, and the next real improvements ($19\cdot23$, $25\cdot23$) need moduli above $10^8$ for a factor
of 2.2 to 2.3. Higher powers of 3, 13 or 17 ($k = 9\cdot23, 13\cdot23, 17\cdot23$) gain nothing: every lift of an
open class stays open.
The 13 open classes modulo $25L$ are $1, 5569201, 24226021, 31187521, 32022901, 37592101, 64045801, 69615001,
70450381, 96068701, 101637901, 121687021, 128091601$.

**C7. The 5-adic tree up to level $5^7$, and what a proof of non-closure would need (session 5).**
`work/tree5.py 7` (all seven families: Ib by Statement 14 (b), IIb and Ic by 14 (a), IIa, Ia, Id by exhaustive
loops; the last three add nothing to the tree at any level up to $5^7$), `work/ib_fast.py 7` for the first row:

| level $5^v$ | 25 | 125 | 625 | 3125 | 15625 | 78125 |
|---|---|---|---|---|---|---|
| Ib classes through residues $\equiv 1 \bmod 5$ | 2 | 26 | 58 | 138 | 312 | 538 |
| residues $\equiv 1 \bmod 5$ reached at this level by Ib | 2 | 12 | 26 | 68 | 140 | 318 |
| the same, all seven families | 2 | 12 | 26 | 68 | 144 | 338 |
| reached among the lifts of the open residues | 2 | 8 | 4 | 2 | 8 | 24 |
| open residues | 3 | 7 | 31 | 153 | 757 | 3761 |
| open share of the residues $\equiv 1 \bmod 5$ | 0.6 | 0.28 | 0.248 | 0.2448 | 0.2422 | 0.2407 |

At level 78125 the open residues above $1, 6, 21, 26, 51, 76, 101 \bmod 125$ number $625, 474, 474, 596, 498,
498, 596$ (of 625 each). So after the level 125 almost nothing more is covered: above $21 \bmod 125$ (and above
$6$) the share still open at level $5^7$ is $474/625 = 0.76$, and no residue $\equiv 1 \pmod{125}$ is reached at
all up to this level. The number of classes grows by a factor of about 2 per level, the number of residues by 5.
(A run for the level $5^8$ was stopped: the box of 14 (b) has about $10^{10}$ points there.)

*What this suggests, and what would prove it.* A finite cover of the set
$\{n \equiv 21 \pmod{125},\ n \equiv 1 \pmod{N'}\}$ ($5 \nmid N'$) exists if and only if the balls
$c + 5^v\mathbb Z_5$ of the $\{5\}$-anchored classes cover the ball $21 + 125\,\mathbb Z_5$ ("only if" is
Statement 7; "if" is compactness plus the Chinese remainder theorem, with $N'$ the lcm of the cofactors — so the
cover would in general not have moduli dividing a given $L$). A class of level $5^v$ covers the Haar measure
$5^{-v}$. If $N_v$ denotes the number of residues modulo $5^v$ in $21 + 125\mathbb Z_5$ reached at level $5^v$ by
all seven families, then the measure left uncovered is at least $474\cdot5^{-7} - \sum_{v \ge 8} N_v 5^{-v}$, so
$$\sum_{v \ge 8} N_v\,5^{7-v} < 474$$
would prove that **no finite set of classes of Statement 4 covers that set, for any $N'$**, hence that the open
class $(1,21)$, which contains such a set, cannot be proved by the method at all; the same inequality for the
ball $6 + 125\mathbb Z_5$ (also 474 open residues at level $5^7$) would do it for $(1,6)$. (It would say nothing
about $(4,21)$, $(6,21)$, $(4,1)$: there classes with $23 \mid M$ enter, and the tree is one over
$\mathbb Z_5 \times \mathbb Z_{23}$.) The extrapolation of the table
($N_v$ at most the total number of classes, $538\cdot2^{v-7}$) gives $\sum \approx 359 < 474$ even without
restricting to the ball. What is missing is a **proved** bound for the number of triples of Statement 14 (b):
$$\#\{(w,\alpha,\beta) : 0 < 5\,(w\alpha\beta - 5^{2v-3}) \mid w(\alpha+\beta),\ \ (w\alpha\beta - 5^{2v-3}) \mid
5^{v-2}(\alpha+\beta)\} \le C\rho^v \quad\text{with some } \rho < 5 \text{ and explicit } C ,$$
together with the same for IIa, Ia, Id (or a proof that their anchored classes lie inside Ib classes of lower
level, as observed up to $5^7$). Heuristically the number is polynomial in $v$ (for fixed $(w, \alpha)$ the
number $E = w\alpha\beta - 5^{2v-3}$ must be a divisor of $5^{2v-3} + w\alpha^2$ in a fixed residue class modulo
$w\alpha$, up to the powers of 5), but the trivial bound — the number of pairs $(w, \alpha)$, about $5^{2v-3}$ — is
far too large. I have **no proof**; this is the open problem I would attack next.

**C8. The 5-adic tree up to level $5^9$ (session 6; `work/tree5b.py`, logs `work/tree5b_9.log`,
`work/tree5b_8_both.log`, `work/tree5b_10_fast.log`).** The table of C7, continued (Statement 15 (c)):

| level $5^v$ | 25 | 125 | 625 | 3125 | 15625 | 78125 | $5^8$ | $5^9$ | $5^{10}$ (*) |
|---|---|---|---|---|---|---|---|---|---|
| Ib classes through residues $\equiv 1 \bmod 5$ | 2 | 26 | 58 | 138 | 312 | 538 | 916 | 1662 | 2290 |
| residues $\equiv 1 \bmod 5$ reached at this level by Ib | 2 | 12 | 26 | 68 | 140 | 318 | 578 | 1056 | 1524 |
| the same, all seven families | 2 | 12 | 26 | 68 | 144 | 338 | 600 | 1094 | 1596 |
| reached among the lifts of the open residues | 2 | 8 | 4 | 2 | 8 | 24 | 38 | 82 | 106 |
| open residues | 3 | 7 | 31 | 153 | 757 | 3761 | 18767 | 93753 | 468659 |
| open share of the residues $\equiv 1 \bmod 5$ | 0.6 | 0.28 | 0.248 | 0.2448 | 0.2422 | 0.2407 | 0.24022 | 0.24001 | 0.23995 |

(*) The column $5^{10}$ rests on one enumeration of Ib only (Statement 15 (c), last paragraph).

*The ball above $21 \bmod 125$* (the one above $6 \bmod 125$ has the same numbers at every level: the classes
come in pairs $u, u^{-1}$). Number $N_v$ of residues modulo $5^v$ in it that are reached at level $5^v$ and lie
above no residue reached earlier, and the share of the ball they cover:

| $v$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 (*) |
|---|---|---|---|---|---|---|---|
| $N_v$ | 1 | 0 | 4 | 6 | 4 | 22 | 14 |
| share $N_v\,5^{3-v}$ | 0.2 | 0 | 0.032 | 0.0096 | 0.00128 | 0.001408 | 0.000179 |

Open after level $5^9$: $11808/15625 = 0.7557$ of the ball (after $5^{10}$: $59026/78125 = 0.7555$). So the
levels $5^8$, $5^9$, $5^{10}$ together cover less than $0.3\,\%$ of it. The number of Ib classes grows by the
factors $1.70$, $1.81$, $1.38$ at the last three levels
(the residues by 5): consistent with polynomial growth in $v$ (exponent between 3 and 5 on the range $4 \le v \le 10$),
as the divisor heuristic of C7 suggests, and far below the growth $\rho^v$, $\rho < 5$, that would be enough for
the inequality of C7. With the lists complete up to $5^9$ that inequality reads
$$\sum_{v \ge 10} N_v\,5^{9-v} < 11808 ,$$
and it would prove that no finite set of classes of Statement 4 covers
$\{n \equiv 21 \pmod{125},\ n \equiv 1 \pmod{N'}\}$ for any $N'$. It is **not proved**: I have no bound for
$N_v$ better than the number of all classes, and for that only $O(5^{2v}v)$ (Ib) and $O(5^vv^2)$ (IIa, Ia, Id:
Statement 15 (a) and the bound $Yha \le P$ of C5). Known results on the number of representations of $a/n$ by
three unit fractions (bounds of the shape $n^{3/5+\varepsilon}$ for one $n$, as far as I remember them) would not
suffice either: here one needs fewer than $(5^{2v})^{1/2}$ classes of type I at level $5^v$.

## What remains unproved / open

000. **Session 8 in one line.** Nothing changed in the Lean results. New: Statement 17 — none of the six open
   classes (none of the 13 classes left modulo $25L$) can be proved by classes of Statement 4 whose moduli
   divide $5^K L_5$, for any $K$, nor with moduli dividing $5^K\cdot Q\cdot L_5$ for one further prime $Q$ of
   the table in 17 (f) (so not with $23^2$, and for $(4,1)$, $(4,21)$ not with the prime 29).
   **Not proved / not done:** that the classes cannot be proved at all; covers whose moduli contain two or more
   further prime factors together, or a prime beyond the table, are not excluded — for them only 17 (d) and
   16 (c) apply (cofactors of the classes through the relevant integer point beyond the tested ranges). The
   sentence in item 2 (c) below,
   "resists only because $29 \nmid L$", must be read with 17 (e): with 29 the class of the residue 4 is proved on
   its part $n \equiv 1 \pmod{29}$ only.
00. **Session 7 in one line.** Nothing changed in the Lean results. New: Statement 16 — the open classes
   $(1,6)$ and $(1,21)$ cannot be proved by classes of Statement 4 whose moduli divide $5^K L_5$ (any $K$), nor
   with all primes up to 29 (exponents as in 16 (b)); a proof needs a class of level $\ge 5^{10}$ with cofactor
   $> 1\,000\,000$ through the integer point 6 resp. 21. **Not proved:** that no such class exists (then the two
   classes could not be proved by the method at all); the analogue of Statement 16 for $(6,21)$, $(4,21)$,
   $(4,1)$ over the base $\{5, 23\}$ (integer points such as 1271, 2396, 326; sketch at the end of Statement 16).
0. **Session 6 in one line.** Nothing changed in the Lean results. The complete lists of the $\{5\}$-anchored
   classes now reach the level $5^9$ (Statement 15; level $5^{10}$ with one enumeration only): a proof of the
   open classes $(1,6)$ or $(1,21)$ by congruence identities needs a modulus divisible by $5^{10}$, and
   $75.6\,\%$ of the 5-adic ball above $21 \bmod 125$ (and of the one above $6 \bmod 125$) is reached by no class
   of level $\le 5^9$. That the tree never closes is still unproved (C8). Unchanged and not attacked in session
   6: the classes $(4,21)$, $(6,21)$, $(4,1)$ (trees over $\mathbb Z_5\times\mathbb Z_{23}$, resp. with 29), and
   $(1,1)$ (Statement 6).
1. **The conjecture is open.** Not proved solvable: the six classes modulo $L_5 = 32\,022\,900$ of Statement 13,
   i.e. $n \equiv 1 \pmod{278460}$ with $(n \bmod 23, n \bmod 25)$ one of $(1,1), (1,6), (1,21), (4,1), (4,21),
   (6,21)$. Inside them, Statement 12 (a) (a lemma, not a result) proves the parts with
   $n \bmod 125 \in \{31, 56, 81, 106, 46, 71, 96, 121\}$; what is left after Statements 12, 12c and 13 is
   $n \bmod 125 \in \{1, 26, 51, 76, 101, 6, 21\}$ for the residue 1 modulo 23, $\{1, 26, 76, 101, 21\}$ for the
   residue 4, and $\{21\}$ for the residue 6: 13 classes modulo $25L$ (each machine-checked piece is a lemma in
   `Anchors.lean` or a result). Beyond that, the six lemmas of Statement 14 (c) (session 5) prove, inside these
   13 classes, the parts $n \equiv 176, 451 \pmod{625}$ (no further condition), $n \equiv 131, 396 \pmod{625}$
   (they need $n \equiv 1 \bmod 9$, which holds) and $n \equiv 776, 2976 \pmod{3125}$ (need $n \equiv 1 \bmod 3$);
   so even the class $n \equiv 1 \pmod{L_5}$ is proved on the parts $n \equiv 176, 451 \pmod{625}$ and
   $n \equiv 776, 2976 \pmod{3125}$. Nothing else is proved there.
2. **Why the classes resist — what is proved and what is not.** (Stated for the three classes modulo $L$ of
   Statement 5; the six classes modulo $5L$ of Statement 13 are what is left of them: three fifths of the first,
   two fifths of the third, one fifth of the second.)
   (a) $n \equiv 1 \pmod L$: can never be reached by congruence identities (Statement 6); by the argument of
   Statement 7 no finite subdivision helps either. This is a theorem about the method.
   (b) $n \equiv 5012281 \pmod L$ (residue 6 mod 23): resisted only because $5^2 \nmid L$ (Statement 8 covers its
   part $n \equiv 1 \bmod 25$). With the modulus $5L$ of Statement 13 four fifths of it are results; its fifth
   part $n \equiv 21 \pmod{25}$ is the open class $24226021 \bmod 5L$.
   (c) $n \equiv 5569201 \pmod L$ (residue 4 mod 23): resists only because $29 \nmid L$ (Statement 8b covers its
   part $n \equiv 1 \bmod 29$). In both cases the identity is the only one that reaches the residue with
   $23 \,\|\, M$ (Statement 10, computer-assisted, not formalised).
   (d) Whether the two classes can be proved *completely* by subdivision (C4), keeping $L$, is **open**. For the
   residue 6 the question is now precise (Statement 12 (b), machine-checked): everything is proved except the
   branch $n \equiv 21 \pmod{125}$ (with $n \equiv 6 \bmod 23$, $n \equiv 1 \bmod 55692$); of its five lifts modulo
   625 one (396) is covered, and for 21, 146, 271, 521 no class was found (C5; complete for the families Ib, IIa,
   Ia at the levels 125 and 625, bounded searches for the other families and for classes containing 23). A theorem
   `mod_6404580_5012281` would need every point of this branch covered. Statement 11 explains why I do not
   expect that: anchored classes of level $P$ come from the few representations of $5/P^e$, so each deeper level
   covers only a fraction. This is a heuristic; I have **no proof that the tree cannot close**, and no explicit
   5-adic/23-adic point shown to lie in no anchored class.
   (In terms of Statement 13 this is the question whether the open class $24226021 \bmod 5L$ can be proved.)
   Session 5 (Statement 14, C7), for the two open classes with $n \equiv 1 \pmod{23}$, i.e. $(1,6)$ and $(1,21)$:
   the lists of the $\{5\}$-anchored classes are now complete for all seven families up to the level $5^7$, so a
   proof of either class by finitely many classes of Statement 4 needs a modulus divisible by $5^8$
   (computer-assisted); and up to level $5^7$ 76 % of the 5-adic ball above
   $21 \bmod 125$ resp. $6 \bmod 125$ is reached by nothing. That the tree never closes is **still unproved**:
   it would follow from the inequality $\sum_{v\ge8} N_v 5^{7-v} < 474$ of C7, i.e. from an explicit bound
   $C\rho^v$, $\rho < 5$, for the number of anchored classes of level $5^v$.
   Session 6 (Statement 15, C8) pushed the complete lists to the level $5^9$: the modulus must be divisible by
   $5^{10}$, the open share of each of the two balls is $11808/15625 = 0.7557$, and the inequality needed
   becomes $\sum_{v\ge10} N_v 5^{9-v} < 11808$ — still unproved. For $(4,21)$, $(6,21)$, $(4,1)$ the
   corresponding lists over the base $\{5, 23\}$ (resp. with 29) have not been computed; the methods of
   Statement 14 (a), (b) should carry over (Ib: $5wX = 5^a23^b m$), but this is not done.
   For $n \equiv 1 \bmod 23$ only Statement 12 (a) is proved (18 of 25 subclasses modulo $25L$); for the residue 4
   also the class $7456 \bmod 12075$ of Statement 13 (19 of 25).
   (e) Not an obstruction: quadratic residues (unlike $4/n$): the class $51 \bmod 65$ contains $151^2$ and is
   covered by `mod_65_51`.
3. **Not formalised / not complete.** Statements 7, 9, 10, 11 are paper proofs, and the boxed list after
   Statement 10 also depends on enumeration scripts (cross-checked against brute force on moduli $\le 10^5$, and
   for Statement 9 (a)–(c) by `check_bounds.py`; Statement 11 is cross-checked by `spec1.py`). Statement 10 (the
   explicit search region for IIb, Ic) is for a prime base only. For prime powers ($23^2$, $5^v$) and sets of
   primes ($\{5, 23\}$), which the subdivision question (d) needs, Statement 11 gives finiteness for all seven
   families. Since session 5 complete lists exist for all seven families at the levels $5^v$, $v \le 7$
   (Statement 14; for $v \le 3$ by direct solvers for IIb, Ic, Id, for $v \ge 4$ using the containment 14 (a) for
   IIb, Ic); these lists are computer-assisted (programs in `work/`, cross-checked against
   brute force up to moduli $6\cdot10^4$ and against the independent search of session 3), not formalised. For
   bases containing 23 nothing complete beyond Statement 10 (first power of 23, no factor 5 in the base) exists.
4. **Enlarging the modulus.** By Statement 6 no finite modulus gives everything; the best possible with modulus
   $N$ is one open class, share $1/\varphi(N)$. This is attained for $L_0 = 278460$ (share
   $1/55296 = 1.8\cdot 10^{-5}$), but not for $L = 23 L_0$ (3 classes, $2.47\cdot 10^{-6}$ instead of
   $8.2\cdot 10^{-7}$) and not for $5L$ (6 classes, $9.9\cdot10^{-7}$ instead of $1.6\cdot10^{-7}$). Still larger
   moduli would shrink the share further ($19L$: $4.6\cdot10^{-7}$; $25L$: 13 open classes of 30 412 800,
   $4.3\cdot10^{-7}$; the Lean theorems and lemmas of Statements 12, 12c and 13 prove everything else modulo
   $25L$ already; C6). I stopped at $5L$
   (Statement 13, last paragraph): beyond it every step needs a modulus above $10^8$ for a factor of about 2, and
   I do not know how the scoring handles that. This is a judgement, not mathematics.
5. The Remark after Statement 4 (exhaustiveness of the seven families) is a paper argument about polynomial
   parametrisations; it assumes that the parameters of Statement 3 are polynomials in $q$ along the class. It is not
   needed for Statement 5. Note that it concerns a *single* identity per class: C4 shows that a class can also be
   proved by several identities with larger moduli, so "no identity with modulus dividing $L$" (session 1) does not
   by itself close a class.
