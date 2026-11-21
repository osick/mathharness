"""Exploration (unchecked): the family classes that contain one given class.

Usage: python3 code/explore_point.py m1:r1 m2:r2 ...

The class is n = 1 mod 278460 together with n = r_i mod m_i for the given pairs (prime powers m_i; for a
prime that divides 278460 the pair replaces the condition modulo that prime's power in 278460, and r_i must
be 1 modulo that power).  All valid family classes (code/solver.py) with modulus dividing the least common
multiple are listed, with the part of the modulus on which the class is not 1.
"""
import sys
import time
from math import gcd

from solver import find_all
from famlib import factorize

M0 = 278460


def crt(x, M, r, m):
    """The class modulo lcm(M, m) that is x mod M and r mod m (m a prime power)."""
    g = gcd(M, m)
    assert (x - r) % g == 0, "incompatible: %d mod %d" % (r, m)
    L = M // g * m
    step = M
    y = x
    for _ in range(m // g):
        if y % m == r % m:
            return y % L, L
        y += step
    raise ValueError


def main():
    x, M = 1, M0
    for arg in sys.argv[1:]:
        m, r = (int(v) for v in arg.split(":"))
        x, M = crt(x, M, r, m)
    t0 = time.time()
    found = find_all(M, x)
    print("class %d mod %d: %d family classes  [%.1fs]" % (x, M, len(found), time.time() - t0))
    for (W, rho), (c, typ, P, tag) in sorted(found.items()):
        sup = []
        for p, e in sorted(factorize(W).items()):
            if rho % (p ** e) != 1:
                sup.append("%d mod %d" % (rho % p ** e, p ** e))
        print("  W = %d = %s  not 1 at: %s  type %d %s %s" % (
            W, "*".join("%d^%d" % pe if pe[1] > 1 else str(pe[0]) for pe in sorted(factorize(W).items())),
            ", ".join(sup), typ, tag, P))


if __name__ == "__main__":
    main()
