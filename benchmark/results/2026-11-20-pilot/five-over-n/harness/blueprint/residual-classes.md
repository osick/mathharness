---
kind: conjecture
title: The 14 residual classes modulo 180180 are solvable
---
Every integer $n \ge 2$ with

$$n \equiv 1 \pmod{1260} \quad\text{and}\quad n \bmod 143 \in \{1, 5, 14, 27, 31, 53, 70, 83, 92, 105, 109, 122, 131, 135\}$$

is solvable in the sense of [[solvable]].

## Plan
These are exactly the residues modulo $180180$ left uncovered in [[coverage-count]]. Two ways to make the set
smaller, neither carried out yet:

1. Run the search behind [[covered-classes]] with further prime moduli ($17, 19, 23, \dots$) and with larger
   $a$ and moduli above 420; each new prime $p$ with identities for some residues modulo $5p$ or $10p$ removes
   a part of every residual class.
2. Widen the template: divisors $d$ of $(nx)^2$ that are not monomials in $n$ and $x_1$, and first terms
   $x$ other than $(n + a)/5$.

## Notes
The class $n \equiv 1 \pmod{180180}$ is not expected to yield to identities of this kind at all: $1$ is a
square modulo every modulus, and for the analogous equation $4/n = 1/x + 1/y + 1/z$ Mordell showed that
polynomial identities cannot cover a residue class of squares (L. J. Mordell, *Diophantine Equations*,
Academic Press 1969, Chapter 30). Whether the same obstruction holds here, and for which of the 14 classes, has
not been checked in this project; it is recorded as a guess, not as a result.
