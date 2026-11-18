---
kind: computation
title: "No solutions of n!+1=m^2 for n up to 200000 other than 4, 5, 7"
check: "python3 code/brocard_search.py 200000"
bounds: "all integers n with 1 <= n <= 200000"
---

For every integer $n$ with $1 \le n \le 200000$, the number $n! + 1$ is the square of an integer if and only if
$n \in \{4, 5, 7\}$. (Indeed $4!+1 = 5^2$, $5!+1 = 11^2$, $7!+1 = 71^2$.)

## Proof
The script `code/brocard_search.py` uses exact integer arithmetic throughout.

1. *Sieve.* Take primes $p > 200000$ (primality by the deterministic Miller–Rabin test with the first twelve
   prime bases, valid for all integers below $3.3 \cdot 10^{24}$). For $n \le 200000 < p$ we have
   $p \nmid n!$, and the script computes $n! \bmod p$ incrementally. If
   $(n!+1)^{(p-1)/2} \equiv -1 \pmod p$, then by Euler's criterion $n!+1$ is a quadratic non-residue modulo
   $p$, so it is not a perfect square, and $n$ is discarded. Primes are used one after another on the remaining
   $n$ until at most three remain.
2. *Exact check.* Every surviving $n$ is tested on the full integer $n!+1$ with `math.isqrt`; the script stops
   with an error if a survivor exceeds 3000 or is a non-square (that is, it never passes an undecided $n$).
3. The script asserts that the set of solutions is exactly $[4, 5, 7]$ and prints `OK`.

## Notes
This proves the stated range and nothing beyond it. Published searches go far further (Berndt–Galway 2000 to
$10^9$; Matson 2017 to $10^{12}$, per the literature, not yet entered as cited statements).
