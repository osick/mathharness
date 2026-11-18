---
kind: lemma
title: "n!+1 is a square iff n!/4 splits into two unitary divisors differing by 1"
---

Let $n \ge 4$ be an integer and put $N = n!/4$ (an integer, since $4 \mid 4! \mid n!$). For each prime $p$ let
$e_p = v_p(N)$ be the exponent of $p$ in $N$. The following are equivalent:

1. $n! + 1 = m^2$ for some integer $m$;
2. $N = a(a+1)$ for some positive integer $a$;
3. there is a set $S$ of primes $p \le n$ such that $D_S = \prod_{p \in S} p^{e_p}$ satisfies
   $\lvert D_S - N/D_S \rvert = 1$.

Moreover, when they hold, $m = \pm(2a+1)$, and $\{a, a+1\} = \{D_S, N/D_S\}$.

## Proof
(1 ⇒ 2.) Suppose $n!+1 = m^2$. Replacing $m$ by $-m$ we may assume $m \ge 0$. Since $n \ge 2$, $n!$ is even, so
$m^2$ is odd and $m$ is odd; write $m = 2a+1$ with $a \ge 0$ an integer. Then
$n! = m^2 - 1 = (2a+1)^2 - 1 = 4a(a+1)$, so $N = n!/4 = a(a+1)$. Since $N \ge 24/4 = 6 > 0$, we have $a \ne 0$, so
$a$ is a positive integer.

(2 ⇒ 1.) If $N = a(a+1)$, then $(2a+1)^2 = 4a(a+1) + 1 = 4N + 1 = n! + 1$, so (1) holds with $m = 2a+1$.

(2 ⇒ 3.) Suppose $N = a(a+1)$ with $a \ge 1$. Any common divisor of $a$ and $a+1$ divides their difference $1$,
so $\gcd(a, a+1) = 1$. Every prime $p$ dividing $N$ divides $n!$, so $p \le n$. For such a prime, $p$ divides
$a(a+1)$ but not both factors; hence the whole power $p^{e_p}$ divides exactly one of $a$, $a+1$, and the other
factor is prime to $p$. Let $S$ be the set of primes $p \mid N$ with $p \mid a$. Then $a$ and $D_S$ have the same
exponent at every prime ($e_p$ for $p \in S$, and $0$ otherwise, because a prime dividing $a$ divides $N$ and so
lies in $S$), so $a = D_S$ and $N/D_S = a+1$. Thus $\lvert D_S - N/D_S \rvert = 1$.

(3 ⇒ 2.) Suppose $S$ is a set of primes $p \le n$ with $\lvert D_S - N/D_S\rvert = 1$. Since $D_S$ is a product of
prime powers $p^{e_p}$ each dividing $N$ and pairwise coprime, $D_S \mid N$, so $D_S$ and $N/D_S$ are positive
integers with product $N$ that differ by $1$. Let $a$ be the smaller of them; then the other is $a+1$, and
$N = a(a+1)$ with $a \ge 1$.

The "moreover" clause: in (1 ⇒ 2) $m = \pm(2a+1)$; in (2 ⇒ 3) $\{a, a+1\} = \{D_S, N/D_S\}$; and since $a(a+1) = N$
determines $a \ge 1$ uniquely ($a(a+1)$ is strictly increasing for $a \ge 1$), these are the same $a$.

## Notes
This turns Brocard's equation into a question about the $2^{\pi(n)}$ unitary divisors of $n!/4$: one of them must
lie within $1$ of $\sqrt{N}$, i.e. $D_S = \lfloor \sqrt{N} \rfloor$ or $\lceil \sqrt N \rceil$ exactly. Example:
$n = 7$, $N = 1260 = 2^2\cdot 3^2\cdot 5 \cdot 7$, $S = \{5,7\}$: $D_S = 35$, $N/D_S = 36$, and $m = 71$.
