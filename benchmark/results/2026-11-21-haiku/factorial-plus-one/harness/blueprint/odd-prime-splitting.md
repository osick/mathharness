---
kind: lemma
title: Odd prime powers of n! lie wholly in one of two consecutive factors
uses: [square-test-reformulation]
---
Let $n$ be a positive integer and let $a$ be a positive integer with $n! = 4a(a+1)$. Then for every odd prime $p$, the prime power $p^{v_p(n!)}$ divides $a$ or divides $a+1$.

## Proof
Let $p$ be an odd prime and put $v = v_p(n!)$. Since $n! = 4\,a(a+1)$ and $4$ is coprime to $p$, we have $v_p(a(a+1)) = v_p(n!) = v$.

The integers $a$ and $a+1$ are coprime, so $p$ divides at most one of them. Hence $v_p(a(a+1)) = v_p(a) + v_p(a+1)$ has at most one nonzero summand, and that summand equals $v$. Three cases. If $p \mid a$, then $v_p(a) = v$, so $p^{v} \mid a$. If $p \mid a+1$, then $v_p(a+1) = v$, so $p^{v} \mid a+1$. If $p$ divides neither, then $v = 0$ and $p^{0} = 1$ divides $a$. In every case the claim holds. $\blacksquare

## Notes
This is the basic structure of the crux: a solution of $n! = 4a(a+1)$ splits the odd part of $n!$ into a complementary pair of coprime factors that differ by $1$ (up to the factor $4$ and the power of $2$). The lemma does not decide whether such a split exists; it only says the odd primes cannot be shared between $a$ and $a+1$. It is not a proof of the conjecture [[main]].
