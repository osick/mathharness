---
kind: lemma
title: Quadratic-residue obstruction from any prime above n
---
Let $n \ge 1$ be an integer and suppose $n! + 1 = m^2$ for some integer $m$. Let $p > n$ be a prime, put
$k = p - n \ge 1$, and $c_k = (k-1)!\,\bigl((k-1)! + (-1)^k\bigr)$. Then $c_k$ is a square modulo $p$
(possibly $\equiv 0$); that is, the Legendre symbol satisfies $\left(\frac{c_k}{p}\right) \ne -1$ when $p$ is odd.
Moreover, if $p \mid c_k$, then $p^2 \mid n!+1$ in case $k = 1$ (Wilson prime), and in general
$p \mid (k-1)! + (-1)^k$ forces $p \mid m$.

Equivalently: $n!+1$ is not a perfect square whenever there is an odd prime $p > n$ with
$\left(\frac{c_{p-n}}{p}\right) = -1$.

## Proof
Let $p > n$ be prime and $k = p - n$, so $1 \le k \le p$, and in fact $k \le p - 1$ because $n \ge 1$. All
congruences are modulo $p$. Since $k - 1 < p$, the factorial $f = (k-1)!$ is a product of integers in
$\{1, \dots, p-1\}$ (empty product $1$ if $k=1$), so $p \nmid f$ and $f$ is invertible modulo $p$.

Write $(p-1)! = n! \cdot \prod_{j=1}^{k-1} (p - j)$, which holds because $p - 1 = n + (k-1)$ and the factors
$n+1, \dots, p-1$ are exactly $p-(k-1), \dots, p-1$. Each $p - j \equiv -j$, so
$\prod_{j=1}^{k-1}(p-j) \equiv (-1)^{k-1} f$. Wilson's theorem gives $(p-1)! \equiv -1$, hence
$n! \,(-1)^{k-1} f \equiv -1$, i.e. $n! \equiv (-1)^k f^{-1}$ (multiply by $(-1)^{k-1}f^{-1}$ and use
$(-1)^{k-1}\cdot(-1) = (-1)^k$).

Therefore $m^2 = n! + 1 \equiv 1 + (-1)^k f^{-1} = f^{-1}\bigl(f + (-1)^k\bigr)$. Multiplying by $f^2$,
$(fm)^2 \equiv f\bigl(f + (-1)^k\bigr) = c_k$. So $c_k$ is congruent to a square modulo $p$; for odd $p$ this
means $\left(\frac{c_k}{p}\right) \in \{0, 1\}$, i.e. $\ne -1$.

For the "moreover" clause: if $p \mid c_k$ then, as $p \nmid f$, $p \mid f + (-1)^k$, so $(fm)^2 \equiv 0$, hence
$p \mid fm$ and, since $p \nmid f$, $p \mid m$. Then $p^2 \mid m^2 = n!+1$; for $k=1$ this says $p = n+1$ is a
Wilson prime. $\blacksquare$

## Notes
This generalizes [[wilson-obstructions]], which is the case $k = 1, 2, 3$: $c_1 = 0$, $c_2 = 1\cdot(1+1) = 2$,
$c_3 = 2\,(2-1) = 2$, giving the conditions "$2$ is a square mod $p$" for $p = n+2, n+3$. For $k = 4$,
$c_4 = 6\cdot 7 = 42$; for $k=5$, $c_5 = 24\cdot 23$.

Relevance to the crux (no-large-unitary-split): every $n > 200000$ for which *some* prime $p > n$ has
$(c_{p-n}/p) = -1$ is excluded. Heuristically each prime above $n$ excludes $n$ with probability about $1/2$,
independently, so the set of $n$ surviving the first $r$ primes above $n$ has density about $2^{-r}$; this is
the sieve used in the large computer searches. It cannot prove the crux by itself: it is a condition on finitely
many residues for each $n$, and nothing here shows that for every $n$ some prime in a bounded window fails.

Exploration check (not part of the proof): `python3 code/prime_shift_obstruction_check.py` compares
$n!+1 \bmod p$ with the predicted residue for all $n \le 2000$ and primes $p \in (n, n+60]$, and confirms that
the solutions $n = 4, 5, 7$ are never excluded. Result: 0 mismatches.
