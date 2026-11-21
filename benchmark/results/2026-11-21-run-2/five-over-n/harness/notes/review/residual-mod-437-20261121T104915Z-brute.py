#!/usr/bin/env python3
"""Referee scratch for residual-mod-437: a search for solutions that does not use the proof.

For n = 1 mod 278460, n >= 2, with n mod 437 outside the ten numbers, look for x, y, z > 0 with
5xyz = n(yz + xz + xy), by the general method:
  x = (n + m)/5 with m > 0, m = -n mod 5;  then 1/y + 1/z = m/(n x) = m'/N' in lowest terms, and
  (m'y - N')(m'z - N') = N'^2, so one needs a divisor d of N'^2 with d = -N' mod m'.
A failure to find a solution within the bound on m would be a candidate counterexample (to be looked at,
not yet a refutation); the search is complete for each m it tries.
"""
import sys
from math import gcd

TEN = {1, 29, 96, 116, 144, 162, 211, 254, 277, 305}
M0 = 278460


def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors_of_square(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** i for d in ds for i in range(2 * e + 1)]
    return ds


def find(n, mmax):
    m0 = (-n) % 5
    if m0 == 0:
        m0 = 5
    fn = factor(n)
    for m in range(m0, mmax + 1, 5):
        x = (n + m) // 5
        g = gcd(m, n * x)
        m1, N1 = m // g, (n * x) // g
        f = {}
        for p, e in fn.items():
            f[p] = f.get(p, 0) + e
        for p, e in factor(x).items():
            f[p] = f.get(p, 0) + e
        for p, e in factor(g).items():
            f[p] -= e
        f = {p: e for p, e in f.items() if e}
        prod = 1
        for p, e in f.items():
            prod *= p ** e
        assert prod == N1
        for d in divisors_of_square(f):
            if (d + N1) % m1 == 0:
                y = (N1 + d) // m1
                z = (N1 + N1 * N1 // d) // m1
                assert (N1 + N1 * N1 // d) % m1 == 0
                assert 5 * x * y * z == n * (y * z + x * z + x * y), (n, x, y, z)
                return m, x, y, z
    return None


def isprime(n):
    return n > 1 and len(factor(n)) == 1 and list(factor(n).values()) == [1]


jmax = int(sys.argv[1]) if len(sys.argv) > 1 else 400
mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
tested = primes = 0
worst = (0, None)
fails = []
for j in range(1, jmax + 1):
    n = M0 * j + 1
    if n % 437 in TEN:
        continue
    res = find(n, mmax)
    tested += 1
    primes += isprime(n)
    if res is None:
        fails.append(n)
        print('NO SOLUTION FOUND with m <= %d for n = %d (n mod 437 = %d, mod 23 = %d, mod 19 = %d)'
              % (mmax, n, n % 437, n % 23, n % 19))
    elif res[0] > worst[0]:
        worst = (res[0], n)
print('tested %d values n = 278460 j + 1, 1 <= j <= %d, outside the ten classes (%d of them prime)'
      % (tested, jmax, primes))
print('largest m = 5x - n that was needed: %d (at n = %d)' % worst)
print('failures:', fails)

# sanity of the searcher itself: it must find nothing for n = 1 (5 = 1/x + 1/y + 1/z is impossible)
assert find(1, 3000) is None
# and on small n it must agree with a naive triple loop
def naive(n):
    for x in range(1, 3 * n + 1):
        for y in range(x, 6 * n * n + 1):
            num = 5 * x * y - n * (x + y)
            if num > 0 and (n * x * y) % num == 0:
                return True
            if num > 0 and n * x * y // num < y:
                break
    return False
for n in range(2, 60):
    assert (find(n, 5 * n) is not None) == naive(n), n
print('searcher agrees with a naive search for 2 <= n < 60; finds nothing for n = 1')
