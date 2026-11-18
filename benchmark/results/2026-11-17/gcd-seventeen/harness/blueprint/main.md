---
kind: computation
title: A common divisor of n^17+9 and (n+1)^17+9
check: python3 code/check_n.py
bounds: the single value n = 8424432925592889329288197322308900672459420460792433; exact integer arithmetic
---
The answer to the question is **no**. For

$n = 8424432925592889329288197322308900672459420460792433$

the two numbers $n^{17}+9$ and $(n+1)^{17}+9$ are both divisible by

$p = 8936582237915716659950962253358945635793453256935559 > 1$,

and in fact $\gcd(n^{17}+9,\,(n+1)^{17}+9) = p$.

## Proof
The command `python3 code/check_n.py` computes $a = n^{17}+9$ and $b = (n+1)^{17}+9$ with Python's exact
integers, checks $a \equiv b \equiv 0 \pmod p$, and computes $\gcd(a, b)$, which equals $p$. Divisibility of
both numbers by $p > 1$ is all the claim needs; no primality of $p$ is used.

## Notes
How $n$ was found (`python3 code/find_n.py`, not part of the check): any common prime factor of
$f(x) = x^{17}+9$ and $g(x) = (x+1)^{17}+9$ at $x = n$ divides the resultant $\operatorname{Res}(f, g)$,
computed exactly as a Sylvester determinant: it equals $p$ above, which has no prime factor below $10^6$ and
passes a Miller–Rabin test to 20 bases (so $p$ is a probable prime). Over $\mathbb F_p$ the gcd of $f$ and
$g$ is linear, with root $n$. If $p$ is prime, this makes $n$ the least positive integer with a common divisor
greater than 1, since then every common divisor is a power of $p$ and $p \mid \gcd$ exactly when
$n$ lies in this one residue class mod $p$. The minimality is not part of the claim and is not checked.
