"""Explore L = base * (product of a subset of primes) <= bound; print sorted by uncovered share.

usage: python3 explore2.py base bound p1 p2 ...
"""
import sys
from itertools import combinations
from multiprocessing import Pool
from explore import run

if __name__ == '__main__':
    base = int(sys.argv[1])
    bound = int(sys.argv[2])
    ps = [int(a) for a in sys.argv[3:]]
    Ls = set()
    for k in range(0, len(ps) + 1):
        for c in combinations(ps, k):
            L = base
            for p in c:
                L *= p
            if L <= bound:
                Ls.add(L)
    Ls = sorted(Ls)
    print(len(Ls), 'candidates', flush=True)
    res = []
    with Pool(15) as pool:
        for r in pool.imap_unordered(run, Ls):
            res.append(r)
            print(r[0], r[1], r[3], r[4], '%.3e' % r[5], flush=True)
    print('--- sorted')
    for r in sorted(res, key=lambda r: r[5])[:25]:
        print(r[0], r[1], r[3], r[4], '%.3e' % r[5])
