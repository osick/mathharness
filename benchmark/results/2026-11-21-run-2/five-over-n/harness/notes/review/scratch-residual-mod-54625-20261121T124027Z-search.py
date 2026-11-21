"""Referee scratch for residual-mod-54625: look for a counterexample with a solver that knows nothing
of the tables of the proof.

For n and x = (n + e) / 5 (e >= 1, e = -n mod 5):  5/n - 1/x = e / (n x) = p / q in lowest terms, and
1/y + 1/z = p/q  iff  (p y - q)(p z - q) = q^2.  So look for a divisor d of q^2 with p | q + d and
p | q + q^2/d.  Every answer is checked in the form of the definition: 5xyz = n(yz + xz + xy).
"""
import sys
from math import gcd, isqrt

EXCL = {1, 1151, 2396, 2876, 6651, 8951, 10926, 11021, 12076, 13801, 17576, 19876,
        21851, 23001, 24151, 24726, 27256, 28501, 28521, 30021, 31626, 32776, 33926, 35076,
        35651, 37146, 42551, 43701, 44851, 46001, 46576, 50256, 50351, 52651, 53476}
TEN = {1, 29, 96, 116, 144, 162, 211, 254, 277, 305}
L = 3042175500


def sieve(N):
    s = bytearray([1]) * (N + 1)
    s[0:2] = b"\0\0"
    for i in range(2, isqrt(N) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(N + 1) if s[i]]


BOUND = 100000  # trial division is complete for m < BOUND^2 = 10^10
PRIMES = sieve(BOUND)


def factor(m):
    f = {}
    for p in PRIMES:
        if p * p > m:
            break
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
    if m > 1:
        assert m < BOUND ** 2, m
        f[m] = f.get(m, 0) + 1
    return f


def divisors_of_square(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** i for d in ds for i in range(2 * e + 1)]
    return ds


def solve(n, emax=400):
    fn = factor(n)
    for e in range(1, emax):
        if (n + e) % 5:
            continue
        x = (n + e) // 5
        fx = factor(x)
        f = dict(fn)
        for p, k in fx.items():
            f[p] = f.get(p, 0) + k
        N = n * x
        g = gcd(e, N)
        p_, q = e // g, N // g
        gg = g
        for pr in list(f):
            while gg % pr == 0:
                gg //= pr
                f[pr] -= 1
            if f[pr] == 0:
                del f[pr]
        assert gg == 1
        for d in divisors_of_square(f):
            if d > q:
                continue
            if (q + d) % p_ == 0 and (q + q * q // d) % p_ == 0:
                y, z = (q + d) // p_, (q + q * q // d) // p_
                assert x > 0 and y > 0 and z > 0
                assert 5 * x * y * z == n * (y * z + x * z + x * y), (n, x, y, z)
                return x, y, z, e
    return None


def crt2(r1, m1, r2, m2):
    g = gcd(m1, m2)
    assert (r2 - r1) % g == 0
    j = ((r2 - r1) // g * pow(m1 // g, -1, m2 // g)) % (m2 // g)
    return r1 + m1 * j, m1 // g * m2


jmax = int(sys.argv[1]) if len(sys.argv) > 1 else 400

# (1) the first n = 1 + 278460 j that meet the hypotheses
tested = skipped = 0
worst = (0, None)
missing = []
for j in range(1, jmax + 1):
    n = 1 + 278460 * j
    if n % 54625 in EXCL:
        skipped += 1
        continue
    s = solve(n)
    tested += 1
    if s is None:
        missing.append(n)
    elif s[3] > worst[0]:
        worst = (s[3], n)
print("(1) n = 1 + 278460 j, j = 1..%d: %d meet the hypotheses (%d excluded); "
      "no solution found for: %s; largest e needed: %d (n = %s)"
      % (jmax, tested, skipped, missing, worst[0], worst[1]))
n = 278461
print("    smallest case n = 278461, residue mod 54625 = %d, mod 437 = %d: x, y, z, e = %s"
      % (n % 54625, n % 437, solve(n)))

# (2) the smallest n >= 2 of every class mod 3042175500 that the proof serves with a row of Table 1
#     (n mod 437 one of the ten, n mod 54625 not excluded): 215 classes
tested = 0
missing = []
worst = (0, None)
for m4 in sorted(TEN):
    for r in range(1, 125, 5):
        n0, M = crt2(1, 278460, m4, 437)
        n0, M = crt2(n0, M, r, 125)
        assert M == L
        if n0 % 54625 in EXCL:
            continue
        if n0 < 2:
            n0 += L
        s = solve(n0)
        tested += 1
        if s is None:
            missing.append(n0)
        elif s[3] > worst[0]:
            worst = (s[3], n0)
print("(2) smallest n of each class served by a row: %d classes; no solution found for: %s; "
      "largest e needed: %d (n = %s)" % (tested, missing, worst[0], worst[1]))
