---
kind: proposition
title: The class 1 modulo 278460 with residue 1, 4, 6 or 12 modulo 23
---
Every integer $n \ge 2$ with $n \equiv 1 \pmod{278460}$ and $n \equiv 1, 4, 6$ or $12 \pmod{23}$ is
[[solvable]].

## Proof
Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{278460}$, let $k \in \{1, 4, 6, 12\}$ be the residue of
$n$ modulo 23, and let $\rho \in \{0, 1, \dots, 18\}$ be the residue of $n$ modulo 19. There are three cases.

1. *$\rho$ is one of the twelve numbers $0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18$.* Then $n \ge 2$,
   $n \equiv 1 \pmod{278460}$ and condition (A) of [[layer-19]] holds, so $n$ is solvable.

In the other cases $\rho$ is one of the seven remaining numbers $1, 2, 7, 8, 10, 11, 12$ (the nineteen
numbers $0, \dots, 18$ without the twelve of case 1), so $(k, \rho)$ is one of the $4 \cdot 7 = 28$ pairs
with $k \in \{1, 4, 6, 12\}$ and $\rho \in \{1, 2, 7, 8, 10, 11, 12\}$.

2. *$(k, \rho)$ is one of the ten pairs
   $(4, 7)$, $(4, 10)$, $(4, 11)$, $(4, 12)$, $(6, 2)$, $(6, 7)$, $(12, 2)$, $(12, 7)$, $(12, 10)$,
   $(12, 12)$.* Then $n \ge 2$, $n \equiv 1 \pmod{278460}$ and condition (B) of [[layer-19]] holds, so $n$
   is solvable.

3. *$(k, \rho)$ is one of the 28 pairs, but none of the ten of case 2.* The ten pairs of case 2 are among
   the 28, and they are distributed over the four values of $k$ as follows; for each $k$ the seven pairs
   $(k, \rho)$ split into those of case 2 and the rest:

   | $k$ | pairs of case 2 | the other pairs $(k, \rho)$, $\rho \in \{1, 2, 7, 8, 10, 11, 12\}$ | how many |
   |---|---|---|---|
   | 1 | none | $(1, 1), (1, 2), (1, 7), (1, 8), (1, 10), (1, 11), (1, 12)$ | 7 |
   | 4 | $(4, 7), (4, 10), (4, 11), (4, 12)$ | $(4, 1), (4, 2), (4, 8)$ | 3 |
   | 6 | $(6, 2), (6, 7)$ | $(6, 1), (6, 8), (6, 10), (6, 11), (6, 12)$ | 5 |
   | 12 | $(12, 2), (12, 7), (12, 10), (12, 12)$ | $(12, 1), (12, 8), (12, 11)$ | 3 |

   So $(k, \rho)$ is one of the $7 + 3 + 5 + 3 = 18$ pairs of the third column (and $10 + 18 = 28$). These
   are exactly the eighteen pairs of [[residual-19]], and $n \ge 2$, $n \equiv 1 \pmod{278460}$; so the
   hypotheses of [[residual-19]] hold, and $n$ is solvable.

One of the three cases holds, so $n$ is [[solvable]].

## Notes
The proof is bookkeeping. It splits the set modulo one more prime, 19, into the part that identities reach
- a proved statement ([[layer-19]]: twelve residues modulo 19 whatever the residue modulo 23 is, and ten
pairs of residues modulo 23 and 19 that need both primes) - and the rest, the conjecture [[residual-19]],
which is now the crux of the route. Until that conjecture is proved this statement is not proved.

In numbers: the set of this statement consists of four classes modulo
$6404580 = 278460 \cdot 23 = 2^2 \cdot 3^2 \cdot 5 \cdot 7 \cdot 13 \cdot 17 \cdot 23$, namely $1$,
$3341521$, $5012281$ and $5569201$ (with residues $1, 12, 6, 4$ modulo 23). Modulo
$121687020 = 6404580 \cdot 19$ these are 76 classes; 4 of them are multiples of 19, and of the 72 others
the layer for 19 proves 54 and the conjecture keeps 18.

Why 19: among the further moduli tried inside this set (`code/explore_residual23.py`, exploration, every
$a \le 5000$) it left the smallest part - 19 of 72 with that bound, 18 of 72 without a bound; 29 left 32 of
112, 43 left 48 of 168, 25 (in place of 5) left 7 of 20, 11 left 18 of 40, and 49 (in place of 7) left 16
of 28.
