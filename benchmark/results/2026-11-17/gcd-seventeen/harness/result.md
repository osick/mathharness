# What the harness presents as proved

Every statement that `mh status` shows as reviewed or verified, in the order of the argument.

## A common divisor of n^17+9 and (n+1)^17+9 [main] - verified (re-run)

The answer to the question is **no**. For

$n = 8424432925592889329288197322308900672459420460792433$

the two numbers $n^{17}+9$ and $(n+1)^{17}+9$ are both divisible by

$p = 8936582237915716659950962253358945635793453256935559 > 1$,

and in fact $\gcd(n^{17}+9,\,(n+1)^{17}+9) = p$.

**Proof.** The command `python3 code/check_n.py` computes $a = n^{17}+9$ and $b = (n+1)^{17}+9$ with Python's exact
integers, checks $a \equiv b \equiv 0 \pmod p$, and computes $\gcd(a, b)$, which equals $p$. Divisibility of
both numbers by $p > 1$ is all the claim needs; no primality of $p$ is used.

