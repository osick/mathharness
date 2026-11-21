"""Session 6.  The 5-adic tree of tree5.py, faster, for higher levels (result.md Statements 14, 15, C8):
  Ib      : the native enumerator work/ibx (Lean executable, `cd work/ibx; lake build`), 16 slices; every
            triple it prints is re-checked here in exact arithmetic (membership in Ib, level, anchoring);
  IIa, Ia : the exhaustive loop of iia_level.py, in parallel;
  Id      : the loop of tree5.py with the bound of Statement 15: m = min(X, h) <= m2 = max(X, h) and
            m2 = Bt - m >= t - m, hence G = P(m+t)/m2 <= P(m+t)/max(m, t-m)   (flag --old: the loop of tree5.py);
  IIb, Ic : inside Ib classes of the same level (Statement 14 (a)); IIc: none.

usage: python3 tree5b.py vmax [--old] [--fast | --both]   (--fast: Ib by Statement 15 (b); --both: compare)
"""
import sys
import os
import subprocess
from math import gcd
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
IBX = os.path.join(HERE, 'ibx', '.lake', 'build', 'bin', 'ibx')
NSL = 16


def verify(v, w, al, be, m, r1=None, r2=None):
    """exact re-check of a triple of Statement 14 (b); returns its two classes (r, m, w, X, d)"""
    P, T, Q = 5 ** v, 5 ** (2 * v - 3), 5 ** (v - 2)
    E = w * al * be - T
    g = al + be
    assert al <= be and E >= 1 and (Q * g) % E == 0 and (w * g) % (5 * E) == 0 and m == w * g // (5 * E) and m % 5
    X = Q * g // E
    out = []
    for a_, b_, r in ((al, be, r1), (be, al, r2)):
        d = 5 * a_ * m - 1
        k = 5 * b_ * m - 1
        assert d * k == 1 + 5 * w * X * X and 5 * w * X == P * m and (d + 1) % m == 0
        assert r is None or (-d) % P == r
        out.append(((-d) % P, m, w, X, d))
    return out


def run_slices(cmd):
    procs = [subprocess.Popen(cmd(k), stdout=subprocess.PIPE, text=True) for k in range(NSL)]
    rows = []
    for p in procs:
        out, _ = p.communicate()
        assert p.returncode == 0
        for line in out.split('\n'):
            if line.strip():
                rows.append(tuple(map(int, line.split())))
    return rows


def ib_level(v):
    """slow complete enumeration (ibx): all (w, al), be in its interval"""
    res, seen = set(), set()
    for r1, r2, w, al, be, m in run_slices(lambda k: [IBX, str(v), str(k), str(NSL)]):
        assert (w, al, be) not in seen
        seen.add((w, al, be))
        res.update(verify(v, w, al, be, m, r1, r2))
    return res


def regionB_part(args):
    v, Wc, alo, ahi = args
    T, F = 5 ** (2 * v - 3), 5 ** (v - 2)
    Bc = T // (Wc - 2 * F)
    divs = {}
    out = []
    for al in range(alo, ahi):
        for be in range(al, Bc + 1):
            s = al + be
            ds = divs.get(s)
            if ds is None:
                s1, a = s, 0
                while s1 % 5 == 0:
                    s1 //= 5
                    a += 1
                base = [d for d in range(1, s1 + 1) if s1 % d == 0]
                ds = [d * 5 ** i for d in base for i in range(a + v - 1)]
                assert all((F * s) % d == 0 for d in ds)
                divs[s] = ds
            ab = al * be
            for E in ds:
                if (T + E) % ab:
                    continue
                w = (T + E) // ab
                if w * al < Wc or (w * s) % (5 * E):
                    continue
                m = w * s // (5 * E)
                if m % 5:
                    out.append((w, al, be, m))
    return out


def ib_level_fast(v, pool):
    """Statement 15 (b): region A (w al < Wc) by ibx2, region B (w al >= Wc, hence be <= T/(Wc - 2F)) here"""
    from math import isqrt
    T, F = 5 ** (2 * v - 3), 5 ** (v - 2)
    # WCDIV (environment, default 1) moves the border between the regions A and B: a partial cross-check
    Wc = max(isqrt(F * T) // int(os.environ.get('WCDIV', '1')), 2 * F + 1)
    Bc = T // (Wc - 2 * F)
    res, seen = set(), set()
    for r1, r2, w, al, be, m in run_slices(lambda k: [IBX + '2', str(v), str(k), str(NSL), str(Wc)]):
        assert (w, al, be) not in seen and w * al < Wc
        seen.add((w, al, be))
        res.update(verify(v, w, al, be, m, r1, r2))
    jobs = [(v, Wc, a, a + 1) for a in range(1, Bc + 1)]
    for part in pool.imap_unordered(regionB_part, jobs, chunksize=4):
        for w, al, be, m in part:
            assert (w, al, be) not in seen and w * al >= Wc
            seen.add((w, al, be))
            res.update(verify(v, w, al, be, m))
    return res


def iia_part(args):
    P, Ylo, Yhi, hstep, hoff = args
    out = set()
    for Y in range(Ylo, Yhi):
        for h in range(1 + hoff, P // Y + 1, hstep):
            for a in range(P // (5 * Y * h) + 1, P // (Y * h) + 1):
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
    P, mlo, mhi, old = args
    out = set()
    for m in range(mlo, mhi):
        for t in range(1, 4 * P // (5 * m) + 1):
            N = P * (m + t)
            shi = (N + P) // (5 * m * t)
            if not old:
                shi = min(shi, (N // max(m, t - m) + P) // (5 * m * t))
            for s in range(P // (5 * m * t) + 1, shi + 1):
                G = 5 * m * t * s - P
                if G < 1 or N % G:
                    continue
                m2 = N // G
                if not old and m2 < m:
                    continue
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
                        assert (1 + 5 * w0 * X * X) % B == 0
                        out.add(('Id', c % P, A * B))
    return out


if __name__ == '__main__':
    vmax = int(sys.argv[1])
    old = '--old' in sys.argv
    fast = '--fast' in sys.argv
    both = '--both' in sys.argv
    open_res = {1}
    with Pool(16) as pool:
        for v in range(2, vmax + 1):
            P = 5 ** v
            ib = ib_level_fast(v, pool) if (fast or both) else ib_level(v)
            if both:
                assert ib == ib_level(v)
                print('   (level %d: fast and slow Ib enumerations agree: %d classes)' % (v, len(ib)))
            fam = {'Ib': {r for r, m, w, X, d in ib}}
            jobs = []
            for Y in range(1, min(64, P) + 1):
                for off in range(8):
                    jobs.append((P, Y, Y + 1, 8, off))
            lo, step = 65, 8
            while lo <= P:
                hi = min(P + 1, lo + step)
                jobs.append((P, lo, hi, 1, 0))
                lo = hi
                step = max(8, lo // 4)
            other = set()
            for part in pool.imap_unordered(iia_part, jobs, chunksize=1):
                other |= part
            jobs, lo, step = [], 1, 1
            while lo <= 4 * P // 5:
                hi = min(4 * P // 5 + 1, lo + step)
                jobs.append((P, lo, hi, old))
                lo = hi
                step = max(1, lo // 8)
            for part in pool.imap_unordered(idd_part, jobs, chunksize=1):
                other |= part
            for name, r, Mp in other:
                fam.setdefault(name, set()).add(r)
            lifts = {r + j * (P // 5) for r in open_res for j in range(5)}
            allr = set().union(*fam.values())
            hit = lifts & allr
            open_res = lifts - hit
            print('level %d (P = %d): %d classes of Ib; residues = 1 mod 5 reached: %s; all families together %d of %d'
                  % (v, P, len(ib), {n: len(s) for n, s in sorted(fam.items())}, len(allr), P // 5))
            extra = sorted(allr - fam['Ib'])
            print('   reached by IIa/Ia/Id but not by Ib: %d %s' % (len(extra), extra if len(extra) <= 40 else ''))
            print('   lifts of the residues open so far: %d; reached at this level: %d %s; of these not by Ib: %d; open: %d'
                  % (len(lifts), len(hit), sorted(hit) if len(hit) <= 30 else '', len(hit - fam['Ib']), len(open_res)))
            by, hby = {}, {}
            for r in sorted(open_res):
                by[r % 125] = by.get(r % 125, 0) + 1
            for r in sorted(hit):
                hby[r % 125] = hby.get(r % 125, 0) + 1
            print('   open, by residue mod 125:', by)
            print('   reached lifts, by residue mod 125:', hby)
            print('   is the residue 6 / 21 mod P open:', 6 in open_res, 21 in open_res, flush=True)
