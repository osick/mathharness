#!/usr/bin/env python3
"""Statement 16: {5}-anchored classes through an INTEGER point u (u = 1 mod 5, u >= 2) with a given cofactor m.

usage:  point_check.py div  NPRIME u [u ..]     all cofactors m dividing NPRIME
        point_check.py upto B      u [u ..]     all cofactors m <= B prime to 5
        point_check.py selftest [VMAX]           (default 4; 5 takes a few minutes)

For every cofactor m (prime to 5) and every level v with 2 <= v and 5^v <= 26 u^4 m^4 (this contains the
proved ranges of Statement 16 (a) for all four families) the script tests, in exact integer arithmetic,
the necessary conditions of Statement 16 (a):
  Ib : R | 1 + 5^e w' X'^2  or  R' | 1 + 5^e w' X'^2,  e in {2v-2, 2v-1}, w' X' = m
  IIa: R | Y + Z,   Y Z = 5^(v-1) m
  Ia : R' | X + Y,  X Y = 5^(v-1) m
  Id : c0 | m, c0 = -u mod 5^v, A = m / c0 prime to c0, A | c0 + 1, 5 X h = 5^v A, c0 | X + h, gcd(X, c0) = 1
with R = R_m(u), R' = R_m(u^-1) (the integers in [1, 5^v m) that are -u resp. -1/u mod 5^v and -1 mod m).
Every hit is printed.  No hit = no {5}-anchored class of any family through u with this cofactor.
"""
import sys
from math import gcd
from multiprocessing import Pool


def divisors(n):
    ds = [1]
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            ds = [d * p ** i for d in ds for i in range(e + 1)]
        p += 1
    if n > 1:
        ds = [d * q for d in ds for q in (1, n)]
    return sorted(ds)


def rm(u, P, m):
    """the integer R in [1, P*m) with R = -u (mod P), R = -1 (mod m); u in [1, P)"""
    if m == 1:
        return P - u
    s = ((u - 1) * pow(P, -1, m)) % m
    if s == 0:
        s = m
    R = P * s - u
    assert 1 <= R < P * m and (R + u) % P == 0 and (R + 1) % m == 0
    return R


def check_m(args):
    u, m = args
    hits = []
    bound = 26 * u ** 4 * m ** 4
    dm = divisors(m)
    v = 2
    while 5 ** v <= bound:
        P = 5 ** v
        if P > u:
            R = rm(u % P, P, m)
            R1 = rm(pow(u, -1, P), P, m)
            # Ib
            for e in (2 * v - 2, 2 * v - 1):
                Q = 5 ** e
                for w1 in dm:
                    X1 = m // w1
                    N = 1 + Q * w1 * X1 * X1
                    if N % R == 0:
                        hits.append(('Ib,d', v, m, e, w1, X1, R, N // R))
                    if N % R1 == 0:
                        hits.append(('Ib,k', v, m, e, w1, X1, N // R1, R1))
            # IIa, Ia
            for y in dm:
                z = m // y
                for a in range(v):
                    S = 5 ** a * y + 5 ** (v - 1 - a) * z
                    if S % R == 0:
                        hits.append(('IIa', v, m, 5 ** a * y, 5 ** (v - 1 - a) * z, R))
                    if S % R1 == 0:
                        hits.append(('Ia', v, m, 5 ** a * y, 5 ** (v - 1 - a) * z, R1))
            # Id
            for c0 in dm:
                if (c0 + u) % P:
                    continue
                A = m // c0
                if gcd(A, c0) != 1 or (c0 + 1) % A:
                    continue
                for x in divisors(A):
                    hh = A // x
                    for a in range(v):
                        X = 5 ** a * x
                        h = 5 ** (v - 1 - a) * hh
                        if (X + h) % c0 == 0 and gcd(X, c0) == 1:
                            hits.append(('Id', v, m, X, h, c0))
        v += 1
    return hits


def run(ms, us):
    for u in us:
        assert u >= 2 and u % 5 == 1
        with Pool(16) as pool:
            res = pool.map(check_m, [(u, m) for m in ms], chunksize=max(1, len(ms) // 400))
        hits = [h for r in res for h in r]
        vmax = 0
        while 5 ** (vmax + 1) <= 26 * u ** 4 * max(ms) ** 4:
            vmax += 1
        print('u = %d: %d cofactors (largest %d, levels up to 5^%d there): %d hits'
              % (u, len(ms), max(ms), vmax, len(hits)), flush=True)
        for h in sorted(hits, key=lambda t: (t[1], t[2])):
            print('   ', h, flush=True)


def selftest(VMAX=4):
    """brute force from the definitions: all {5}-anchored classes of Ib, IIa, Ia, Id of the levels 25, 125, 625
    with cofactor m <= MB through the integers u = 1 mod 5, u < 5^v; compare with check_m"""
    MB = 40
    ok = True
    allreached = {}
    for v in range(2, VMAX + 1):
        P = 5 ** v
        reached = {}
        for m in range(1, MB + 1):
            if m % 5 == 0:
                continue
            M = P * m
            s = set()
            # Ib: d k = 1 + 5 w X^2, 5 w X = M, class -d mod M
            for w in divisors(M // 5):
                X = (M // 5) // w
                N = 1 + 5 * w * X * X
                for d in divisors(N):
                    c = (-d) % M
                    if c % m == 1 % m and c % 5 == 1:
                        if w % 25:
                            s.add(('Ib', c % P))
                        else:
                            # i >= 2: the class lies in an Ib class of the lower level v0, same cofactor
                            i = 0
                            while w % 5 ** (i + 1) == 0:
                                i += 1
                            v0 = (2 * v - i + 1) // 2
                            assert 2 <= v0 < v
                            if ('Ib', c % 5 ** v0) not in allreached[v0][m]:
                                ok = False
                                print('LOWER LEVEL MISSING', v, m, w, X, d)
            # IIa: Y + Z = h k, class -k mod 5 Y Z ; Ia: n k = -1 mod 5 X Y
            for Y in divisors(M // 5):
                Z = (M // 5) // Y
                for k in divisors(Y + Z):
                    c = (-k) % M
                    if c % m == 1 % m and c % 5 == 1:
                        s.add(('IIa', c % P))
                    if gcd(k, M) == 1:
                        c = (-pow(k, -1, M)) % M
                        if c % m == 1 % m and c % 5 == 1:
                            s.add(('Ia', c % P))
            # Id: 5 X h c0 = M, c0 | 1 + 5 w0 X^2, class 5 w0 X h - c0
            for c0 in divisors(m):
                rest = (M // 5) // c0
                for X in divisors(rest):
                    h = rest // X
                    if gcd(c0, 5 * X) != 1:
                        continue
                    w0 = (-pow(5 * X * X, -1, c0)) % c0 if c0 > 1 else 0
                    c = (5 * w0 * X * h - c0) % M
                    if c % m == 1 % m and c % 5 == 1:
                        s.add(('Id', c % P))
            reached[m] = s
        allreached[v] = reached
        for u in range(6, P, 5):
            for m in range(1, MB + 1):
                if m % 5 == 0:
                    continue
                fams = set(f for (f, r) in reached[m] if r == u)
                got = set(h[0].split(',')[0] for h in check_m((u, m)) if h[1] == v)
                if fams != got:
                    ok = False
                    print('MISMATCH v=%d u=%d m=%d brute=%s script=%s' % (v, u, m, sorted(fams), sorted(got)))
        print('selftest level 5^%d, cofactors <= %d: %d (family, residue, cofactor) triples by brute force'
              % (v, MB, sum(len(s) for s in reached.values())), flush=True)
    print('SELFTEST', 'PASSED' if ok else 'FAILED')


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'selftest':
        selftest(int(sys.argv[2]) if len(sys.argv) > 2 else 4)
    elif mode == 'div':
        n = int(sys.argv[2])
        assert n % 5
        run(divisors(n), [int(a) for a in sys.argv[3:]])
    elif mode == 'upto':
        B = int(sys.argv[2])
        run([m for m in range(1, B + 1) if m % 5], [int(a) for a in sys.argv[3:]])
