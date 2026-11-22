---
kind: computation
title: Exact check of n!+1 for 2001 <= n <= 5000
check: python3 code/tail_2001_5000.py
bounds: all integers n with 2001 <= n <= 5000
---
For every integer $n$ with $2001 \le n \le 5000$, the number $n!+1$ is not the square of an integer.

## Notes
This is a computation, not a proof: it covers only the range $2001 \le n \le 5000$ and says nothing about $n \ge 5001$. It is a partial step toward [[tail-beyond-2000]], which asks the same question for all $n \ge 2001$; that statement remains open and is not changed by this one. The check uses exact big-integer arithmetic (`math.isqrt`), with the factorial built incrementally from $(2000)!$, the value already covered by [[small-cases-computation]].
