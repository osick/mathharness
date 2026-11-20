#!/usr/bin/env python3
"""Referee scratch for residual-6404580 (review 20261120T181152Z).

Independent of the project's code.  Three things:

 1. the residue arithmetic that links the three classes mod 6404580 with the six classes mod 32022900;
 2. an honest attempt to find an unsolvable n >= 2 in the three classes (small members, and members of
    the six hard classes mod 32022900), by a direct search for x, y, z with 5xyz = n(yz+xz+xy);
 3. the degenerate member n = 1 of the class 1 (excluded by n >= 2), by exhaustive search.
"""
from math import gcd
from itertools import product

M = 6404580
M5 = 32022900
THREE = [1, 5012281, 5569201]
SIX = [1, 5569201, 6404581, 24226021, 25618321, 31187521]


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


def divisors_of_square(fs):
    ds = [1]
    for p, e in fs.items():
        ds = [d * p**k for d in ds for k in range(2 * e + 1)]
    return ds


def solve(n, xtries=400):
    """Search x just above n/5; then (a y - b)(a z - b) = b^2 for a/b = 5/n - 1/x in lowest terms."""
    fn = factor(n)
    x = n // 5 + 1
    for _ in range(xtries):
        a, b = 5 * x - n, n * x
        g = gcd(a, b)
        a, b = a // g, b // g
        fb = factor(b) if g > 1 else None
        if fb is None:
            fb = dict(fn)
            for p, e in factor(x).items():
                fb[p] = fb.get(p, 0) + e
        for d in divisors_of_square(fb):
            if d <= b and (d + b) % a == 0:
                y = (d + b) // a
                e = b * b // d
                if (e + b) % a == 0:
                    z = (e + b) // a
                    if 5 * x * y * z == n * (y * z + x * z + x * y) and min(x, y, z) > 0:
                        return x, y, z
        x += 1
    return None


def main():
    # 1. residue arithmetic
    assert M5 == 5 * M
    assert sorted(set(r % M for r in SIX)) == sorted(THREE), "six classes do not lie over the three"
    lifts = sorted(b + M * v for b in THREE for v in range(5))
    assert len(lifts) == 15 and all(l % M in THREE for l in lifts)
    assert set(SIX) <= set(lifts)
    print("1. residues: the six classes mod", M5, "lie over the three mod", M,
          "; 9 of the 15 lifts are outside the six:", sorted(set(lifts) - set(SIX)))
    assert all(0 <= r < M for r in THREE) and all(0 <= r < M5 for r in SIX)

    # 2. search for a counterexample
    bad = []
    count = 0
    for r in THREE:
        for t in range(0, 150):
            n = r + M * t
            if n < 2:
                continue
            count += 1
            if solve(n) is None:
                bad.append(n)
    for r in SIX:
        for t in range(0, 150):
            n = r + M5 * t
            if n < 2:
                continue
            count += 1
            if solve(n) is None:
                bad.append(n)
    print("2. members tested:", count, "; no solution found by this search for:", bad)

    # 3. n = 1: 1/x+1/y+1/z <= 3 < 5.  Exhaustive check of a box anyway.
    sols = [(x, y, z) for x, y, z in product(range(1, 40), repeat=3)
            if 5 * x * y * z == 1 * (y * z + x * z + x * y)]
    print("3. n = 1, solutions with x,y,z < 40:", sols)


if __name__ == "__main__":
    main()
