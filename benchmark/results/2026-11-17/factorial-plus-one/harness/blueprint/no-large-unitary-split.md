---
kind: conjecture
title: "For n > 200000, no unitary divisor of n!/4 is within 1 of its cofactor"
---

For every integer $n > 200000$, with $N = n!/4$ and $e_p = v_p(N)$ for each prime $p$, there is no set $S$ of
primes $p \le n$ such that $D_S = \prod_{p\in S} p^{e_p}$ satisfies $\lvert D_S - N/D_S \rvert = 1$.

## Notes
Equivalent to Brocard's problem above $200000$ by [[brocard-unitary-split]]; this is the form the crux now takes.
It is open. Heuristically there are $2^{\pi(n)}$ unitary divisors spread over a range of logarithmic width
$\log N$, and the chance that one lands within $1$ of $\sqrt N$ is about $2^{\pi(n)}/\sqrt{N}$, which tends to $0$
super-exponentially; this is the usual reason to believe the conjecture, not a proof.

Partial progress: [[wilson-obstructions]] settles the conjecture for every $n$ with $n+1$ a prime that is not a
Wilson prime, and every $n$ with $n+2$ or $n+3$ a prime $\equiv \pm 3 \pmod 8$. What remains is the $n$ whose
neighbours $n+1, n+2, n+3$ avoid these primes.
