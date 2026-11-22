---
kind: proposition
title: Brocard at n = p-1 forces a Wilson prime
---
Let $p$ be a prime and put $n = p-1$. If $n!+1$ is the square of an integer, then $p^2$ divides $n!+1 = (p-1)!+1$. That is, $p$ is a Wilson prime.

## Proof
By Wilson's theorem, $(p-1)! \equiv -1 \pmod p$, so $N := (p-1)!+1$ is divisible by $p$.

Suppose $N = m^2$ for some integer $m$. Then $p \mid m^2$. Since $p$ is prime, $p \mid m$, hence $p^2 \mid m^2 = N$. This is the claim.

(For $p = 2$ the hypothesis is never satisfied, since $1!+1 = 2$ is not a square, so the statement holds vacuously.) $\blacksquare$

## Notes
This is a reduction, not a solution. It shows that the Brocard question restricted to the values $n$ for which $n+1$ is prime can only have solutions at Wilson primes $p$. It does not show that the set of Wilson primes is finite, so it does not bound $n$. The known solution $n = 4$ corresponds to $p = 5$, a Wilson prime, as the proposition requires. The statement itself does not depend on any literature; the remark that only finitely many Wilson primes are known is not verified here and is not used.
