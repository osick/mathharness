#!/usr/bin/env python3
"""Referee scratch for `main` (review 20261120T161930Z): look for a counterexample.

A search that finds nothing proves only its bounds.

Usage: main-20261120T161930Z-search.py ALL_BOUND RESIDUAL_BOUND

 1. naive triple loop for 2 <= n <= 40 (independent of the method below);
 2. every n with 2 <= n <= ALL_BOUND;
 3. every n = 1 mod 420 with 2 <= n <= RESIDUAL_BOUND (the class no cited, verified statement covers).

Method for 2 and 3: x runs over n/5 < x <= 3n/5 (the smallest of x <= y <= z). Put
a/b = 5/n - 1/x in lowest terms. Then a/b = 1/y + 1/z iff (a y - b)(a z - b) = b^2, i.e. iff b^2 has a
divisor d with d = -b mod a. Every solution found is checked against 5xyz = n(yz + xz + xy) in exact
integers, so a bug can only produce a false "no solution", never a false solution.
"""
import sys
from math import gcd


def factor(m):
    f = {}
    p = 2
    while p * p <= m:
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
        p += 1 if p == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def divisors(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    return ds


def solve(n):
    """Return (x, y, z) with 5xyz = n(yz+xz+xy), or None if there is none."""
    fn = factor(n)
    for x in range(n // 5 + 1, 3 * n // 5 + 1):
        a, b = 5 * x - n, n * x
        g = gcd(a, b)
        a, b = a // g, b // g
        fb = factor(b) if b < 10 ** 7 else None
        if fb is None:
            # b = n*x/g: factor through n and x
            fb = {}
            for src in (fn, factor(x)):
                for p, e in src.items():
                    fb[p] = fb.get(p, 0) + e
            for p, e in factor(g).items():
                fb[p] -= e
                if fb[p] == 0:
                    del fb[p]
        f2 = {p: 2 * e for p, e in fb.items()}
        for d in divisors(f2):
            if d <= b and (d + b) % a == 0:
                y = (d + b) // a
                z = (b * b // d + b) // a
                assert 5 * x * y * z == n * (y * z + x * z + x * y), (n, x, y, z)
                assert x > 0 and y > 0 and z > 0
                return x, y, z
    return None


def naive(n):
    # x <= y <= z, so 1/x < 5/n <= 3/x and 1/y < 5/n - 1/x <= 2/y
    for x in range(n // 5 + 1, 3 * n // 5 + 1):
        a, b = 5 * x - n, n * x
        for y in range(max(x, b // a + 1), 2 * b // a + 1):
            num, den = a * y - b, b * y
            if num > 0 and den % num == 0:
                z = den // num
                if 5 * x * y * z == n * (y * z + x * z + x * y):
                    return x, y, z
    return None


def main():
    all_bound, res_bound = int(sys.argv[1]), int(sys.argv[2])
    bad = []
    for n in range(2, 41):
        s, t = naive(n), solve(n)
        if (s is None) != (t is None):
            print("METHODS DISAGREE at", n, s, t)
        if s is None:
            bad.append(n)
    print("naive, 2..40: unsolvable:", bad)
    print("n = 1: naive", naive(1), "divisor method", solve(1), "(1 must be unsolvable)")

    bad = [n for n in range(2, all_bound + 1) if solve(n) is None]
    print("all n in 2..%d: unsolvable: %s" % (all_bound, bad))

    bad, cnt, worst = [], 0, (0, 0)
    for n in range(421, res_bound + 1, 420):
        s = solve(n)
        cnt += 1
        if s is None:
            bad.append(n)
        else:
            worst = max(worst, (s[0] - n // 5, n))
    print("n = 1 mod 420, 421..%d: %d values, unsolvable: %s" % (res_bound, cnt, bad))
    print("largest offset x - floor(n/5) needed, and where:", worst)
    for n in (421, 841, 1261, 1681, 2101):
        print(" ", n, solve(n))


if __name__ == "__main__":
    main()
