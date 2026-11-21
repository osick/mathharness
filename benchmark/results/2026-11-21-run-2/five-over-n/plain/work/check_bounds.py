"""Session 2: numerical sanity check of result.md Statement 9 (cofactor bounds for anchored classes of the
families IIc, IIa, Ia, Ib) against the enumeration of reach.py, for P = p^v.

usage: python3 check_bounds.py Mmax p1 p2 ...
"""
import sys
from multiprocessing import Pool
from reach import main


def run(args):
    p, Mmax = args
    found = main(p, Mmax)
    worst = {}
    for (v, r), lst in found.items():
        P = p ** v
        for m, fam, par in lst:
            if fam == 'IIc':
                w, Y, h = par
                assert (Y + h) % m == 0, (p, v, fam, par, m)
                bound = (2 * P + 2) ** 2 / 5 + 1
            elif fam in ('IIa', 'Ia'):
                if p == 5:
                    continue
                bound = 1.25 * P * P + 2.5 * P
            elif fam == 'Ib':
                bound = 2 * P * P + 2
            else:
                continue
            assert m <= bound, (p, v, fam, par, m, bound)
            key = (v, fam)
            if key not in worst or m / bound > worst[key][0]:
                worst[key] = (m / bound, m, bound, par)
    return p, Mmax, worst


if __name__ == '__main__':
    Mmax = int(sys.argv[1])
    ps = [int(a) for a in sys.argv[2:]]
    with Pool(15) as pool:
        for p, Mmax, worst in pool.imap(run, [(p, Mmax) for p in ps]):
            print('p = %d (moduli <= %d): all bounds hold.  largest cofactor / bound per (level, family):' % (p, Mmax))
            for key in sorted(worst):
                ratio, m, bound, par = worst[key]
                print('    level %d, %s: M\' = %d, bound %.1f, parameters %s' % (key[0], key[1], m, bound, par))
