"""Referee scratch (residual-mod-54625, 20261121T124749Z).

Attempt to refute: take n = 1 (mod 278460), n >= 2, n mod 54625 not among the 35
listed residues, and look for x <= y <= z with 5xyz = n(yz + xz + xy) by a direct
search that does not use the type-one lemma or any table of the proof.

For fixed x:  5/n - 1/x = a/b  (reduced).  1/y + 1/z = a/b  iff there is a divisor
d of b^2 with d = -b (mod a); then y = (b + d)/a, z = (b + b^2/d)/a.
"""
import sys
from math import gcd, isqrt
from itertools import product

EXC = [1, 1151, 2396, 2876, 6651, 8951, 10926, 11021, 12076, 13801, 17576, 19876,
       21851, 23001, 24151, 24726, 27256, 28501, 28521, 30021, 31626, 32776, 33926, 35076,
       35651, 37146, 42551, 43701, 44851, 46001, 46576, 50256, 50351, 52651, 53476]
assert len(EXC) == 35 and len(set(EXC)) == 35


def factor(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def divisors_of_square(f):
    ps = list(f.items())
    ds = [1]
    for p, e in ps:
        ds = [d * p ** i for d in ds for i in range(2 * e + 1)]
    return ds


def solve(n, span=4000):
    fn = factor(n)
    x0 = n // 5 + 1
    for x in range(x0, x0 + span):
        a = 5 * x - n
        b = n * x
        g = gcd(a, b)
        a //= g
        b //= g
        fb = factor(b) if False else None
        # factor b from factor(n), factor(x), remove g
        f = dict(fn)
        for p, e in factor(x).items():
            f[p] = f.get(p, 0) + e
        for p, e in factor(g).items():
            f[p] -= e
            if f[p] == 0:
                del f[p]
        for d in divisors_of_square(f):
            if (d + b) % a == 0:
                y = (b + d) // a
                z = (b + b * b // d) // a
                assert (b + b * b // d) % a == 0
                assert x > 0 and y > 0 and z > 0
                assert 5 * x * y * z == n * (y * z + x * z + x * y), (n, x, y, z)
                return x, y, z
    return None


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    n = 1
    done = 0
    fails = []
    skipped = 0
    while done < count:
        n += 278460
        if n % 54625 in EXC:
            skipped += 1
            continue
        s = solve(n)
        done += 1
        if s is None:
            fails.append(n)
            print("NO SOLUTION FOUND in span for", n)
    print("checked", done, "values of n up to", n, "; skipped (excluded classes):", skipped,
          "; not found:", fails)


main()
