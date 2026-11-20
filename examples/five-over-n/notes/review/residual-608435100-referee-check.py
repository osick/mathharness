"""Referee scratch check for residual-608435100 (not part of the proof).

1. The fifteen residues of the statement are the fourteen residues of the two
   dependencies together with 377870221, and nothing else.
2. A bounded search for explicit solutions 5/n = 1/x + 1/y + 1/z for the first
   few n >= 2 in each of the fifteen classes (an attempt to refute; it proves
   nothing about all n).

Standard library only, exact integer arithmetic.
"""
import sys
from math import gcd, isqrt

L = 608435100
fifteen = [1, 95233321, 121687021, 224160301, 256183201, 262587781, 280409221, 377870221,
           384274801, 421866901, 448320601, 486748081, 543553921, 570007621, 581981401]
fourteen = [1, 95233321, 121687021, 224160301, 256183201, 262587781, 280409221,
            384274801, 421866901, 448320601, 486748081, 543553921, 570007621, 581981401]

M = int(sys.argv[1]) if len(sys.argv) > 1 else 6
BOUND = isqrt(M * L) + 2
sieve = bytearray([1]) * (BOUND + 1)
sieve[0:2] = b"\x00\x00"
for i in range(2, isqrt(BOUND) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
PRIMES = [i for i in range(BOUND + 1) if sieve[i]]


def factorint(m):
    """Factor m <= M*L by trial division (complete: PRIMES reach sqrt(M*L))."""
    assert 1 <= m <= M * L
    f = {}
    for p in PRIMES:
        if p * p > m:
            break
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def merge(f, g):
    h = dict(f)
    for p, e in g.items():
        h[p] = h.get(p, 0) + e
    return h


assert len(set(fifteen)) == 15 and len(set(fourteen)) == 14
assert set(fifteen) - set(fourteen) == {377870221} and set(fourteen) < set(fifteen)
assert all(0 <= r < L for r in fifteen)
print("set check ok; L =", factorint(L))
print("gcd(r, L):", [gcd(r, L) for r in fifteen])
print("r mod 278460:", sorted(set(r % 278460 for r in fifteen)))
print("(r mod 23, r mod 25, r mod 19):", [(r % 23, r % 25, r % 19) for r in fifteen])


def divisors_sq(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** k for d in ds for k in range(2 * e + 1)]
    return ds


def solve(n, maxj=300):
    """Look for x just above n/5 and y, z with 5/n - 1/x = 1/y + 1/z."""
    fn = factorint(n)
    x0 = n // 5 + 1
    for x in range(x0, x0 + maxj):
        p = 5 * x - n
        q = n * x
        fq = merge(fn, factorint(x))
        # (p*y - q)(p*z - q) = q^2: need a divisor d of q^2 with d = -q mod p
        for d in divisors_sq(fq):
            if (d + q) % p == 0:
                e = q * q // d
                if (e + q) % p == 0:
                    y = (d + q) // p
                    z = (e + q) // p
                    assert x > 0 and y > 0 and z > 0
                    assert 5 * x * y * z == n * (y * z + x * z + x * y)
                    return x, y, z
    return None


bad = []
cnt = 0
for m in range(0, M):
    for r in fifteen:
        n = r + m * L
        if n < 2:
            continue
        s = solve(n)
        cnt += 1
        if s is None:
            bad.append(n)
            print("NO SOLUTION FOUND (bounded search)", n)
        elif m == 0 or r in (1, 377870221):
            print(n, s)
print("tested", cnt, "values of n; unsolved by the bounded search:", bad)
