---
kind: lemma
title: Square case n = p-1 forces a Wilson prime
---
Let $p \ge 2001$ be a prime. If $(p-1)!+1$ is the square of an integer, then $p^2$ divides $(p-1)!+1$; that is, $p$ is a Wilson prime.

## Proof
Suppose $(p-1)!+1 = m^2$ for some integer $m$. Since $p$ is prime, Wilson's theorem gives $(p-1)! \equiv -1 \pmod p$, so $(p-1)!+1 \equiv 0 \pmod p$. Hence $p \mid m^2$. As $p$ is prime, $p \mid m$, so $p^2 \mid m^2 = (p-1)!+1$. $\blacksquare$

## Notes
This is a reduction of the sub-case $n = p-1$ of [[tail-beyond-2000]] to the condition that $p$ is a Wilson prime. It does not settle the sub-case: it shows that a counterexample there would be a Wilson prime $p \ge 2001$ with $(p-1)!+1$ a square. To my recollection the only known Wilson primes are $5$, $13$, $563$ (uncited here; not to be relied on until a source is entered), so the sub-case reduces to an open question about Wilson primes. Only the divisibility step is proved here; the search range of Wilson primes is not used.
