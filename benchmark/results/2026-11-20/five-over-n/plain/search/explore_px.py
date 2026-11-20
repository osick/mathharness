# Session 7: classes of the three types "19 | a" (Statement 15, Corollary 3) through the integer
# points P_x, x in {2, 7, 10, 11}, levels K = 2, 3 (Q = 19^K), a unbounded.
#   A3 (a,f,w): Q | x + 5f^2 w,   a1 | 1 + 5f^2 w, 5fw | Q a1 + 1
#   B4 (a,e,w): Q | x^2 + 5e^2 w, a1 | 1 + 5e^2 w, 5ew | Q a1 + 1
#   B1 (a,e,f): Q | e + x f,      a1 | e + f,      5ef | Q a1 + 1
# The first letter runs up to U, the second through its residue class mod Q up to V.
# Every hit is re-tested from the definition of the family.
# Run from the project root:  python3 search/explore_px.py 400 6000 250 30000
import sys

U2 = int(sys.argv[1]) if len(sys.argv) > 1 else 400
V2 = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
U3 = int(sys.argv[3]) if len(sys.argv) > 3 else 250
V3 = int(sys.argv[4]) if len(sys.argv) > 4 else 30000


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


def test(fam, L, a1, N, Q, x):
    m2 = N * a1
    n = crt(1 % m2, m2, x, Q)
    P = m2 * Q
    return all(MEM[fam](L, n + j * P) for j in (1, 2, 3))


for K, U, V in ((2, U2, V2), (3, U3, V3)):
    Q = 19 ** K
    for x in (2, 7, 10, 11):
        hits = []
        for u in range(1, U + 1):
            if u % 19 == 0:
                continue
            inv = pow(5 * u * u, -1, Q)
            for fam, T in (("A3", x), ("B4", x * x)):
                v0 = (-T * inv) % Q
                v = v0 if v0 else Q
                while v <= V:
                    N = 5 * u * v
                    for a1 in divisors(1 + 5 * u * u * v):
                        if a1 % 19 and (Q * a1 + 1) % N == 0:
                            L = (Q * a1, u, v)
                            if test(fam, L, a1, N, Q, x):
                                hits.append((fam, L, N * a1))
                            else:
                                print("UNEXPECTED", fam, L)
                    v += Q
            # B1: f = u, e = -x f mod Q
            e0 = (-x * u) % Q
            e = e0 if e0 else Q
            while e <= V:
                N = 5 * e * u
                for a1 in divisors(e + u):
                    if a1 % 19 and (Q * a1 + 1) % N == 0:
                        L = (Q * a1, e, u)
                        if test("B1", L, a1, N, Q, x):
                            hits.append(("B1", L, N * a1))
                        else:
                            print("UNEXPECTED B1", L)
                e += Q
        print("Q = 19^%d, x = %2d, first letter <= %d, second <= %d: %s" % (K, x, U, V, hits))
