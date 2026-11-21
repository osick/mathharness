"""Session 5.  COMPLETE list of the {5}-anchored Ib classes of level P = 5^v through residues = 1 mod 5,
from the parametrisation of result.md Statement 14 (b):

  triples (w, al, be) of positive integers with  E := w*al*be - 5^(2v-3) >= 1,  E | 5^(v-2) (al+be),
  5E | w (al+be),  m := w (al+be) / (5E) prime to 5;   then X = 5^(v-2) (al+be) / E, d = 5 al m - 1,
  k = 5 be m - 1, the class is -d mod 5wX = 5^v m, and its residue mod 5^v is 1 - 5 al m.
  5E <= w(al+be) gives  be <= (5T + w al) / (w (5 al - 1)),  T = 5^(2v-3).

usage: python3 ib_fast.py vmax [dump]     (levels 2..vmax; prints the tree above the residues left at level 3;
                                           with "dump" the classes of the levels <= 5 are printed)
"""
import sys
from multiprocessing import Pool


def work(args):
    v, wlo, whi = args
    T = 5 ** (2 * v - 3)
    P = 5 ** v
    Q = 5 ** (v - 2)
    out = []
    for w in range(wlo, whi):
        al = 1
        while w * (5 * al * al - 2 * al) <= 5 * T:
            wa = w * al
            bmin = max(al, T // wa + 1)
            bmax = (5 * T + wa) // (w * (5 * al - 1))
            for be in range(bmin, bmax + 1):
                E = wa * be - T
                g = al + be
                if (Q * g) % E or (w * g) % (5 * E):
                    continue
                m = w * g // (5 * E)
                if m % 5 == 0:
                    continue
                X = Q * g // E
                for a_, b_ in {(al, be), (be, al)}:
                    d = 5 * a_ * m - 1
                    k = 5 * b_ * m - 1
                    assert d * k == 1 + 5 * w * X * X and 5 * w * X == P * m and (d + 1) % m == 0
                    out.append(((-d) % P, m, w, X, d))
            al += 1
    return out


def level(v, pool):
    T = 5 ** (2 * v - 3)
    wmax = 5 * T // 3 + 1
    jobs, lo, step = [], 1, 1
    while lo <= wmax:
        hi = min(wmax + 1, lo + step)
        jobs.append((v, lo, hi))
        lo = hi
        step = max(1, min(lo // 8, 200000))
    res = []
    for part in pool.imap_unordered(work, jobs, chunksize=1):
        res.extend(part)
    return res


if __name__ == '__main__':
    vmax = int(sys.argv[1])
    dump = len(sys.argv) > 2
    open_res = None
    with Pool(16) as pool:
        for v in range(2, vmax + 1):
            P = 5 ** v
            res = level(v, pool)
            reached = sorted({r for r, m, w, X, d in res})
            print('level %d (P = %d): %d classes of Ib through residues = 1 mod 5; %d of the %d residues = 1 mod 5 reached; '
                  'largest cofactor %d (bound 2P^2+2 = %d)'
                  % (v, P, len(res), len(reached), P // 5, max(m for r, m, w, X, d in res), 2 * P * P + 2), flush=True)
            if v <= 3:
                print('   reached:', reached)
            if dump and v <= 5:
                for row in sorted(res):
                    print('   class (r mod P, M\', w, X, d):', row)
            if v == 2:
                open_res = {1, 6, 21}
                assert reached == [11, 16]
            else:
                lifts = {r + j * (P // 5) for r in open_res for j in range(5)}
                hit = lifts & set(reached)
                open_res = lifts - hit
                by = {}
                for r in sorted(open_res):
                    by[r % 125] = by.get(r % 125, 0) + 1
                print('   tree: %d lifts of the residues open so far, %d reached at this level, %d stay open '
                      '(share of the residues = 1 mod 5: %.4f)' % (len(lifts), len(hit), len(open_res), len(open_res) / (P // 5)))
                print('   open, by residue mod 125:', by, flush=True)
                if v <= 5:
                    print('   reached lifts:', sorted(hit))
                    print('   open:', sorted(open_res))
