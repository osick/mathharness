---
kind: conjecture
title: Every n in the 18900 classes that the identities leave is solvable
uses: [solvable]
---
Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{278460}$ that satisfies all four of the following
conditions:

- the residue of $n$ modulo $54625 = 19 \cdot 23 \cdot 125$ is one of the $35$ numbers

$$\begin{gathered}
1,\ 1151,\ 2396,\ 2876,\ 6651,\ 8951,\ 10926,\ 11021,\ 12076,\ 13801,\ 17576,\ 19876,\\
21851,\ 23001,\ 24151,\ 24726,\ 27256,\ 28501,\ 28521,\ 30021,\ 31626,\ 32776,\ 33926,\ 35076,\\
35651,\ 37146,\ 42551,\ 43701,\ 44851,\ 46001,\ 46576,\ 50256,\ 50351,\ 52651,\ 53476;
\end{gathered}$$

- the residue of $n$ modulo $11$ is one of $1, 3, 4, 5, 9, 10$;
- the residue of $n$ modulo $29$ is one of $1, 2, 5, 6, 8, 11, 15, 18, 21, 22$;
- the residue of $n$ modulo $43$ is one of $1, 2, 5, 10, 13, 20, 22, 26, 28$.

Then $n$ is solvable in the sense of [[solvable]]. These are $35 \cdot 6 \cdot 10 \cdot 9 = 18900$ residue
classes modulo $278460 \cdot 437 \cdot 25 \cdot 11 \cdot 29 \cdot 43 = 3042175500 \cdot 13717$. Written with
the residues $a$, $b$, $r$ of $n$ modulo $23$, $19$ and $125$, the $35$ numbers of the first condition are the
following triples $(a, b, r)$:

| $a$ | $b$ | $r$ |
|---|---|---|
| 1 | 1 | 1, 6, 21, 26, 51, 76, 101 |
| 1 | 2 | 1, 21, 26, 76 |
| 1 | 7 | 1, 26, 51, 76, 101 |
| 1 | 10 | 1, 6, 51, 101 |
| 1 | 11 | 1, 26, 51, 76, 101 |
| 4 | 1 | 1, 21, 26, 76, 101 |
| 4 | 2 | 1, 21, 26, 76 |
| 6 | 1 | 21 |

## Notes
This is the part of the conjecture that the identities found so far do not reach, and it is open. It has been
made smaller four times on 2026-11-21: first it was the whole class of $1$ modulo $278460$; then the residues
other than $1, 4, 6$ modulo $23$ were split off and proved; then, with the prime $19$, everything except ten
classes modulo $437$; then, with the residue modulo $125$, everything except the $35$ classes above (the
theorem "An n that is 1 modulo 278460 is solvable unless it lies in one of 35 classes modulo 54625"). Of the
$9900$ classes modulo $3042175500$ over $1$ modulo $278460$ that are coprime to $437$, these $35$ are left.

The fourth time the primes $11$, $29$ and $43$ were used, each by itself: the three theorems "An n that is 1
modulo 278460 is solvable unless its residue modulo $p$ is one of ..." for $p = 11, 29, 43$ split off the
other residues modulo $p$ (and the multiples of $p$), whatever the residues of $n$ modulo $19$, $23$ and
$125$ are. They use $4 + 18 + 33 = 55$ family classes with modulus $p g$, $g$ dividing $278460$. Among the
classes over $1$ modulo $278460$ that are coprime to $19 \cdot 23 \cdot 11 \cdot 29 \cdot 43$ the open share
falls from $35/9900$ by the factor $\frac{6}{10} \cdot \frac{10}{28} \cdot \frac{9}{42} = \frac{9}{196}$, to
about $1.6 \cdot 10^{-4}$. The statement is a product of four conditions and is therefore weaker than what
the search finds: identities whose modulus contains $p$ together with $19$, $23$ or $25$ reach further
classes (`python3 code/explore_next.py p`, unchecked: of the subclasses of the $35$ classes coprime to $p$,
$131$ of $350$ stay open for $p = 11$, $208$ of $980$ for $p = 29$, $195$ of $1470$ for $p = 43$, against
$210$, $350$ and $315$ in the product). Splitting those off would make the list of open classes long without
changing the picture below.

Everything below is exploration with `code/famlib.py` and `code/solver.py`: it lists candidates, and Lean
has seen none of it. It was written when the open part was the $35$ classes, and it speaks of them.

**It can be made smaller, but no class closes.** A class $x$ modulo $M$ is *closed* by a set of further
moduli if every subclass lies in a family class (or consists of multiples of a new prime); a closed class
would be a theorem with modulus $M$, whatever its proof uses. The numbers of open subclasses, level by level
(`python3 code/explore_levels.py a p1 p2 ...`; a repeated $5$ means the next power of $5$, and $3$ means
modulo $27$):

| class modulo 23 | moduli, in this order | open subclasses after each |
|---|---|---|
| $a = 4$ | 19, 29, 11, 43 | 2, 9, 16, 63 |
| $a = 6$ | 19, 11, 43, 29 | 3, 7, 23, 80 |
| $a = 6$ | 25, 125, 19, 11, 27 | 1, 1, 1, 1, 1 |
| $a = 4$ | 25, 125, 19, 11, 27 | 2, 5, 9, 20, 37 |
| $a = 1$ | 25, 125, 19, 11, 27 | 3, 7, 25, 110, 231 |

With new primes alone the number of open classes grows by a factor of about three per prime, and the open set
is nearly a product of sets of residues modulo the single primes: identities whose modulus contains two or
more of the new primes reach little. Powers of $5$ do much better, because the residue modulo $25$ and $125$
can differ from $1$ inside the class of $1$ modulo $278460$. Below $a = 6$ a single class is left at every
level: $n \equiv 21 \pmod{125}$ and $n \equiv 1$ modulo $19$, $11$ and $27$; its density in the class $a = 6$
is $1/13500$.

**Why a class does not close: the subclass that is 1 modulo everything else.** Let a class $x$ modulo $M$
be given. For every further modulus $m$ coprime to $M$ it has the subclass that is $1$ modulo $m$. A finite
set of family classes that covers $x$ modulo $M$ must contain one family class $\rho$ modulo $W$ that
contains this subclass for $m$ the product of all other prime powers involved; so $W = W_0 g$ with $W_0$
dividing $M$, $\rho \equiv x \pmod{W_0}$ and $\rho \equiv 1 \pmod g$. Such family classes are rare and
sporadic. `python3 code/explore_support.py 4 FILE` searches boxes of parameters for those in which $W_0$ is
a power of $5$ times a power of $23$. Examples it finds: $n \equiv 4 \pmod{23}$, $n \equiv 1 \pmod{2 \cdot 9
\cdot 5 \cdot 7 \cdot 29}$ ($W = 420210$; this is why the subclass $1$ modulo $29$ of the class $a = 4$ is
reached); $n \equiv 29 \pmod{529}$, $n \equiv 21 \pmod{25}$, $n$ odd ($W = 26450$); $n \equiv 75 \pmod{529}$,
$n \equiv 1 \pmod 5$ ($W = 2645$). For the class left below $a = 6$ (that is $6$ modulo $23$ and $21$ modulo
$125$) it finds none whose further primes are among $2, 3, 7, 13, 17, 19, 11, 29, 43$, and
`python3 code/explore_point.py 23:6 125:21 19:1 11:1 29:1 43:1 27:1 49:1` confirms that this subclass lies in
no family class with modulus dividing $278460 \cdot 23 \cdot 25 \cdot 19 \cdot 11 \cdot 29 \cdot 43 \cdot 3
\cdot 7$. Refining instead by powers of $5$ and $23$ leaves most lifts open at each step: of the $23$ lifts of
$6$ modulo $529$ (with $21$ modulo $125$) seventeen stay open, of the five lifts of $21$ modulo $625$ four
do. If that goes on, as it does at every level looked at, the subclasses that are $1$ modulo every further
prime form an infinite tree and no finite set of family classes covers the class $6$ modulo $23$; the same
picture holds for $a = 4$. This is a heuristic, not a proof: what is missing is a proof that at some point of
the tree no family class at all contains the subclass, for every choice of further moduli.

**The same criterion, exactly (not reviewed).** Call a *profinite integer* a choice of a residue $\nu_m$
modulo $m$ for every $m \ge 1$ with $\nu_m \equiv \nu_{m'} \pmod{m'}$ whenever $m'$ divides $m$; it *lies in*
the class $\rho$ modulo $W$ if $\nu_W \equiv \rho$. Every integer is one. In this paragraph the classes of
the multiples of a prime that is itself solvable count as family classes too. Then: a class $x$ modulo $M$ is
covered by finitely many family classes if and only if every profinite integer in it lies in a family class.
(If the classes $\rho_i$ modulo $W_i$ cover it and $N$ is the least common multiple of $M$ and the $W_i$, then
$\nu_N$ lies in one of them. Conversely, if no finite set covers $x$ modulo $M$, then among the finitely many
subclasses modulo $M \cdot 1!,\ M \cdot 2!,\ M \cdot 3!, \dots$ there is at each level one that no finite set
covers and that lies in the one chosen before; these residues form a profinite integer, and it lies in no
family class $\rho$ modulo $W$, because $W$ divides some $M \cdot j!$ and the subclass chosen at level $j$
would then be covered by that single class.) So the classes that cannot be closed are exactly those that meet
the set $E$ of profinite integers lying in no family class. The integer $1$ is in $E$. The level-by-level
counts above are the finite pictures of $E$: below $a = 6$ they point to elements of $E$ that are $1$ modulo
every power of every prime other than $5$ and $23$ and differ from $1$ only $5$-adically ($21$ modulo $125$)
and $23$-adically ($6$ modulo $23$). To prove that the class $a = 6$ cannot be closed one has to name such an
element and show that it lies in no family class; apart from $1$ none is known.

**What is known about the class of 1 itself.**

- Unlike for $4/n$, being a square is not an obstruction: $n \equiv 4 \pmod 9$ is solvable by one identity
  (type two, $c_1 = 1$, $c_2 = 2k + 1$, $q = 1$, $s = 2$ for $n = 9k + 4$), and modulo $19$ and $23$ quadratic
  residues are reached as well ($23$: all residues except $1, 4, 6$).
- The integer $1$ is not solvable ($5 > 3$), and no polynomial identity covers a residue class that contains
  $1$: this is Theorem 2 of A. Schinzel, *On sums of three unit fractions with polynomial denominators*,
  Funct. Approx. Comment. Math. 28 (2000), 187-194, for $m = 5$, $b = 1$ (`refs/schinzel-2000-polynomial-denominators.md`),
  and the statement "No polynomial identity covers a residue class that contains 1" of this blueprint (which is
  not on the route to the goal). So for every modulus $M$ a finite list of identities leaves a class
  containing $1$.
- The seven one-parameter families of `code/famlib.py` are all the polynomial identities of the two types
  with $n$ linear (the lemma "In a polynomial identity of type one or two the parameters are positive wherever
  n is positive", reviewed, not on the route).
