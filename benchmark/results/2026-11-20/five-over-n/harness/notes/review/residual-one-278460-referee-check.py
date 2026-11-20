#!/usr/bin/env python3
"""Referee scratch check for residual-one-278460 (independent of code/).

1. Residue arithmetic behind the case split.
2. Search for a counterexample among the first K members n >= 2 of the class
   1 mod 278460: for each n, look for x, y, z > 0 with
   5xyz = n(yz + xz + xy), and verify the triple found against that equation.
3. The dependency graph of the blueprint: no cycle through this statement.
"""
import os
import re
import sys
from math import gcd

M = 278460
L = 6404580
RES = (1, 5012281, 5569201)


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


def divisors_of_square(fac):
    divs = [1]
    for p, e in fac.items():
        divs = [d * p ** k for d in divs for k in range(2 * e + 1)]
    return divs


def solve(n, mmax=400):
    """x = (n + m)/5; then 5/n - 1/x = m/(n x), and 1/y + 1/z = m/N with
    N = n x is solved by (m y - N)(m z - N) = N^2."""
    for m in range(1, mmax + 1):
        if (n + m) % 5:
            continue
        x = (n + m) // 5
        N = n * x
        fac = factor(n)
        for p, e in factor(x).items():
            fac[p] = fac.get(p, 0) + e
        for d in divisors_of_square(fac):
            if (d + N) % m == 0 and (N * N // d + N) % m == 0:
                y = (d + N) // m
                z = (N * N // d + N) // m
                return x, y, z, m
    return None


def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 300

    # 1. arithmetic
    assert M == 2 ** 2 * 3 ** 2 * 5 * 7 * 13 * 17
    assert L == M * 23 and gcd(M, 23) == 1
    sub = sorted(r for r in range(1, L, M))          # residues mod L that are 1 mod M
    assert len(sub) == 23
    assert all(r in sub for r in RES)
    assert sorted(r % 23 for r in RES) == [1, 4, 6]
    # exhaustiveness of the split is a tautology; what matters is that both
    # cases are within the hypotheses of the statements used (n >= 2 only).
    print("arithmetic ok: 3 of the 23 subclasses mod", L, "are the residual ones;",
          "residues mod 23:", [r % 23 for r in RES])

    # 2. counterexample search
    bad = []
    maxm = 0
    cnt = {"cover": 0, "residual": 0}
    for k in range(1, K + 1):
        n = M * k + 1
        s = solve(n)
        if s is None:
            bad.append(n)
            continue
        x, y, z, m = s
        assert x > 0 and y > 0 and z > 0
        assert 5 * x * y * z == n * (y * z + x * z + x * y), n
        maxm = max(maxm, m)
        cnt["residual" if n % L in RES else "cover"] += 1
    print("checked n = %d*k + 1 for k = 1..%d (up to %d)" % (M, K, M * K + 1))
    print("solved:", cnt, "largest m used:", maxm)
    print("no solution found with the restricted search for:", bad)

    # n = 1 (excluded by n >= 2) really is not solvable: 1/x+1/y+1/z <= 3 < 5.
    assert not any(5 * x * y * z == (y * z + x * z + x * y)
                   for x in range(1, 40) for y in range(1, 40) for z in range(1, 40))
    print("n = 1: no solution with x, y, z < 40 (and none at all, since the sum is <= 3)")

    # 3. dependency graph
    bp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "blueprint")
    uses = {}
    for fn in os.listdir(bp):
        if not fn.endswith(".md"):
            continue
        txt = open(os.path.join(bp, fn)).read()
        mo = re.search(r"^uses:\s*\[(.*?)\]", txt, re.M)
        uses[fn[:-3]] = [u.strip() for u in mo.group(1).split(",") if u.strip()] if mo else []
    seen = set()
    stack = ["residual-one-278460"]
    first = True
    while stack:
        s = stack.pop()
        for u in uses.get(s, []):
            if u == "residual-one-278460":
                print("CYCLE through", s)
            if u not in seen:
                seen.add(u)
                stack.append(u)
    print("transitive uses of residual-one-278460:", sorted(seen))
    print("cycle-free:", "residual-one-278460" not in seen)


if __name__ == "__main__":
    main()
