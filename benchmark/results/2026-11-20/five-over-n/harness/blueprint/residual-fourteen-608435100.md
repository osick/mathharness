---
kind: conjecture
title: Every n at least 2 in fourteen residue classes modulo 608435100 is solvable
uses: [solvable]
---
Every integer $n \ge 2$ whose residue $n \bmod 608435100$ is one of the fourteen numbers
$$1,\ 95233321,\ 121687021,\ 224160301,\ 256183201,\ 262587781,\ 280409221,$$
$$384274801,\ 421866901,\ 448320601,\ 486748081,\ 543553921,\ 570007621,\ 581981401$$
is solvable ([[solvable]]).

## Notes
Here $608435100 = 2^2 \cdot 3^2 \cdot 5^2 \cdot 7 \cdot 13 \cdot 17 \cdot 19 \cdot 23$. The fourteen classes are
what [[cover-fourteen-608435100]] leaves. All have $n \equiv 1 \pmod{278460}$; in terms of
$(n \bmod 23,\ n \bmod 25,\ n \bmod 19)$ they are $(1,1,i)$ for $i \in \{1, 2, 7, 10, 11\}$; $(1,6,1)$,
$(1,6,10)$; $(1,21,1)$, $(1,21,2)$; $(6,21,1)$; $(4,1,1)$, $(4,1,2)$; $(4,21,1)$, $(4,21,2)$.

This is the open part of the problem. The thirteen classes other than that of $1$ lie in no class of the seven
kinds of linear identities with modulus dividing $608435100$ (the seven kinds are listed in
`code/cutlib.py`; exploration, not a statement of the blueprint). Two ways to go on from here:

- *a further factor in the modulus* cuts the classes again, as $23$, $5$ and $19$ did; it makes the least
  common multiple of the moduli of the results larger;
- *closing a whole class with auxiliary moduli*, as [[cover-fourteen-608435100]] did for the class
  $377870221$: split the class into its sub-classes modulo $608435100 \cdot j$ and find an identity class for
  every one of them. Then the result is a class modulo $608435100$ itself. The search
  `code/explore_tree.py` found no such $j$ for the thirteen classes among the primes $j \le 199$, the
  products of two primes $\le 41$ and the products of three primes from $\{2, 3, 5, 7, 11, 13, 29, 31\}$
  (exploration; a multiplier was not followed for a class once more than $40$, at three primes more than
  $30$, sub-classes were left to test). What stops it: for every small prime $p$ each class keeps at least one sub-class modulo
  $608435100\,p$ that no identity class with modulus dividing $608435100\,p$ contains, and these
  sub-classes combine: the identity classes whose modulus involves two or three of the new primes at once
  are too few to remove what the single primes leave. For the classes $95233321$ and $543553921$, for
  example, exactly one sub-class is left for each of $p = 3, 5, 29$, and exactly one modulo
  $608435100 \cdot 3 \cdot 5 \cdot 29$.

**The class of 1 is different, and no identity in polynomials reaches it** (a sketch, not a statement of the
blueprint, and not reviewed). Suppose $x, y, z \in \mathbb{Z}[t]$ have positive leading coefficients and
$5xyz = (Lt+1)(xy + yz + zx)$ for some $L \ge 1$, so that the identity solves every large $n \equiv 1 \pmod L$.
If one of $x, y, z$ had a real root $\ge 0$, let $t^*$ be the largest such root; for $t > t^*$ all three are
positive, and as $t \downarrow t^*$ one of $1/x, 1/y, 1/z$ tends to $+\infty$ while the other two stay positive
- but their sum is $5/(Lt+1) \le 5$. So $x, y, z$ are positive on $[0, \infty)$, and $t = 0$ gives positive
integers with $5 = 1/x(0) + 1/y(0) + 1/z(0) \le 3$, which is absurd. So an identity whose denominators are
polynomials in $n$ along the class cannot cover $1 \bmod L$ even for large $n$ only: for this class the
parameters would have to depend on $n$ arithmetically (on a factorisation, say), not polynomially. The same
argument does not touch the other thirteen classes: they do not contain $1$, and nothing known forbids an
identity cover of any of them.
