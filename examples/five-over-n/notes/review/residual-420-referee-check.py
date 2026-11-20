#!/usr/bin/env python3
"""Referee scratch for residual-420. Independent of code/.

1. Sanity of the set E_1 of leftover-278460 as quoted in the packet.
2. The case split of the proof: for every n = 1 mod 420 in a range, n mod L1 is in E1 or not
   (trivially), and count how the two cases are populated.
3. Attempt to refute: search for n = 1 mod 420, n >= 2, with NO solution of
   5xyz = n(yz+xz+xy).  For each n the search is exhaustive over x (n/5 < x <= 3n/5) when the
   quick search fails, so a reported failure would be a true counterexample.
"""
import sys
from fractions import Fraction
from math import gcd

L1 = 278460
E1 = [1, 13861, 22681, 25201, 32761, 46621, 47881, 64261, 65521, 71821, 88201, 90721, 97021,
      98281, 107101, 114661, 120961, 128521, 129781, 131041, 139861, 153721, 161281, 162541, 163801,
      172621, 194041, 195301, 196561, 219241, 221761, 228061, 235621, 238141, 243181, 259561, 260821,
      262081, 270901]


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


def divisors_from(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return ds


def two_unit(a, b, fb):
    """Return (y, z) with a/b = 1/y + 1/z (a, b coprime, a >= 1) or None.
    (a y - b)(a z - b) = b^2: need a divisor d of b^2 with d = -b mod a."""
    f2 = {p: 2 * e for p, e in fb.items()}
    for d in divisors_from(f2):
        if (d + b) % a == 0:
            e = b * b // d
            if (e + b) % a == 0:
                return (d + b) // a, (e + b) // a
    return None


def solve(n, fn):
    """Exhaustive: the smallest of x,y,z satisfies n/5 < x <= 3n/5."""
    x = n // 5 + 1
    while 5 * x <= 3 * n:
        num, den = 5 * x - n, n * x
        g = gcd(num, den)
        a, b = num // g, den // g
        # factor b from the factors of n and x
        fb = factor(b) if b < 10 ** 7 else None
        if fb is None:
            fx = factor(x)
            fb = dict(fn)
            for p, e in fx.items():
                fb[p] = fb.get(p, 0) + e
            gg = g
            for p in list(fb):
                while gg % p == 0 and fb[p] > 0:
                    gg //= p
                    fb[p] -= 1
                if fb[p] == 0:
                    del fb[p]
            assert gg == 1
        r = two_unit(a, b, fb)
        if r:
            y, z = r
            assert 5 * x * y * z == n * (y * z + x * z + x * y) and x > 0 and y > 0 and z > 0
            return x, y, z
        x += 1
    return None


def main():
    bound = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    # 1. sanity of E1
    assert 4 * 9 * 5 * 7 * 13 * 17 == L1
    assert len(E1) == 39 == len(set(E1))
    assert all(0 <= r < L1 for r in E1)
    print("E1: 39 distinct residues in [0, L1):", True)
    print("E1 all = 1 mod 420:", all(r % 420 == 1 for r in E1))
    print("E1 all coprime to L1:", all(gcd(r, L1) == 1 for r in E1))
    S = set(E1)
    # 2/3. search
    inE = notE = 0
    worst = 0
    bad = []
    n = 421
    while n <= bound:
        if n % L1 in S:
            inE += 1
        else:
            notE += 1
        s = solve(n, factor(n))
        if s is None:
            bad.append(n)
        else:
            worst = max(worst, 5 * s[0] - n)
        n += 420
    print(f"n = 1 mod 420, 421 <= n <= {bound}: {inE + notE} numbers; "
          f"{inE} with n mod L1 in E1, {notE} not in E1")
    print("unsolvable n found:", bad)
    print("largest 5x - n needed:", worst)
    # degenerate case n = 1 (excluded by n >= 2): 1/x+1/y+1/z <= 3 < 5
    print("n = 1 solvable?", solve(1, {}) is not None)
    # smallest members of the E1 classes >= 2, each checked explicitly
    for r in E1:
        m = r if r >= 2 else r + L1
        s = solve(m, factor(m))
        assert s is not None, m
    print("smallest n >= 2 in each of the 39 classes of E1: all solvable")


main()
