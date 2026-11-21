"""The two shares of PROBLEM.md, computed from the names of the Lean theorems `mod_M_r`.

Usage: python3 code/score.py

It reads lean/FiveOverN/*.lean, collects every `theorem mod_M_r`, and with L the least common multiple
of the moduli prints the share of the classes modulo L that lie in a class with a theorem, and the same
among the classes coprime to L.  It only reads names: whether the theorems hold is Lean's business
(`lake build`), not this script's.
"""
import glob
import re
from math import gcd


def main():
    classes = set()
    for path in sorted(glob.glob("lean/FiveOverN/*.lean")):
        with open(path) as f:
            for m in re.finditer(r"^theorem mod_(\d+)_(\d+) ", f.read(), re.M):
                classes.add((int(m.group(1)), int(m.group(2))))
    L = 1
    for M, _ in classes:
        L = L * M // gcd(L, M)
    covered = bytearray(L)
    for M, r in classes:
        for x in range(r % M, L, M):
            covered[x] = 1
    units = [x for x in range(L) if gcd(x, L) == 1]
    cov_all = sum(covered)
    cov_units = sum(covered[x] for x in units)
    print("theorems mod_M_r:", len(classes), " L =", L)
    print("classes covered: %d of %d" % (cov_all, L))
    print("classes coprime to L covered: %d of %d" % (cov_units, len(units)))
    print("not covered:", [x for x in range(L) if not covered[x]][:50])


if __name__ == "__main__":
    main()
