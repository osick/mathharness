"""For several L (run in parallel), report which coprime residues stay uncovered by the
families of gen.py, and the uncovered share among residues coprime to L.

usage: python3 explore.py L1 L2 ...
"""
import sys
from math import gcd
from multiprocessing import Pool
from gen import families, coverage, prime_factors


def run(L):
    fams = families(L)
    cov = coverage(L, fams)
    unc = [i for i in range(1, L, 5) if not cov[i] and gcd(i, L) == 1]
    phi = L
    for p in prime_factors(L):
        phi = phi // p * (p - 1)
    return (L, prime_factors(L), len(fams), len(unc), phi, len(unc) / phi, unc[:12])


if __name__ == '__main__':
    Ls = [int(a) for a in sys.argv[1:]]
    with Pool(min(14, len(Ls))) as pool:
        for res in pool.imap_unordered(run, Ls):
            print(*res, flush=True)
