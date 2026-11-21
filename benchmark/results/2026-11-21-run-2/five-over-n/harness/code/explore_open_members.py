"""Exploration (unchecked by Lean): try to refute the open conjecture on its smallest members.

Usage: python3 code/explore_open_members.py [COUNT] [BOUND]

The open conjecture says that every n >= 2 that is 1 modulo 278460 and lies in one of 35 classes modulo
54625 is solvable.  For each of the 35 classes modulo L = 278460 * 437 * 25 this script takes the first
COUNT members n >= 2 (default 20) and searches a solution of type one or type two with c2*q (type one) or
c1*c2 (type two) at most BOUND (default 20000).  Every solution found is checked exactly:
5xyz = n(yz + xz + xy) with positive x, y, z.  It prints the members without a solution in the box (none
means: no counterexample among them) and the largest product that was needed.
"""
import sys
from math import gcd

M0 = 278460
L = M0 * 437 * 25
OPEN = {(1, 1): (1, 6, 21, 26, 51, 76, 101), (1, 2): (1, 21, 26, 76), (1, 7): (1, 26, 51, 76, 101),
        (1, 10): (1, 6, 51, 101), (1, 11): (1, 26, 51, 76, 101), (4, 1): (1, 21, 26, 76, 101),
        (4, 2): (1, 21, 26, 76), (6, 1): (21,)}


def divisor_table(B):
    ds = [[] for _ in range(B + 1)]
    for d in range(1, B + 1):
        for m in range(d, B + 1, d):
            ds[m].append(d)
    return ds


def check(n, x, y, z):
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


def solve(n, B, ds):
    """(P, type, x, y, z) with the smallest product P <= B, or None."""
    for P in range(1, B + 1):
        W = 5 * P
        if gcd(n, W) != 1:
            continue
        u0 = (-n) % W
        t0 = (-pow(n, -1, W)) % W
        for c in ds[P]:
            q = P // c
            w = 5 * c * c * q + 1
            for u in ((u0,) if w % u0 == 0 else ()) + ((w // t0,) if w % t0 == 0 else ()):
                t = w // u
                if (n + u) % W:
                    continue
                c1 = (n + u) // W
                s = c1 * t - c
                if s > 0:
                    x, y, z = c1 * c * q, s * n * c * q, s * c1 * q
                    if check(n, x, y, z):
                        return (P, 1, x, y, z)
            if (c + q) % u0 == 0:          # type two with c1 = c, c2 = q
                s = (c + q) // u0
                qq = (n + u0) // W
                x, y, z = c * q * qq, s * n * q * qq, s * n * c * qq
                if qq > 0 and check(n, x, y, z):
                    return (P, 2, x, y, z)
    return None


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    B = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    ds = divisor_table(B)
    worst = (0, None)
    missing = []
    total = 0
    top = 0
    for (a, b), rs in OPEN.items():
        for r in rs:
            x0 = next(v for v in range(1, L, M0) if v % 23 == a and v % 19 == b and v % 125 == r)
            members = [x0 + L * j for j in range(count + 1) if x0 + L * j >= 2][:count]
            for n in members:
                total += 1
                top = max(top, n)
                sol = solve(n, B, ds)
                if sol is None:
                    missing.append(n)
                elif sol[0] > worst[0]:
                    worst = (sol[0], n)
    print("classes: 35, members tested: %d, largest n: %d" % (total, top))
    print("members without a solution in the box (product <= %d): %s" % (B, missing))
    print("largest product needed: %d (for n = %s)" % worst)


if __name__ == "__main__":
    main()
