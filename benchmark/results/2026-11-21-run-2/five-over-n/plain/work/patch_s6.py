"""Session 6: one-off patch that added the fast Ib enumeration (Statement 15 (b)) to tree5b.py.  Already applied."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tree5b.py')
s = open(p).read()
assert 'ib_level_fast' not in s
old_start = s.index('def ib_level(v):')
old_end = s.index('def iia_part(args):')
new = '''def verify(v, w, al, be, m, r1=None, r2=None):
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
        for line in out.split('\\n'):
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
    Wc = max(isqrt(F * T), 2 * F + 1)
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


'''
s = s[:old_start] + new + s[old_end:]
a = """    old = '--old' in sys.argv
"""
assert a in s
s = s.replace(a, a + """    fast = '--fast' in sys.argv
    both = '--both' in sys.argv
""")
a = """            ib = ib_level(v)
"""
assert a in s
s = s.replace(a, """            ib = ib_level_fast(v, pool) if (fast or both) else ib_level(v)
            if both:
                assert ib == ib_level(v)
                print('   (level %d: fast and slow Ib enumerations agree: %d classes)' % (v, len(ib)))
""")
s = s.replace("usage: python3 tree5b.py vmax [--old]",
              "usage: python3 tree5b.py vmax [--old] [--fast | --both]   (--fast: Ib by Statement 15 (b); --both: compare)")
open(p, 'w').write(s)
print('patched')
