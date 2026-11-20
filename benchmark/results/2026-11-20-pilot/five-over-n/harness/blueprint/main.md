---
kind: theorem
title: Every n at least 2 is solvable
---
Every integer $n \ge 2$ is solvable in the sense of [[solvable]]: there are positive integers $x, y, z$ with
$\frac5n = \frac1x + \frac1y + \frac1z$.

## Plan
Let $n \ge 2$ and let $s$ be the residue of $n$ modulo $L = 180180$.

1. If $s$ is covered by one of the 31 pairs $(M, r)$ of [[covered-classes]], then $n \equiv r \pmod M$ (because
   $M$ divides $L$), and $n$ is solvable by [[covered-classes]].
2. By [[coverage-count]] the residues $s$ that are not covered are exactly the 14 residues with
   $s \equiv 1 \pmod{1260}$ and $s \bmod 143$ in the set named there.
3. For $n$ in one of these 14 classes, $n$ is solvable by [[residual-classes]]. This is open.

## Notes
The statement is the conjecture of `PROBLEM.md` and is open; the problem asks for as large a part of it as
can be proved in Lean, measured by the share of residue classes covered, the classes of primes first.

Where it stands: steps 1 and 2 give $99.9922\,\%$ of all residue classes modulo $180180$ and $99.9595\,\%$ of
the classes coprime to $180180$ (all but 14 of 34560).

The crux is [[residual-classes]]. Its part $n \equiv 1 \pmod{180180}$ is the hard core: no identity of the kind
used so far is expected to reach a class of squares (a guess, see the notes there). All 14 classes should
shrink when further primes are brought into the search; that is the next work.
