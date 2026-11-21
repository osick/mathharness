"""Session 6.  Check of result.md Statement 15 (a): the Id loop with the region m t s <= 4P/5 (m <= m2,
m2 >= t - m) gives the same set of {5}-anchored Id classes (residue mod P, cofactor) as the loop of session 5.
usage: python3 check_id15.py vmax"""
import sys
from multiprocessing import Pool
import tree5b

if __name__ == '__main__':
    vmax = int(sys.argv[1])
    with Pool(8) as pool:
        for v in range(2, vmax + 1):
            P = 5 ** v
            res = {}
            for old in (False, True):
                jobs, lo, step = [], 1, 1
                while lo <= 4 * P // 5:
                    hi = min(4 * P // 5 + 1, lo + step)
                    jobs.append((P, lo, hi, old))
                    lo = hi
                    step = max(1, lo // 8)
                out = set()
                for part in pool.imap_unordered(tree5b.idd_part, jobs, chunksize=1):
                    out |= part
                res[old] = out
            print('level %d: Id classes (residue, cofactor): new region %d, old region %d, equal: %s'
                  % (v, len(res[False]), len(res[True]), res[False] == res[True]), flush=True)
