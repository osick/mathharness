"""Which residue classes are covered by the theorems mod_M_r of the Lean project?

Reads every `theorem mod_M_r` in lean/FiveOverN/*.lean, takes L = lcm of the moduli M, and
enumerates all residues s in [0, L): s is covered if s % M == r for one of the theorems.
Prints the two shares of PROBLEM.md and the uncovered residues, and asserts that the uncovered
residues are exactly the set EXPECTED stated in blueprint/coverage-count.md.

Usage: python3 code/coverage.py
"""
import glob
import re
from math import gcd

EXPECTED_L = 180180
# uncovered s are exactly: s = 1 (mod 1260) and s mod 143 in EXPECTED_143
EXPECTED_143 = [1, 5, 14, 27, 31, 53, 70, 83, 92, 105, 109, 122, 131, 135]


def main():
    classes = set()
    for path in sorted(glob.glob("lean/FiveOverN/*.lean")):
        for M, r in re.findall(r"^theorem mod_(\d+)_(\d+) ", open(path).read(), flags=re.M):
            classes.add((int(M), int(r)))
    L = 1
    for M, _ in classes:
        L = L * M // gcd(L, M)
    covered = bytearray(L)
    for M, r in classes:
        for s in range(r, L, M):
            covered[s] = 1
    rest = [s for s in range(L) if not covered[s]]
    units = [s for s in range(L) if gcd(s, L) == 1]
    rest_units = [s for s in units if not covered[s]]
    print("theorems:", len(classes))
    print("L =", L)
    print("covered classes mod L: %d of %d (%.6f)" % (L - len(rest), L, 1 - len(rest) / L))
    print("covered units mod L:   %d of %d (%.6f)"
          % (len(units) - len(rest_units), len(units), 1 - len(rest_units) / len(units)))
    print("uncovered residues mod L:", rest)
    print("uncovered residues mod 1260:", sorted(set(s % 1260 for s in rest)))
    print("uncovered residues mod 143:", sorted(set(s % 143 for s in rest)))
    expected = [s for s in range(L) if s % 1260 == 1 and s % 143 in EXPECTED_143]
    assert L == EXPECTED_L, L
    assert rest == expected, "the uncovered set is not the one stated"
    assert rest == rest_units
    print("OK: uncovered set is as stated (%d classes, all coprime to L)" % len(rest))


if __name__ == "__main__":
    main()
