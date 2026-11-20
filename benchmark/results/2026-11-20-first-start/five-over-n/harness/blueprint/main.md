---
kind: theorem
title: Every n not congruent to 1 modulo 278460 is solvable
---

Every integer $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$ is solvable in the sense of [[solvable]]: there are
positive integers $x, y, z$ with $\dfrac5n = \dfrac1x + \dfrac1y + \dfrac1z$. Here
$278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17$.

More precisely, in the form the problem asks for: for each of the 44 pairs $(M, r)$ listed in [[classes]],
every $n \ge 2$ with $n \equiv r \pmod M$ is solvable, and these 44 residue classes together contain every
integer that is not congruent to $1$ modulo $278460$.

## Proof

Let $n \ge 2$ with $n \not\equiv 1 \pmod{278460}$, and let $t$ be the remainder of $n$ modulo $278460$, so
$0 \le t < 278460$ and $t \ne 1$. By part 2 of [[cover]] there is a pair $(M, r)$ among the 44 pairs of
[[classes]] with $t \equiv r \pmod M$. By part 1 of [[cover]], $M$ divides $278460$, so $n \equiv t \pmod M$ and
hence $n \equiv r \pmod M$. By [[classes]], $n$ is solvable. The same argument, read for an arbitrary integer
$n \not\equiv 1 \pmod{278460}$, shows that $n$ lies in one of the 44 classes, which is the second paragraph of
the statement.

## Notes

**What this gives for the score of the problem.** The 44 theorems `FiveOverN.mod_M_r` have moduli with least
common multiple $L = 278460$ and cover $278459$ of the $278460$ residues, and $55295$ of the $55296$ residues
coprime to $L$ (the "share of the primes": $1 - 1/55296 \approx 0.99998$).

**What remains.** The single class $n \equiv 1 \pmod{278460}$. The modulus is the one in the literature
(the result that $5/n$ is a sum of three unit fractions for all $n \not\equiv 1 \pmod{278460}$ is attributed
to B. M. Stewart; I have not read the source, so it is not cited as a statement here - the proof above does
not depend on it).

**Why the class of 1 resists, as far as it is understood now (not proved in the blueprint).** All 38 identities
come from seven one-parameter families of solutions (`code/families.py`): in each, some of $a, b, c, d$ of
[[type-one]] / [[type-two]] are constants and the others are forced by $n$, and they are positive integers
for *every* $n \ge 1$ in a residue class $r$ modulo $M$. If such a class contained $n = 1$, the family would
give positive integers with $5 = 1/x + 1/y + 1/z$, which is impossible since the right side is at most $3$.
So no class $r \equiv 1 \pmod M$ is ever produced: a full class of $1$ cannot be covered this way, only
pieces of it modulo a larger modulus. A search over all classes of the seven families with modulus dividing
$278460$ (`python3 code/families.py 278460`) found identities for every residue coprime to $278460$ except $1$.

**The next step on this route.** Enlarge the modulus by further primes: with the prime $11$
(`python3 code/families.py 3063060`), four of the ten classes $n \equiv 1 \pmod{278460}$, $n \not\equiv 0
\pmod{11}$ are solved by the same families and six remain (the residues $1, 1113841, 1392301, 1670761,
1949221, 2227681$ modulo $3063060$). Each further prime removes a part of what is left; the class of $1$
modulo the whole modulus always remains.
