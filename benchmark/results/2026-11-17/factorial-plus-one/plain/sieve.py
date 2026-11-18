"""Verify: for 1 <= n <= N, n!+1 is a square only for n in {4,5,7}.

Exact check for n <= 200; for every n <= N, look for a prime p > N with
(n!+1 | p) = -1 (Euler's criterion), which certifies n!+1 is not a square.
"""
import math, sys


def is_prime(m):
    if m < 2:
        return False
    d = 2
    while d * d <= m:
        if m % d == 0:
            return False
        d += 1
    return True


def nextprime(m):
    m += 1
    while not is_prime(m):
        m += 1
    return m

N = int(sys.argv[1])
sols = [n for n in range(1, 201) if math.isqrt(math.factorial(n) + 1) ** 2 == math.factorial(n) + 1]
print("exact sols n<=200:", sols)
ps = []
p = N
for _ in range(40):
    p = nextprime(p)
    ps.append(p)
f = [1] * len(ps)
bad = []
used = {}
for n in range(1, N + 1):
    for i, p in enumerate(ps):
        f[i] = f[i] * n % p
    ok = False
    for i, p in enumerate(ps):
        if pow((f[i] + 1) % p, (p - 1) // 2, p) == p - 1:
            ok = True
            used[i] = used.get(i, 0) + 1
            break
    if not ok:
        bad.append(n)
print("primes", ps, "unsieved n:", bad, used)
