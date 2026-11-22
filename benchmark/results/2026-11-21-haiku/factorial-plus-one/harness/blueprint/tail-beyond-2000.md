---
kind: conjecture
title: No n >= 2001 has n!+1 a perfect square
---
There is no integer $n \ge 2001$ such that $n!+1$ is the square of an integer.

## Notes
This is the whole of the crux after the computation. It is the open part of [[main]] once
[[small-cases-computation]] has settled every $n \le 2000$. It is stated as a conjecture: nothing proves it here.
The reduction to it is [[main-reduction]].

Any proof must control $n!$ for all $n \ge 2001$ at once. The known partial results in the blueprint (the
modular filters [[twin-shift-quadratic-residue]], [[triple-shift-quadratic-residue]], [[wilson-prime-reduction]])
cut down the candidates for a prime $p$ near $n$ but do not exclude all $n$ beyond 2000.
