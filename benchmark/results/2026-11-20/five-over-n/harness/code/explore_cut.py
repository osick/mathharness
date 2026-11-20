"""Exploration (unchecked): what a multiplier j buys inside the classes left modulo L.

For every j given, the script counts, among the residues n mod L*j that lie over one of the bases mod L and
are coprime to L*j, those that lie in no class of the seven kinds (code/cutlib.py) with modulus dividing
L*j.  j need not be prime nor coprime to L.

usage: python3 code/explore_cut.py L base1,base2,... j1 j2 ...        (-v: list the residues left)
"""
import sys
import time
from math import log
from cutlib import factor, left_over

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "-v"]
    L = int(args[0])
    bases = [int(x) for x in args[1].split(",")]
    for arg in args[2:]:
        j = int(arg)
        t0 = time.time()
        total, left = left_over(L, bases, j)
        # the share of the coprime classes left is multiplied by len(left) * phi(L) / (len(bases) * phi(L j))
        phi_ratio = j
        for p in factor(j):
            if L % p:
                phi_ratio = phi_ratio // p * (p - 1)
        factor_ = len(left) / (len(bases) * phi_ratio)
        rate = (-log(factor_) / log(j)) if left else float("inf")
        print(f"j = {j}: left {len(left)} of {total}; share left times {factor_:.4f}; "
              f"gain per log j {rate:.3f} [{time.time() - t0:.1f}s]", flush=True)
        if "-v" in sys.argv:
            print("   ", sorted(left))
