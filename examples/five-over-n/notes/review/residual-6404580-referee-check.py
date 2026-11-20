#!/usr/bin/env python3
"""Referee scratch for residual-6404580 (not part of the blueprint).

1. Arithmetic of the reduction: the six residues mod 32022900 lie over the three
   residues mod 6404580, 32022900 = 5 * 6404580, and the case split is exhaustive.
2. Attempt to refute: search for 5/n = 1/x + 1/y + 1/z for the first members of the
   three classes (n >= 2), with exact integers, and verify each solution found.
"""
import sys
from math import gcd


def factorint(m):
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


def divisors_of_square(fac):
    ds = [1]
    for p, e in fac.items():
        ds = [d * p ** i for d in ds for i in range(2 * e + 1)]
    return ds


def solve(n, xspan=4000):
    """Return (x, y, z) with 5xyz = n(yz+xz+xy), or None if none with x in the span."""
    facn = factorint(n)
    x0 = n // 5 + 1
    for x in range(x0, min(x0 + xspan, 3 * n // 5 + 1)):
        a = 5 * x - n
        b = n * x
        g = gcd(a, b)
        a //= g
        b //= g
        fac = dict(facn)
        for p, e in factorint(x).items():
            fac[p] = fac.get(p, 0) + e
        for p, e in factorint(g).items():
            fac[p] -= e
        fac = {p: e for p, e in fac.items() if e > 0}
        for d in divisors_of_square(fac):
            if (d + b) % a == 0:
                y = (d + b) // a
                e2 = b * b // d
                if (e2 + b) % a == 0:
                    z = (e2 + b) // a
                    return x, y, z
    return None


def main():
    M, L = 6404580, 32022900
    three = [1, 5012281, 5569201]
    six = [1, 5569201, 6404581, 24226021, 25618321, 31187521]
    assert L == 5 * M
    assert all(r % M in three for r in six), "six residues do not lie over the three"
    over = sorted(b + M * v for b in three for v in range(5))
    assert len(over) == 15 and set(six) <= set(over)
    print("six residues mod", L, "reduce mod", M, "to", [r % M for r in six])
    print("residues over the three classes not among the six:", [r for r in over if r not in six])

    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    ns = sorted(q * M + r for q in range(limit) for r in three if q * M + r >= 2)[:limit]
    bad = []
    for n in ns:
        s = solve(n)
        if s is None:
            bad.append(n)
            print(n, "NO SOLUTION FOUND in span", flush=True)
            continue
        x, y, z = s
        assert x > 0 and y > 0 and z > 0
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
        print(n, "rho =", n % L, "in six" if n % L in six else "covered", "x,y,z =", s, flush=True)
    print("tested", len(ns), "members; without solution in span:", bad)


if __name__ == "__main__":
    main()
