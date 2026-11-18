---
kind: lemma
title: Wilson-type obstructions near a prime
---
Let $n \ge 1$ be an integer and suppose $n! + 1 = m^2$ for some integer $m$. Then:

1. if $p = n+1$ is prime, then $p^2 \mid n! + 1$ (that is, $p$ is a Wilson prime);
2. if $p = n+2$ is prime and $p \ge 3$, then $p \equiv \pm 1 \pmod 8$;
3. if $p = n+3$ is prime and $p \ge 5$, then $p \equiv \pm 1 \pmod 8$.

Equivalently, $n!+1$ is not a perfect square whenever $n+1$ is a prime $p$ with $p^2 \nmid n!+1$, or $n+2$
or $n+3$ is a prime $p \equiv \pm 3 \pmod 8$.

## Proof
Throughout, $p$ is an odd prime and all congruences are modulo $p$. We use Wilson's theorem,
$(p-1)! \equiv -1 \pmod p$, and the second supplement to quadratic reciprocity: for an odd prime $p$, the
residue $2$ is a nonzero square modulo $p$ if and only if $p \equiv \pm 1 \pmod 8$.

(1) Let $p = n+1$ be prime. By Wilson's theorem $p \mid n! + 1 = m^2$. Since $p$ is prime, $p \mid m$, hence
$p^2 \mid m^2 = n!+1$. (For $p = 2$, i.e. $n = 1$: $1!+1 = 2$ is not a square, so the implication holds
vacuously.)

(2) Let $p = n+2 \ge 3$ be prime. Then $(p-1)! = (p-2)!\,(p-1) \equiv -(p-2)!$, so Wilson gives
$-(p-2)! \equiv -1$, i.e. $n! = (p-2)! \equiv 1$. Hence $m^2 = n!+1 \equiv 2$. As $p$ is odd, $2 \not\equiv 0$,
so $2$ is a nonzero square modulo $p$, and therefore $p \equiv \pm 1 \pmod 8$.

(3) Let $p = n+3 \ge 5$ be prime. Then $(p-1)! = (p-3)!\,(p-2)(p-1) \equiv (p-3)!\,(-2)(-1) = 2\,(p-3)!$, so
Wilson gives $2\,(p-3)! \equiv -1$. Since $p$ is odd, $2$ is invertible; let $h$ denote the inverse of $2$
modulo $p$. Then $n! = (p-3)! \equiv -h$, so $m^2 = n!+1 \equiv 1 - h \equiv 2h - h = h$ (using $2h \equiv 1$).
Here $h \not\equiv 0$, so $h \equiv m^2$ is a nonzero square modulo $p$. Since $4h \equiv 2$ and $4 = 2^2$ is
a nonzero square, $2 \equiv 2^2 \cdot m^2 = (2m)^2$ is a nonzero square modulo $p$. Therefore $p \equiv \pm 1 \pmod 8$. $\blacksquare$

## Notes
Sanity check (exploration only, not part of the proof): `python3 code/wilson_obstruction_check.py` confirms the
residues of $n!+1$ modulo $n+1, n+2, n+3$ for all $n \le 3000$ and that the known solutions $n = 4, 5, 7$ are
not excluded ($n=4$: $p=5$ is a Wilson prime, $25 \mid 25$).

This removes from the open crux (no-large-unitary-split) every $n$ for which $n+1$ is a non-Wilson prime
(only $5, 13, 563$ are known Wilson primes), and every $n$ for which $n+2$ or $n+3$ is a prime $\equiv \pm 3
\pmod 8$. It says nothing about $n$ far from primes, so it does not settle the crux.
