---
kind: proposition
title: Brocard at n = p-3 forces 2 to be a square mod p
---
Let $p$ be a prime with $p \ge 7$ and put $n = p-3$. If $n!+1$ is the square of an integer, then there is an integer $x$ with $x^2 \equiv 2 \pmod p$.

## Proof
Since $p$ is prime, Wilson's theorem gives $(p-1)! \equiv -1 \pmod p$. Also $(p-1)! = (p-1)(p-2)\cdot(p-3)! = (p-1)(p-2)\cdot n!$. Modulo $p$ we have $p-1 \equiv -1$ and $p-2 \equiv -2$, so $(p-1)(p-2) \equiv 2$, and therefore $(p-1)! \equiv 2\cdot n! \pmod p$. Combining with Wilson's theorem, $2\cdot n! \equiv -1 \pmod p$, so $n! \equiv -2^{-1} \pmod p$, where $2^{-1}$ denotes an inverse of $2$ modulo $p$ (which exists since $p$ is odd). Hence
$$n!+1 \equiv 1 - 2^{-1} = 2^{-1} \pmod p.$$

Suppose $n!+1 = m^2$ for some integer $m$. Then $m^2 \equiv 2^{-1} \pmod p$, and multiplying by $4$ gives $(2m)^2 \equiv 4\cdot 2^{-1} = 2 \pmod p$. So $x := 2m$ is the required integer. $\blacksquare$

## Notes
This is a filter, not a bound: it only says that $p \equiv \pm 1 \pmod 8$ whenever $p = n+3$ is prime and $n!+1$ is a square. It does not decide whether any such $n$ exists. Example check: $p = 7$, $n = 4$, $4!+1 = 25 = 5^2$, and $3^2 = 9 \equiv 2 \pmod 7$.
