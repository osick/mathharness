# Session 7: 19-core classes of the three types "q | a" (Statement 15, Corollary 3) with a UNBOUNDED,
# small letters u, v <= B, levels K <= KMAX; every class is re-tested from the definition.
# Prints (1) the test of the B4 class through P_7, (2) per fibre c the residues mod 361 reached and the
# share of the fibre covered up to level KMAX, alone and together with the session-4 database.
# Run from the project root:  python3 search/qa_cover.py 150 3
import sys, os, pickle
from math import gcd

q = 19
B = int(sys.argv[1]) if len(sys.argv) > 1 else 150
KMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 3


def inA3(L, n):
    a, f, w = L
    if (n + a) % (5 * f * w):
        return False
    return ((n + a) // (5 * f * w) + f) % a == 0


def inB1(L, n):
    a, e, f = L
    return (n + a) % (5 * e * f) == 0 and (e + n * f) % a == 0


def inB4(L, n):
    a, e, w = L
    if (n + a) % (5 * e * w):
        return False
    f = (n + a) // (5 * e * w)
    return (e + n * f) % a == 0


MEM = {"A3": inA3, "B1": inB1, "B4": inB4}


def crt(r1, m1, r2, m2):
    return (r1 + m1 * (((r2 - r1) * pow(m1, -1, m2)) % m2)) % (m1 * m2)


def divisors(n):
    ds = [1]
    p = 2
    while p * p <= n:
        if n % p == 0:
            k = 0
            while n % p == 0:
                n //= p
                k += 1
            ds = [d * p ** i for d in ds for i in range(k + 1)]
        p += 1 if p == 2 else 2
    if n > 1:
        ds = ds + [d * n for d in ds]
    return ds


# (1) the class through P_7
a, e, w = 107939, 42, 2
m2 = 5 * e * w * 299
n0 = crt(1, m2, 7, 361)
ok = all(inB4((a, e, w), n0 + j * m2 * 361) for j in range(1, 40))
print("B4 (107939, 42, 2): all n = 1 mod %d, n = 7 mod 361 in the family (40 members tested): %s" % (m2, ok))
print("   m2 = %d divides 278460*23: %s" % (m2, (278460 * 23) % m2 == 0))

roots = {}
for K in range(1, KMAX + 1):
    Q = q ** K
    d = {}
    for r in range(1, Q):
        if r % q:
            d.setdefault(r * r % Q, []).append(r)
    roots[K] = d

found = {}  # (K, rho) -> (fam, letters, m2)
for u in range(1, B + 1):
    if u % q == 0:
        continue
    for v in range(1, B + 1):
        if v % q == 0:
            continue
        N = 5 * u * v
        S0 = 1 + 5 * u * u * v
        dS = divisors(S0)
        dE = divisors(u + v)
        for K in range(1, KMAX + 1):
            Q = q ** K
            for fam, ds in (("A3", dS), ("B4", dS), ("B1", dE)):
                for a1 in ds:
                    if a1 % q == 0 or (Q * a1 + 1) % N:
                        continue
                    a = Q * a1
                    if fam == "A3":
                        rhos = [(-5 * u * u * v) % Q]
                    elif fam == "B1":
                        rhos = [(-u * pow(v, -1, Q)) % Q]
                    else:
                        rhos = roots[K].get((-5 * u * u * v) % Q, [])
                    for rho in rhos:
                        if rho % q in (0, 1) and K == 1:
                            pass
                        m2_ = N * a1
                        n = crt(1 % m2_, m2_, rho, Q)
                        P = m2_ * Q
                        if all(MEM[fam]((a, u, v), n + j * P) for j in (1, 2, 3)):
                            key = (K, rho)
                            if key not in found or found[key][2] > m2_:
                                found[key] = (fam, (a, u, v), m2_)
                        else:
                            print("UNEXPECTED: not a class", fam, (a, u, v), K, rho)
print("classes of the three types 'q | a' found (distinct (K, rho)):", len(found))

db = {}
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tmp", "core_19_100000.pkl")
if os.path.exists(path):
    raw = pickle.load(open(path, "rb"))
    for key in raw:
        c, k, r = key
        if k <= KMAX:
            db[(k, r % q ** k)] = raw[key]
    print("database classes with level <= %d: %d" % (KMAX, len(db)))

QM = q ** KMAX


def share(keys, c):
    cov = set()
    for (K, rho) in keys:
        if rho % q == c:
            step = q ** K
            cov.update(range(rho, QM, step))
    return len(cov), QM // q


LMOD = 278460 * 23
for c in (2, 7, 10, 11):
    new = [k for k in found if k[1] % q == c]
    r361_new = sorted(set(rho for (K, rho) in new if K == 2))
    r361_db = sorted(set(rho for (K, rho) in db if K == 2 and rho % q == c))
    both = sorted(set(r361_new) | set(r361_db))
    s_new = share(found.keys(), c)
    s_db = share(db.keys(), c)
    s_all = share(list(found.keys()) + list(db.keys()), c)
    print("c = %2d: residues mod 361 reached: new types %d, database %d, together %d of 19" % (c, len(r361_new), len(r361_db), len(both)))
    print("        share of the fibre covered up to level %d: new types %d/%d, database %d/%d, together %d/%d = %.1f %%"
          % (KMAX, s_new[0], s_new[1], s_db[0], s_db[1], s_all[0], s_all[1], 100.0 * s_all[0] / s_all[1]))
    direct = sorted((rho, found[(K, rho)]) for (K, rho) in new if K == 2 and LMOD % found[(K, rho)][2] == 0)
    print("        level-2 classes whose 19-free modulus divides 278460*23 (direct leaves):", direct)
    ints = sorted((K, rho, found[(K, rho)]) for (K, rho) in new if rho == c)
    print("        classes through the integer point P_c:", ints)
