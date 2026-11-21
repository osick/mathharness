"""Session 5.  The 5-adic tree of the residues = 1 mod 5 that lie in NO {5}-anchored class of level <= 5^v,
for ALL seven families (result.md Statement 14):
  Ib   : ib_fast.level (parametrisation of Statement 14 (b));
  IIb, Ic : contained in Ib classes of the same level (Statement 14 (a)); IIc: none;
  IIa, Ia : the exhaustive loop of iia_level.py (session 3);
  Id   : the exhaustive loop of level5.py (m t <= 4P/5, (5mts - P) m2 = P (m + t)).

usage: python3 tree5.py vmax
"""
import sys
from math import gcd
from multiprocessing import Pool
import ib_fast


def iia(P):
    out = set()
    for Y in range(1, P + 1):
        for h in range(1, P // Y + 1):
            for a in range(1, P // (Y * h) + 1):
                D = 5 * Y * h * a - P
                if D < 1 or (5 * Y * (Y + h)) % D:
                    continue
                Mp = 5 * Y * (Y + h) // D
                if Mp % 5 == 0:
                    continue
                k = a * Mp - 1
                Z = h * k - Y
                if k < 1 or Z < 1:
                    continue
                M = P * Mp
                c = (-k) % M
                assert 5 * Y * Z == M and Y + Z == h * k and (c - 1) % Mp == 0
                if c != 1 and c % 5 == 1:
                    out.add(('IIa', c % P, Mp))
                if gcd(k, M) == 1:
                    c = (-pow(k, -1, M)) % M
                    assert (c - 1) % Mp == 0
                    if c != 1 and c % 5 == 1:
                        out.add(('Ia', c % P, Mp))
    return out


def idd_part(args):
    P, mlo, mhi, tlo, thi = args
    out = set()
    for m in range(mlo, mhi):
        for t in range(tlo, min(thi, 4 * P // (5 * m) + 1)):
            for s in range(P // (5 * m * t) + 1, (P * (m + t) + P) // (5 * m * t) + 1):
                G = 5 * m * t * s - P
                if G < 1 or (P * (m + t)) % G:
                    continue
                m2 = P * (m + t) // G
                if (m2 + m) % t:
                    continue
                B = (m2 + m) // t
                if B % 5 == 0 or (B + 1) % s:
                    continue
                A = (B + 1) // s
                if A % 5 == 0:
                    continue
                for X, h in {(m, m2), (m2, m)}:
                    if 5 * X * h != A * P or gcd(B, 5 * X) != 1:
                        continue
                    w0 = (-pow(5 * X * X, -1, B)) % B if B > 1 else 1
                    if w0 == 0:
                        w0 = B
                    M = 5 * X * h * B
                    c = (5 * w0 * X * h - B) % M
                    if (c - 1) % (A * B) == 0 and c % 5 == 1:
                        out.add(('Id', c % P, A * B))
    return out


if __name__ == '__main__':
    vmax = int(sys.argv[1])
    open_res = {1}
    with Pool(16) as pool:
        for v in range(2, vmax + 1):
            P = 5 ** v
            fam = {'Ib': {r for r, m, w, X, d in ib_fast.level(v, pool)}}
            jobs, lo, step = [], 1, 1
            while lo <= 4 * P // 5:
                hi = min(4 * P // 5 + 1, lo + step)
                if lo < 64:
                    tmax = 4 * P // (5 * lo) + 1
                    cuts = sorted({1 + (tmax * i) // 32 for i in range(33)} | {tmax + 1})
                    for i in range(len(cuts) - 1):
                        jobs.append((P, lo, lo + 1, cuts[i], cuts[i + 1]))
                    hi = lo + 1
                else:
                    jobs.append((P, lo, hi, 1, 10 ** 18))
                lo = hi
                step = max(1, lo // 4)
            idres = set()
            for part in pool.imap_unordered(idd_part, jobs, chunksize=1):
                idres |= part
            for name, r, Mp in iia(P) | idres:
                fam.setdefault(name, set()).add(r)
            lifts = {r + j * (P // 5) for r in open_res for j in range(5)}
            allr = set().union(*fam.values())
            hit = lifts & allr
            open_res = lifts - hit
            print('level %d (P = %d): residues = 1 mod 5 reached: %s; all families together %d of %d'
                  % (v, P, {n: len(s) for n, s in sorted(fam.items())}, len(allr), P // 5))
            print('   reached by IIa/Ia/Id but not by Ib:', sorted(allr - fam['Ib']))
            print('   lifts of the residues open so far: %d; reached at this level: %s; open: %d'
                  % (len(lifts), sorted(hit), len(open_res)))
            by = {}
            for r in sorted(open_res):
                by[r % 125] = by.get(r % 125, 0) + 1
            print('   open, by residue mod 125:', by, flush=True)
            if v <= 4:
                print('   open:', sorted(open_res))
