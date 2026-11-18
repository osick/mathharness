"""Brocard search: find all n with 1 <= n <= N such that n! + 1 is a perfect square.

Method (rigorous, exact integer arithmetic):
  * For a prime p > N and n <= N, n! is not divisible by p.  If n! + 1 is a
    quadratic non-residue mod p (Euler's criterion: (n!+1)^((p-1)/2) = -1 mod p),
    then n! + 1 is not a perfect square.
  * Every n not eliminated by some sieving prime is checked exactly with
    math.isqrt on the full integer n! + 1.
Prints the list of solutions and asserts it equals [4, 5, 7].
"""
import math
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 200_000
EXACT_LIMIT = 3000  # survivors above this would be reported, not silently passed


def is_prime(m: int) -> bool:
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):  # deterministic for m < 3.3e24
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(s - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def primes_above(n: int, k: int):
    out, m = [], n + 1
    while len(out) < k:
        if is_prime(m):
            out.append(m)
        m += 1
    return out


alive = list(range(1, N + 1))
for p in primes_above(N, 60):
    if len(alive) <= 3:
        break
    alive_set = set(alive)
    e = (p - 1) // 2
    f = 1
    survivors = []
    for n in range(1, alive[-1] + 1):
        f = f * n % p
        if n in alive_set and pow(f + 1, e, p) != p - 1:
            survivors.append(n)
    alive = survivors

solutions = []
for n in alive:
    if n > EXACT_LIMIT:
        raise SystemExit(f"survivor n={n} above exact limit; not decided")
    v = math.factorial(n) + 1
    r = math.isqrt(v)
    if r * r == v:
        solutions.append(n)
    else:
        raise SystemExit(f"survivor n={n} is not a square but was not sieved; increase primes")

print(f"N={N}: solutions {solutions}")
assert solutions == [4, 5, 7], solutions
print("OK")
