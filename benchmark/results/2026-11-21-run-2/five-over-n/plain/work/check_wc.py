"""Session 6.  Partial cross-check of the fast Ib enumeration (result.md Statement 15 (b)): the same level with
another border Wc between the regions A (native program ibx2) and B (Python).
usage: WCDIV=3 python3 check_wc.py v      prints the number of classes and of residues reached, and a hash"""
import sys
import hashlib
from multiprocessing import Pool
import tree5b

if __name__ == '__main__':
    v = int(sys.argv[1])
    import os
    os.environ['WCDIV'] = sys.argv[2] if len(sys.argv) > 2 else '1'
    print('WCDIV =', os.environ['WCDIV'], end=': ')
    with Pool(16) as pool:
        ib = tree5b.ib_level_fast(v, pool)
    res = sorted({r for r, m, w, X, d in ib})
    h = hashlib.sha256(repr(sorted(ib)).encode()).hexdigest()[:16]
    print('level %d: %d Ib classes, %d residues reached, sha256 of the sorted class list: %s' % (v, len(ib), len(res), h))
