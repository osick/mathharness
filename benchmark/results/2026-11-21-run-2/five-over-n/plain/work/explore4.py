"""Session 4: number of open coprime classes for L = 278460 * k, one k per process.

usage: python3 explore4.py k1 k2 ...     (prints one line per k, in order of completion)
"""
import sys
import time
from math import gcd
from multiprocessing import Pool

import gen

L0 = 278460


def phi(n):
    r, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            r -= r // p
        p += 1
    if m > 1:
        r -= r // m
    return r


def run(k):
    t = time.time()
    L = L0 * k
    fams = gen.families(L)
    cov = gen.coverage(L, fams)
    # only the classes = 1 mod L0 can be open (all others are covered modulo L0)
    unc = [i for i in range(1, L, L0) if gcd(i, L) == 1 and not cov[i]]
    ph = phi(L)
    return (k, L, ph, len(unc), len(unc) / ph, len(fams), time.time() - t, unc[:40])


if __name__ == '__main__':
    ks = [int(a) for a in sys.argv[1:]]
    with Pool(min(len(ks), 12)) as pool:
        for k, L, ph, n, share, nf, dt, unc in pool.imap_unordered(run, ks):
            print(f'k={k} L={L} phi={ph} open={n} share={share:.3e} families={nf} time={dt:.0f}s {unc}', flush=True)
