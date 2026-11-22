---
kind: proposition
title: Brocard at n = p-4 forces 42 to be a square mod p
---
Let $p \ge 11$ be a prime and put $n = p-4$. If $n!+1$ is the square of an integer, then there is an integer $x$ with $x^2 \equiv 42 \pmod p$.

## Proof
Since $p$ is prime, Wilson's theorem gives $(p-1)! \equiv -1 \pmod p$. Write $(p-1)! = n!\,(n+1)(n+2)(n+3) = n!\,(p-3)(p-2)(p-1)$. Modulo $p$ we have $p-1 \equiv -1$, $p-2 \equiv -2$, $p-3 \equiv -3$, so $(p-3)(p-2)(p-1) \equiv -6 \pmod p$. Hence $(p-1)! \equiv -6\cdot n! \pmod p$, and combined with Wilson's theorem, $-6\cdot n! \equiv -1$, that is $6\cdot n! \equiv 1 \pmod p$. Since $p \ge 11$, $p$ does not divide $6$, so $6$ is invertible modulo $p$ and $n! \equiv 6^{-1} \pmod p$. Therefore
$$n!+1 \equiv 1 + 6^{-1} = 6^{-1}\cdot 7 \pmod p.$$

Suppose $n!+1 = m^2$ for some integer $m$. Then $m^2 \equiv 6^{-1}\cdot 7 \pmod p$. Multiplying by $36$ gives $(6m)^2 \equiv 36\cdot 6^{-1}\cdot 7 = 42 \pmod p$, so $x := 6m$ is the required integer. $\blacksquare$

## Notes
This is a filter, not a bound: it rules out primes $p \ge 11$ with $42$ a non-residue mod $p$ as possible values of $n+4$, and says nothing about primes for which $42$ is a residue. In the computed range the only $n = p-4$ with $p \ge 11$ prime and $n!+1$ a square is $n = 7$ ($p = 11$, where $7!+1 = 71^2$). It does not reduce the open tail $n \ge 2001$ by itself. Exact check for primes $11 \le p < 400$ in `code/quadshift4_check.py`: no violation.
