"""Exploration (unchecked): how many coprime classes mod L do the four families leave, for several L?

usage: python3 code/explore_moduli.py L1 L2 ...
"""
import sys
from math import gcd
from families import classes, sieve, solution, is_solution

for arg in sys.argv[1:]:
    L = int(arg)
    fams = classes(L)
    # sanity: every family class really gives solutions (three members of each class)
    for m, c, fam in fams:
        for n in (c + m, c + 2 * m, c + 7 * m):
            assert is_solution(n, solution(fam, n)), (fam, n)
    cov = sieve(L, fams)
    cop = [r for r in range(L) if gcd(r, L) == 1]
    unc = [r for r in cop if not cov[r]]
    print(f"L = {L}: families {len(fams)}, coprime classes {len(cop)}, uncovered {len(unc)}"
          f" (share covered {1 - len(unc) / len(cop):.6f})")
    proj = sorted({r % 420 for r in unc}) if L % 420 == 0 else None
    print("   uncovered mod 420:", proj, " first:", unc[:12])
