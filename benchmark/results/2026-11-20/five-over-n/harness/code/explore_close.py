"""Exploration (unchecked): can a leftover class r mod L be covered completely with an auxiliary multiplier j?

For each base r and each j in the range: the residues i mod j (all of them, not only the coprime ones) such
that the class of r + L*v (v mod j, n = i mod j) lies in no class of the seven kinds with modulus dividing L*j
and n is not a multiple of a prime factor of j.

usage: python3 code/explore_close.py L base1,base2,... jmin jmax
"""
import sys
from math import gcd
from cutlib import kinds

L = int(sys.argv[1])
bases = [int(x) for x in sys.argv[2].split(",")]
jmin, jmax = int(sys.argv[3]), int(sys.argv[4])
for j in range(jmin, jmax + 1):
    LL = L * j
    mods = {}
    for M, r, fam in kinds(LL):
        mods.setdefault(M, set()).add(r)
    mods = sorted(mods.items())
    out = []
    for base in bases:
        left = []
        for v in range(j):
            n = base + L * v
            if gcd(n, j) != 1:
                continue
            if not any(n % M in rs for M, rs in mods):
                left.append(n % j)
        out.append(f"{base}:{sorted(left)}")
    print(f"j = {j}: " + "  ".join(out), flush=True)
