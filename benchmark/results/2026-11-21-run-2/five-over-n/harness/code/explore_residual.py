"""Exploration (unchecked): which classes over 1 mod 278460 do family classes with modulus | 278460*f reach?

Usage: python3 code/explore_residual.py [-q] f [f ...]

For each f it lists the classes x = 1 + 278460*j (j = 0..f-1) modulo 278460*f, and says which are contained
in a valid family class (code/famlib.py) with modulus dividing 278460*f.  With -q only the counts are printed.
"""
import sys
import time
from math import gcd

from famlib import family_table

M0 = 278460


def explore(f, quiet=False):
    M = M0 * f
    t0 = time.time()
    table = family_table(M, base=M0)
    by_mod = {}
    for (W, rho) in table:
        by_mod.setdefault(W, set()).add(rho)
    mods = sorted(by_mod)
    xs = [1 + M0 * j for j in range(f)]
    cov = {}
    for x in xs:
        for W in mods:
            if (x % W) in by_mod[W]:
                cov[x] = (W, x % W, table[(W, x % W)][3])
                break
    units = [x for x in xs if gcd(x, f) == 1]
    cu = [x for x in units if x in cov]
    unc = [x for x in units if x not in cov]
    print("f = %d: %d valid family classes compatible with 1 mod %d; unit classes over 1: %d, covered %d, "
          "left %d (%.3f)  [%.1fs]" % (f, len(table), M0, len(units), len(cu), len(unc),
                                       len(unc) / len(units), time.time() - t0), flush=True)
    if not quiet:
        print("  uncovered x mod f:", sorted(x % f for x in unc))
        for x in cu:
            print("    x = %d (mod f: %d): class %d mod %d, family %s" % (x, x % f, cov[x][1], cov[x][0], cov[x][2]))
    return unc


if __name__ == "__main__":
    args = sys.argv[1:]
    quiet = "-q" in args
    for a in args:
        if a != "-q":
            explore(int(a), quiet)
