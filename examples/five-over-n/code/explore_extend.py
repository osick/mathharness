"""Exploration (unchecked): which extra factor q makes the families cover most of 1 mod 420?

For each q, L = 420 q: the share of the coprime classes mod L inside 1 mod 420 that no family class
with modulus dividing L covers.  usage: python3 code/explore_extend.py q1 q2 ...
"""
import sys
from math import gcd
from families import classes, sieve

for arg in sys.argv[1:]:
    q = int(arg)
    L = 420 * q
    cov = sieve(L)
    cop = [r for r in range(1, L, 420) if gcd(r, L) == 1]
    unc = [r for r in cop if not cov[r]]
    allcop_unc = sum(1 for r in range(L) if gcd(r, L) == 1 and not cov[r])
    assert allcop_unc == len(unc)
    print(f"q = {q:6d}  L = {L:9d}  inside 1 mod 420: {len(unc):5d} of {len(cop):6d} coprime classes left"
          f"  ({len(unc) / len(cop):.4f})")
