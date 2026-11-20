"""Family-first covering search (session 3).

For the open classes n0 mod L (L = 121687020) write n = n0 + L j.  A family class (m, r) with
m | L*Q that meets the class n0 mod L covers the j in one class j0 mod m', m' = m / gcd(m, L), m' | Q.
So "n0 mod L is solvable" follows from a covering system of Z by such classes (plus the j for which
n is a multiple of a prime p | Q, p not dividing L).  This program enumerates the family classes
(letters bounded: u*v <= UV, a <= A; so it is NOT exhaustive) and writes, per target, the classes
(m', j0, fam, m, r) to a pickle.

Usage: python3 cover.py Q UV A out.pkl [nproc]
"""
import sys, pickle, time
from math import gcd
from multiprocessing import Pool
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from exhaust import divisors
from search import solution, lin_solutions

L = 121687020
BASE = 278460
TARGETS = [12809161, 19213741, 37035181, 56805841, 83259541, 95233321, 102473281]

Q = eval(sys.argv[1]) if len(sys.argv) > 1 else 1
UV = int(sys.argv[2]) if len(sys.argv) > 2 else 1000
A = int(sys.argv[3]) if len(sys.argv) > 3 else 1000
M = L * Q
A4 = min(A, 1500)       # bound on a in B4 (loop over f0 < a)
E2 = 60                 # bound on the cofactor of e in B2


def lcm(a, b):
    return a * b // gcd(a, b)


def classes_of_pair(uv):
    u, v = uv
    q = 5 * u * v
    g0 = gcd(q, BASE)
    c = M // q
    out = []
    S = 1 + 5 * u * u * v
    # A1: (e, f) = (u, v)
    if u <= v:
        for a in range(g0 - 1, u + v + 1, g0):
            if a > 0 and (u + v) % a == 0:
                out.append((q, (-a) % q, ("A1", u, v, (u + v) // a)))
    # B2: (f, t) = (u, v), e = d * e2, d | t + f
    s_ = u + v
    for d in divisors(s_):
        for e2 in DSMALL:
            if e2 > E2:
                break
            if c % e2:
                continue
            e = d * e2
            qq = q * e
            g = gcd(s_, qq)
            if e % g or M % (qq // g):
                continue
            m = qq // g
            for r in set(x % m for x in lin_solutions(s_ % qq, (-e) % qq, qq)):
                out.append((m, r, ("B2", e, u, v)))
    for a in DSMALL:
        if (a + 1) % g0:
            continue
        # B1: (e, f) = (u, v), a | M
        if M % a == 0:
            m = lcm(q, a)
            n0 = (-a) % q
            for j in lin_solutions((q * v) % a, (-(u + n0 * v)) % a, a):
                if j < m // q:
                    out.append((m, n0 + q * j, ("B1", a, u, v)))
        # A3: (f, w) = (u, v), a | M / q
        if c % a == 0:
            out.append((q * a, (-a - 5 * u * u * v) % (q * a), ("A3", a, u, v)))
        # B4: (e, w) = (u, v), a | 4M/q, u + q f0^2 = 0 mod a
        if a <= A4 and (4 * c) % a == 0 and gcd(a, q) == 1 and M % (q * a) == 0:
            for f0 in range(1, a + 1):
                if (u + q * f0 * f0) % a == 0:
                    out.append((q * a, q * f0 - a, ("B4", a, u, v)))
    # B3: (f, w) = (u, v), a = g * a1, g | S, a1 | M / q
    for g in divisors(S):
        for a1 in DSMALL:
            if c % a1:
                continue
            a = g * a1
            if (a + 1) % g0:
                continue
            m = q * a // gcd(a, S)
            if M % m == 0:
                out.append((m, (-a) % m, ("B3", a, u, v)))
    return filter_classes(out)


def filter_classes(out):
    res = []
    for (m, r, fam) in out:
        if M % m or (r - 1) % gcd(m, BASE):
            continue
        g = gcd(m, L)
        m1 = m // g
        for ti, n0 in enumerate(TARGETS):
            if (r - n0) % g:
                continue
            j0 = ((r - n0) // g) * pow((L // g) % m1, -1, m1) % m1 if m1 > 1 else 0
            res.append((ti, m1, j0, fam, m, r % m))
    return res


def a2_classes():
    out = []
    for m in divisors(M):
        if m % 5 != 4 or m > 3 * 10 ** 6:      # bound: M may have millions of divisors
            continue
        P = (m + 1) // 5
        for e in divisors(P):
            for t in divisors(P // e):
                w = P // e // t
                for r in lin_solutions(t % m, (-e) % m, m):
                    out.append((m, r, ("A2", e, w, t)))
    return filter_classes(out)


DSMALL = sorted(a for a in divisors(4 * M) if a <= A)

if __name__ == "__main__":
    T0 = time.time()
    N5 = M // 5
    pairs = []
    for d in divisors(N5):
        if d <= UV:
            for u in divisors(d):
                pairs.append((u, d // u))
    print("Q", Q, "pairs", len(pairs), "small divisors", len(DSMALL), flush=True)
    nproc = int(sys.argv[5]) if len(sys.argv) > 5 else 14
    best = {}
    with Pool(nproc) as pool:
        for res in pool.imap_unordered(classes_of_pair, pairs, chunksize=20):
            for (ti, m1, j0, fam, m, r) in res:
                key = (ti, m1, j0)
                if key not in best or m < best[key][1]:
                    best[key] = (fam, m, r)
    for (ti, m1, j0, fam, m, r) in a2_classes():
        key = (ti, m1, j0)
        if key not in best or m < best[key][1]:
            best[key] = (fam, m, r)
    # sanity: every class really is a family class
    for (ti, m1, j0), (fam, m, r) in best.items():
        for k in range(1, 4):
            n = r + m * k
            s = solution(fam, n)
            assert s is not None, (fam, m, r)
            x, y, z = s
            assert x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)
        assert (TARGETS[ti] + L * j0 - r) % m == 0
    pickle.dump(dict(Q=Q, best=best), open(sys.argv[4], "wb"))
    print("classes", len(best), "time %.1f" % (time.time() - T0), flush=True)
    # greedy cover in j-space
    newp = [p for p in (11, 29, 31, 37, 41, 43, 47) if Q % p == 0]
    if Q > 5 * 10 ** 7:
        sys.exit(0)
    for ti, n0 in enumerate(TARGETS):
        cov = bytearray(Q)
        for p in newp:
            j = (-n0 * pow(L, -1, p)) % p
            cov[j::p] = b"\x01" * len(range(j, Q, p))
        cl = sorted((m1, j0) for (t, m1, j0) in best if t == ti)
        for (m1, j0) in cl:
            sl = cov[j0::m1]
            if 0 in sl:
                cov[j0::m1] = b"\x01" * len(sl)
        unc = [j for j in range(Q) if not cov[j]]
        print(n0, "classes", len(cl), "uncovered j", len(unc), "of", Q, unc[:12], flush=True)
