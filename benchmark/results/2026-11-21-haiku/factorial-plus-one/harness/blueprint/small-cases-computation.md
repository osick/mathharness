---
kind: computation
title: Exact check of n!+1 for 1 <= n <= 2000
check: python3 code/small_cases.py
bounds: all integers n with 1 <= n <= 2000
---
For every integer $n$ with $1 \le n \le 2000$, the number $n!+1$ is the square of an integer if and only if $n \in \{4, 5, 7\}$.

## Notes
The check computes $n!$ exactly with Python integers and tests whether $n!+1$ is a perfect square using an exact integer square root (`math.isqrt`). It proves the statement for the bounds above and nothing about $n > 2000$; the conjecture [[main]] needs all $n$.
