"""Referee scratch for residual-three-278460 (20261120T170328Z).

Attempt to refute: for the first members of each of the three classes
1, 98281, 114661 mod 278460 (n >= 2), search for positive x <= y <= z with
5xyz = n(yz + xz + xy).  Exact integer arithmetic only.

Also checks the arithmetic the case split rests on.
"""
import sys
from math import gcd

M = 278460
CLASSES = (1, 98281, 114661)


def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors_of_square(fq):
    ds = [1]
    for p, e in fq.items():
        ds = [d * p ** i for d in ds for i in range(2 * e + 1)]
    return ds


def solve(n, fn):
    """Smallest-x solution of 5/n = 1/x + 1/y + 1/z, or None (complete search)."""
    x = n // 5 + 1
    while 5 * x <= 3 * n:
        p, q = 5 * x - n, n * x          # 5/n - 1/x = p/q, p > 0
        g = gcd(p, q)
        p, q = p // g, q // g
        # 1/y + 1/z = p/q  <=>  (py - q)(pz - q) = q^2
        fq = dict(fn)
        for r, e in factor(x).items():
            fq[r] = fq.get(r, 0) + e
        for r, e in factor(g).items():
            fq[r] -= e
        fq = {r: e for r, e in fq.items() if e > 0}
        for d in divisors_of_square(fq):
            if d * d <= q * q and (d + q) % p == 0 and (q * q // d + q) % p == 0:
                y, z = (d + q) // p, (q * q // d + q) // p
                assert x > 0 and y > 0 and z > 0
                assert 5 * x * y * z == n * (y * z + x * z + x * y)
                return x, y, z
        x += 1
    return None


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    # arithmetic behind the case split
    assert M == 1190 * 234 == 2 * 2 * 3 * 3 * 5 * 7 * 13 * 17
    assert 98281 % 1190 == 701 and 114661 % 1190 == 421
    assert all(0 <= r < M for r in CLASSES)
    # n = 1 is in the class 1 and is NOT solvable: 1/x+1/y+1/z <= 3 < 5.
    assert solve(1, {}) is None
    bad = []
    for r in CLASSES:
        for t in range(count):
            n = M * t + r
            if n < 2:
                continue
            fn = factor(n)
            s = solve(n, fn)
            prime = (fn == {n: 1})
            print(r, n, "prime" if prime else "composite", s)
            if s is None:
                bad.append(n)
    print("unsolved:", bad)


if __name__ == "__main__":
    main()
