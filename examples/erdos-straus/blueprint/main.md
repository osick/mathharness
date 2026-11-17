---
kind: theorem
title: The Erdős–Straus conjecture
---
Every integer $n \ge 2$ is [[solvable]].

## Plan
By [[reduction]] it remains to treat $n \equiv 1 \pmod{24}$. Such an $n$ is odd and greater than $1$, so it has
a prime factor $p$; if every prime factor of $n$ were $\not\equiv 1 \pmod{24}$, then $p$ is solvable by
[[reduction]] and $n$ by [[multiples]]. Otherwise $n$ has a prime factor $p \equiv 1 \pmod{24}$, which is
solvable by [[one-mod-24]], and again $n$ is solvable by [[multiples]].

So the conjecture is equivalent to [[one-mod-24]]. That statement is proved modulo [[mordell-classes]]: the
primes in six residue classes modulo $840$. This is the crux, and it is open.
