"""Session 2: for several primes p, the residues mod p that are NOT 1-anchored with p || M, M <= Mmax
(see reach.py), and the largest cofactor M' that occurs.

usage: python3 reach_many.py Mmax p1 p2 ...
"""
import sys
from multiprocessing import Pool
from reach import main


def run(args):
    p, Mmax = args
    found = main(p, Mmax)
    res = sorted(r for v, r in found if v == 1)
    missing = [r for r in range(2, p) if r not in res]
    mx = max((m for (v, r), lst in found.items() if v == 1 for m, f, par in lst), default=0)
    # smallest cofactor that anchors each residue
    need = {r: min(m for m, f, par in found[(1, r)]) for r in res}
    return p, Mmax, missing, mx, max(need.values(), default=0)


if __name__ == '__main__':
    Mmax = int(sys.argv[1])
    ps = [int(a) for a in sys.argv[2:]]
    with Pool(15) as pool:
        for p, Mmax, missing, mx, need in pool.imap(run, [(p, Mmax) for p in ps]):
            print('p = %d, M <= %d: not anchored (besides 0, 1): %s; largest cofactor M\' seen: %d (bound %d); '
                  'cofactors <= %d suffice for the anchored ones' % (p, Mmax, missing, mx, Mmax // p, need), flush=True)
