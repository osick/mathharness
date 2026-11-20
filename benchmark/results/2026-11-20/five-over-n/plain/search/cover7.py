"""cover.py + the classes of A3, B1, B4 with a LARGE letter a (session 7, result.md 15a).

cover.py takes the third letter a only among the divisors of 4M that are <= A (B4: <= 1500).
This program adds, for every pair (u, v), ALL larger divisors a of 4M:
  A3: a | M/q, class -a - 5u^2 v mod q a                       (q = 5uv)
  B1: a | M, n = -a mod q, n v = -u mod a
  B4: a | M/q, gcd(a, q) = 1, n = q f0 - a with u + q f0^2 = 0 mod a; the roots f0 are computed
      by the Chinese remainder theorem from the roots modulo the prime powers of a.
Every class is tested from the definition at the end (as in cover.py).

Usage (from lean/): python3 ../search/cover7.py Q UV A out.pkl [nproc]
"""
import sys, pickle, time
from math import gcd
from multiprocessing import Pool
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import cover
from cover import L, BASE, TARGETS, Q, UV, A, M, filter_classes, classes_of_pair, a2_classes
from exhaust import divisors
from search import solution, lin_solutions

PRIMES = []
_x = 4 * M
_p = 2
while _p * _p <= _x:
    if _x % _p == 0:
        PRIMES.append(_p)
        while _x % _p == 0:
            _x //= _p
    _p += 1
if _x > 1:
    PRIMES.append(_x)
DLARGE = sorted(a for a in divisors(4 * M) if a > A)
BYG0 = {}
ROOTS = {}


def large_for(g0):
    if g0 not in BYG0:
        BYG0[g0] = [a for a in DLARGE if (a + 1) % g0 == 0]
    return BYG0[g0]


def pp_roots(pk, u, q):
    key = (pk, u % pk, q % pk)
    if key not in ROOTS:
        gb = gcd(pk, BASE)
        ROOTS[key] = [f for f in range(pk) if (u + q * f * f) % pk == 0 and (q * f - 1) % gb == 0]
    return ROOTS[key]


def b4_roots(a, u, q):
    sols = [(0, 1)]
    x = a
    for p in PRIMES:
        if x % p:
            continue
        pk = 1
        while x % p == 0:
            x //= p
            pk *= p
        rs = pp_roots(pk, u, q)
        if not rs:
            return []
        new = []
        for (r, m) in sols:
            inv = pow(m, -1, pk)
            for r2 in rs:
                new.append((r + m * (((r2 - r) * inv) % pk), m * pk))
        sols = new
        if len(sols) > 512:
            return []
    return [r for (r, m) in sols]


def extra_of_pair(uv):
    u, v = uv
    q = 5 * u * v
    g0 = gcd(q, BASE)
    c = M // q
    out = []
    for a in large_for(g0):
        if M % a == 0:
            m = q * a // gcd(q, a)
            n0 = (-a) % q
            sols = lin_solutions((q * v) % a, (-(u + n0 * v)) % a, a)
            if len(sols) <= 64:
                for j in sols:
                    if j < m // q:
                        out.append((m, n0 + q * j, ("B1", a, u, v)))
        if c % a == 0:
            out.append((q * a, (-a - 5 * u * u * v) % (q * a), ("A3", a, u, v)))
            if gcd(a, q) == 1:
                for f0 in b4_roots(a, u, q):
                    if f0 == 0:
                        f0 = a
                    out.append((q * a, q * f0 - a, ("B4", a, u, v)))
    return filter_classes(out)


def both(uv):
    return classes_of_pair(uv), extra_of_pair(uv)


if __name__ == "__main__":
    T0 = time.time()
    N5 = M // 5
    pairs = []
    for d in divisors(N5):
        if d <= UV:
            for u in divisors(d):
                pairs.append((u, d // u))
    print("Q", Q, "pairs", len(pairs), "small divisors", len(cover.DSMALL), "large divisors", len(DLARGE), flush=True)
    nproc = int(sys.argv[5]) if len(sys.argv) > 5 else 14
    best = {}
    old = set()
    nextra = 0
    with Pool(nproc) as pool:
        for res0, res1 in pool.imap_unordered(both, pairs, chunksize=20):
            for (ti, m1, j0, fam, m, r) in res0:
                key = (ti, m1, j0)
                old.add(key)
                if key not in best or m < best[key][1]:
                    best[key] = (fam, m, r)
            for (ti, m1, j0, fam, m, r) in res1:
                key = (ti, m1, j0)
                nextra += 1
                if key not in best or m < best[key][1]:
                    best[key] = (fam, m, r)
    for (ti, m1, j0, fam, m, r) in a2_classes():
        key = (ti, m1, j0)
        old.add(key)
        if key not in best or m < best[key][1]:
            best[key] = (fam, m, r)
    for (ti, m1, j0), (fam, m, r) in best.items():
        for k in range(1, 4):
            n = r + m * k
            s = solution(fam, n)
            assert s is not None, (fam, m, r)
            x, y, z = s
            assert x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)
        assert (TARGETS[ti] + L * j0 - r) % m == 0
    pickle.dump(dict(Q=Q, best=best), open(sys.argv[4], "wb"))
    print("classes", len(best), "of which not in cover.py's list", len(set(best) - old), "(extra found: %d)" % nextra,
          "time %.1f" % (time.time() - T0), flush=True)
    newp = [p for p in (11, 29, 31, 37, 41, 43, 47) if Q % p == 0]
    if Q > 5 * 10 ** 7:
        sys.exit(0)
    for ti, n0 in enumerate(TARGETS):
        res = []
        for use_new in (False, True):
            cov = bytearray(Q)
            for p in newp:
                j = (-n0 * pow(L, -1, p)) % p
                cov[j::p] = b"\x01" * len(range(j, Q, p))
            for (t, m1, j0) in best:
                if t == ti and (use_new or (t, m1, j0) in old):
                    cov[j0::m1] = b"\x01" * len(range(j0, Q, m1))
            res.append(Q - sum(cov))
        print(n0, "uncovered j of", Q, ": cover.py classes", res[0], " with large a", res[1], flush=True)
