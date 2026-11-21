#!/usr/bin/env python3
"""Statement 17: classes of Statement 4 with modulus 5^v m (m prime to 5) that contain the integers
n = u (mod 5^v), n = rho (mod m), for an INTEGER u = 1 (mod 5), u >= 1, and a residue rho PRIME TO m
(Statement 16 is the case rho = 1).

usage:  point_rho.py open                  the six open classes, cofactors m | 1280916 = L5/25
        point_rho.py big G U               residue G mod 23, point U, cofactors m | 46581791256
        point_rho.py selftest [VMAX] [MB]  compare with brute force (default VMAX 3, MB 48)

check_m(u, m, rho) tests, for v = 0 and for every v >= 1 with 5^v <= B(u, m)
(B = the largest of the level bounds of Statement 17 (a)), in exact integer arithmetic:
  IIc: v = 0 only: m = 5 w Y h - 1, -5 w Y^2 = rho (mod m)
  Ib : (25 does not divide w)  R | 1 + 5^e w' X'^2  or  R' | (the same), e = 2v-1-i, i in {0,1}, i <= v-1, w' X' = m
  IIa: R | Y + Z,  Y Z = 5^(v-1) m          Ia: R' | X + Y,  X Y = 5^(v-1) m
  Id : c0 | m, 5^v | c0 + u, X h = 5^(v-1) m / c0, gcd(X, c0) = 1, w0 = -1/(5 X^2) mod c0, class 5 w0 X h - c0
  IIb: k | m,  5^v | k + u,  w Y = 5^(v-1) m / k, class -k - 5 w Y^2
  Ic : c0 | m, 5^v | c0 + u, w h = 5^(v-1) m / c0 prime to c0, X0 = rho / (5 w h) mod c0, c0 | 1 + 5 w X0^2,
       class 5 w h X0 - c0
with R, R' the integers in [1, 5^v m) that are -u resp. -1/u mod 5^v and -rho resp. -1/rho mod m.
Every hit is a class through the point; no hit = no class of any family (Ib with 25 | w lies in a class
of a lower level with the same cofactor and residue).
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


def crt(a, P, b, m):
    """the integer R in [0, P*m) with R = a (mod P), R = b (mod m); gcd(P, m) = 1"""
    a %= P
    if m == 1:
        return a
    t = ((b - a) * pow(P, -1, m)) % m
    R = a + P * t
    assert 0 <= R < P * m and (R - a) % P == 0 and (R - b) % m == 0
    return R


def level_bound(u, m):
    return max(u * (25 * u * u + 1) * m * m + 1, max(m * m + 1, u * (m + 1)) ** 2, (u * u * m * m + 1) ** 2, m + u)


def check_m(args):
    u, m, rho = args[:3]
    vcap = args[3] if len(args) > 3 else None
    assert u >= 1 and u % 5 == 1 and m % 5 != 0 and gcd(rho, m) == 1
    r = rho % m
    hits = []
    dm = divisors(m)
    # level 0: only IIc has a modulus prime to 5
    if m > 1 and (m + 1) % 5 == 0:
        q = (m + 1) // 5
        for w in divisors(q):
            for Y in divisors(q // w):
                if (-5 * w * Y * Y - r) % m == 0:
                    hits.append(('IIc', 0, m, w, Y, q // (w * Y)))
    B = level_bound(u, m)
    v = 1
    while 5 ** v <= B and (vcap is None or v <= vcap):
        P = 5 ** v
        uv = u % P
        M = P * m
        R = crt(-uv, P, -r, m)
        R1 = crt(-pow(uv, -1, P), P, -pow(r, -1, m) if m > 1 else 0, m)
        assert 1 <= R < M and 1 <= R1 < M
        # Ib with 25 not dividing w
        for i in (0, 1):
            if i > v - 1:
                continue
            e = 2 * v - 1 - i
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
        # Id, IIb, Ic: the constant c0 (resp. k) divides m and is -u mod 5^v
        for c0 in dm:
            if (c0 + u) % P:
                continue
            rest = 5 ** (v - 1) * (m // c0)
            for a in divisors(rest):
                b = rest // a
                # Id: X = a, h = b
                if gcd(a, c0) == 1:
                    w0 = (-pow(5 * a * a, -1, c0)) % c0 if c0 > 1 else 0
                    c = (5 * w0 * a * b - c0) % M
                    if c % m == r and c % P == uv:
                        hits.append(('Id', v, m, a, b, c0, w0))
                # IIb: w = a, Y = b, k = c0
                c = (-c0 - 5 * a * b * b) % M
                if c % m == r and c % P == uv:
                    hits.append(('IIb', v, m, a, b, c0))
                # Ic: w = a, h = b
                if gcd(a * b, c0) == 1:
                    X0 = (r * pow(5 * a * b, -1, c0)) % c0 if c0 > 1 else 0
                    if (1 + 5 * a * X0 * X0) % c0 == 0:
                        c = (5 * a * b * X0 - c0) % M
                        if c % m == r and c % P == uv:
                            hits.append(('Ic', v, m, a, b, c0, X0))
        v += 1
    return hits


def run(NP, g, u, label):
    """cofactors m | NP (NP divisible by 23), rho = g mod 23 and 1 mod NP/23"""
    assert NP % 23 == 0 and (NP // 23) % 23 != 0 and NP % 5 != 0
    rho = crt(g, 23, 1, NP // 23)
    ms = divisors(NP)
    with Pool(16) as pool:
        res = pool.map(check_m, [(u, m, rho % m) for m in ms], chunksize=max(1, len(ms) // 400))
    hits = [h for rr in res for h in rr]
    vmax = 0
    while 5 ** (vmax + 1) <= level_bound(u, max(ms)):
        vmax += 1
    print('%s: n = %d mod 23, point u = %d, rho = %d mod %d: %d cofactors (levels up to 5^%d for the largest): %d hits'
          % (label, g, u, rho, NP, len(ms), vmax, len(hits)), flush=True)
    for h in sorted(hits, key=lambda t: (t[1], t[2])):
        print('   ', h, flush=True)


def brute_classes(M):
    """all residues c mod M such that 'c mod M' is a class of Statement 4 with modulus exactly M
    (straight from the definitions of the seven families)"""
    s = set()
    if M % 5 == 0:
        q = M // 5
        for A in divisors(q):
            Bq = q // A
            # IIa: Y = A, Z = Bq, k | Y + Z ;  Ia: X = A, Y = Bq, k | X + Y, class n k = -1
            for k in divisors(A + Bq):
                s.add((-k) % M)
                if gcd(k, M) == 1:
                    s.add((-pow(k, -1, M)) % M)
            # Ib: w = A, X = Bq, d | 1 + 5 w X^2
            for d in divisors(1 + 5 * A * Bq * Bq):
                s.add((-d) % M)
            # three constants: A = first, then Bq = second * third
            for b2 in divisors(Bq):
                c0 = Bq // b2
                # IIb: w = A, Y = b2, k = c0
                s.add((-c0 - 5 * A * b2 * b2) % M)
                # Ic: w = A, h = b2, c0 | 1 + 5 w X0^2
                for X0 in range(c0):
                    if (1 + 5 * A * X0 * X0) % c0 == 0:
                        s.add((5 * A * b2 * X0 - c0) % M)
                # Id: X = A, h = b2, c0 | 1 + 5 w0 X^2
                for w0 in range(c0):
                    if (1 + 5 * w0 * A * A) % c0 == 0:
                        s.add((5 * w0 * A * b2 - c0) % M)
    if (M + 1) % 5 == 0 and M > 1:
        q = (M + 1) // 5
        for w in divisors(q):
            for Y in divisors(q // w):
                s.add((-5 * w * Y * Y) % M)
    return s


def selftest(VMAX=3, MB=48, mlist=None):
    ok = True
    total = 0
    ncov = 0
    cache = {}
    for v in range(1, VMAX + 1):
        P = 5 ** v
        for m in (mlist or range(1, MB + 1)):
            if m % 5 == 0:
                continue
            M = P * m
            covered = set()
            for M2 in divisors(M):
                if M2 not in cache:
                    cache[M2] = brute_classes(M2)
                for c2 in cache[M2]:
                    covered.update(range(c2, M, M2))
            dm = divisors(m)
            for c in range(1, M, 5):
                if gcd(c, m) != 1:
                    continue
                u = c % P
                got = False
                for m2 in dm:
                    if check_m((u, m2, c % m2, v)):
                        got = True
                        break
                total += 1
                ncov += got
                if got != (c in covered):
                    ok = False
                    print('MISMATCH v=%d m=%d c=%d brute=%s script=%s' % (v, m, c, c in covered, got), flush=True)
        print('selftest level 5^%d, cofactors <= %d done; %d residues compared so far, %d of them covered'
              % (v, MB, total, ncov), flush=True)
    print('SELFTEST', 'PASSED' if ok else 'FAILED')


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'selftestm':
        # selftestm VMAX m1 m2 ..: the self-test for an explicit list of cofactors
        ml = [int(a) for a in sys.argv[3:]]
        selftest(int(sys.argv[2]), max(ml), ml)
    elif mode == 'selftest':
        selftest(int(sys.argv[2]) if len(sys.argv) > 2 else 3, int(sys.argv[3]) if len(sys.argv) > 3 else 48)
    elif mode == 'open':
        for (g, u) in [(1, 1), (1, 6), (1, 21), (4, 1), (4, 21), (6, 21)]:
            run(1280916, g, u, 'open class (%d,%d)' % (g, u))
    elif mode == 'open25':
        # the 13 classes modulo 25 L that are not proved (Statement 12c), cofactors m | 1280916
        for (g, u) in [(1, 1), (1, 26), (1, 51), (1, 76), (1, 101), (1, 6), (1, 21),
                       (4, 1), (4, 26), (4, 76), (4, 101), (4, 21), (6, 21)]:
            run(1280916, g, u, 'class (%d, %d mod 125)' % (g, u))
    elif mode == 'controls':
        # known classes must be found: Statement 8, mod_3450_2881, mod_12075_7456, 12c, 12 (b), mod_25_11
        for (g, u) in [(6, 1), (6, 6), (4, 6), (4, 51), (6, 46), (1, 11)]:
            run(1280916, g, u, 'control (%d,%d)' % (g, u))
    elif mode == 'g4':
        for u in (21, 1):
            run(1606268664, 4, u, 'without 29')
            run(46581791256, 4, u, 'with 29')
    elif mode == 'r29':
        # residue 4 mod 23 together with a residue r mod 29 (r = 2..28), 1 mod 55692; cofactors m | 29 * 1280916
        NP = 29 * 1280916
        ms = divisors(NP)
        for u in [int(a) for a in sys.argv[2:]] or [1, 21]:
            jobs = []
            for r in range(2, 29):
                rho = crt(crt(4, 23, r, 29), 23 * 29, 1, 55692)
                assert rho % 23 == 4 and rho % 29 == r and rho % 55692 == 1
                jobs += [(r, (u, m, rho % m)) for m in ms if m % 29 == 0]
            with Pool(16) as pool:
                res = pool.map(check_m, [j[1] for j in jobs], chunksize=8)
            byr = {r: [] for r in range(2, 29)}
            for (r, _), hh in zip(jobs, res):
                byr[r] += hh
            print('n = 4 mod 23, point u = %d, n = r mod 29, cofactors m | %d with 29 | m (%d of them):'
                  % (u, NP, len(ms) // 2), flush=True)
            print('   residues r in 2..28 without any hit:', [r for r in byr if not byr[r]], flush=True)
            for r in byr:
                for h in sorted(byr[r], key=lambda t: (t[1], t[2])):
                    print('   r = %d:' % r, h, flush=True)
    elif mode == 'extra':
        # extra QMAX: one more prime factor Q (a new prime, or one more power of a prime of L5/25).
        # For each open class (g, u) and each unit residue rho mod Q*1280916 that lifts the residue of the
        # class mod 1280916: is there a class through u with a cofactor m | Q*1280916, m not dividing 1280916?
        base = 1280916
        QMAX = int(sys.argv[2])
        classes = [(6, 21), (4, 21), (4, 1), (1, 21), (1, 6)]
        Qs = [23, 2, 3, 7, 13, 17] + [q for q in range(11, QMAX + 1)
                                      if base % q and q != 5 and all(q % p for p in range(2, int(q ** 0.5) + 1))]
        with Pool(16) as pool:
            for Q in Qs:
                NP = Q * base
                qq = Q
                while base % qq == 0:
                    qq *= Q
                ms = [m for m in divisors(NP) if base % m]
                for (g, u) in classes:
                    rho0 = crt(g, 23, 1, base // 23)
                    lifts = [rho0 + t * base for t in range(Q) if gcd(rho0 + t * base, Q) == 1]
                    jobs = [(rho, (u, m, rho % m)) for rho in lifts for m in ms]
                    res = pool.map(check_m, [j[1] for j in jobs], chunksize=4)
                    nh = {rho: 0 for rho in lifts}
                    for (rho, _), hh in zip(jobs, res):
                        nh[rho] += len(hh)
                    free = sorted(rho % qq for rho in lifts if nh[rho] == 0)
                    print('Q = %d, class (%d,%d): %d residues mod %d, %d new cofactors; residues mod %d with NO hit (%d): %s'
                          % (Q, g, u, len(lifts), qq, len(ms), qq, len(free), free), flush=True)
    elif mode == 'big':
        run(46581791256, int(sys.argv[2]), int(sys.argv[3]), 'big')
    elif mode == 'div':
        run(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), 'div')
    elif mode == 'upto':
        # cofactors m = 23 m0, m0 <= B0 prime to 5 and 23, rho = g mod 23 and 1 mod m0
        B0, g, u = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        jobs = [(u, 23 * m0, crt(g, 23, 1, m0)) for m0 in range(1, B0 + 1) if m0 % 5 and m0 % 23]
        with Pool(16) as pool:
            res = pool.map(check_m, jobs, chunksize=max(1, len(jobs) // 400))
        hits = [h for rr in res for h in rr]
        print('upto: n = %d mod 23, point u = %d, cofactors 23*m0, m0 <= %d prime to 115 (%d of them), rho = %d mod 23, 1 mod m0: %d hits'
              % (g, u, B0, len(jobs), g, len(hits)), flush=True)
        for h in sorted(hits, key=lambda t: (t[1], t[2])):
            print('   ', h, flush=True)
