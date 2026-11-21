"""Session 2: all L = 278460 * k for k in a range (any k, so other powers of 2, 3, 5, 7, 13, 17 and
new primes are all tried), sorted by uncovered share among the coprime classes.

usage: python3 explore3.py kmin kmax
"""
import sys
from multiprocessing import Pool
from explore import run

if __name__ == '__main__':
    kmin, kmax = int(sys.argv[1]), int(sys.argv[2])
    Ls = [278460 * k for k in range(kmin, kmax + 1)]
    res = []
    with Pool(15) as pool:
        for r in pool.imap_unordered(run, Ls):
            res.append(r)
            print(r[0] // 278460, r[0], r[1], r[3], r[4], '%.3e' % r[5], flush=True)
    print('--- sorted')
    for r in sorted(res, key=lambda r: r[5]):
        print(r[0] // 278460, r[0], r[1], r[3], r[4], '%.3e' % r[5])
