"""Refutation attempt for the route (exploration, not a checked statement).

1. Every n in [2, N] is solvable (a solution of 5 x y z = n (y z + x z + x y) is found and verified).
2. The first K members n >= 2 of the residual class n = 1 (mod 278460) are solvable.
3. The CRT bookkeeping of the route: every residue c mod 278460 with c != 1 satisfies the hypothesis
   of one of the layer statements (classes-mod-5, small-prime-multiples, layer-36, layer-7,
   layer-13, layer-17).

Usage: python3 code/check_small.py [N] [K]
"""
import sys
from math import gcd


def divisors(m):
    ds = []
    i = 1
    while i * i <= m:
        if m % i == 0:
            ds.append(i)
            if i != m // i:
                ds.append(m // i)
        i += 1
    return ds


def solve(n, amax=2000):
    """Find positive (x, y, z) with 5/n = 1/x + 1/y + 1/z by the divisor-pair form."""
    a = (-n) % 5
    if a == 0:
        a = 5
    dn = divisors(n)
    while a <= amax:
        x = (n + a) // 5
        dx = divisors(x)
        m = n * x
        divs = sorted({u * v for u in dn for v in dx})
        by_res = {}
        for d in divs:
            by_res.setdefault(d % a, d)
        for res, d1 in by_res.items():
            d2 = by_res.get((-res) % a)
            if d2 is not None:
                s = (d1 + d2) // a
                y = (m // d1) * s
                z = (m // d2) * s
                assert 5 * x * y * z == n * (y * z + x * z + x * y)
                assert x > 0 and y > 0 and z > 0
                return (x, y, z)
        a += 5
    return None


def route_case(c):
    """Which statement of the route handles the residue c mod 278460 (c != 1)?"""
    if c % 5 != 1:
        return "classes-mod-5"
    if any(c % p == 0 for p in (2, 3, 7, 13, 17)):
        return "small-prime-multiples"
    if c % 36 != 1:
        return "layer-36"            # n = 1 mod 5, gcd(n, 6) = 1, n != 1 mod 36
    if c % 7 != 1:
        assert c % 10 == 1
        return "layer-7"             # n = 1 mod 10, n != 0, 1 mod 7
    if c % 13 != 1:
        assert c % 210 == 1
        return "layer-13"            # n = 1 mod 210, n != 0, 1 mod 13
    if c % 17 != 1:
        assert c % 8190 == 1
        return "layer-17"            # n = 1 mod 8190, n != 0, 1 mod 17
    return None


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    bad = [n for n in range(2, N + 1) if solve(n) is None]
    print(f"n in [2, {N}] without a solution found: {bad}")
    L = 278460
    res = []
    for k in range(1, K + 1):
        n = 1 + L * k
        sol = solve(n, amax=20000)
        res.append((n, sol))
        if sol is None:
            print(f"NO SOLUTION FOUND for n = {n}")
    print(f"first {K} members of 1 mod {L}: all solvable = {all(s is not None for _, s in res)}")
    print("examples:", res[:3])
    counts = {}
    for c in range(L):
        if c == 1:
            continue
        w = route_case(c)
        assert w is not None, c
        counts[w] = counts.get(w, 0) + 1
    print("route bookkeeping, residues mod 278460 other than 1:", counts, "total", sum(counts.values()))


if __name__ == "__main__":
    main()
