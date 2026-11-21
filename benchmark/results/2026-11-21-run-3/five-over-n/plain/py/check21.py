"""Numeric check of Statement 21 (result.md): rational-parameter polynomial solutions give
nothing beyond the integer family classes on odd n.

For each of the seven families and small integer constants, S = set of n <= N for which the
(rational-parameter) formulas give positive integers x, y, z.  For every class r mod M
(M <= MMAX, gcd(r, M) = 1) that lies completely in S (all n <= N), check that every ODD n of
the class satisfies the integer hypotheses predicted by Statement 21.
Usage: python3 check21.py [N] [MMAX] [PMAX]
"""
import sys
from math import gcd

N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 200
PMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 6


def sqpart(d):
    """d = d1 * g*g with d1 squarefree; return (g, d1)."""
    g = 1
    p = 2
    while p * p <= d:
        while d % (p * p) == 0:
            d //= p * p
            g *= p
        p += 1
    return g, d


def divs(num, den):
    return num % den == 0


def fam(name, consts):
    """return (triple(n) -> None or (x,y,z)), pred(n) -> bool) or None if constants invalid"""
    if name == 1:
        a, b, e = consts
        if gcd(a, b) != 1 or (a + b) % e:
            return None
        c = (a + b) // e

        def tr(n):
            if (n + e) % 5 or (c * n * (n + e)) % (5 * b) or (c * n * (n + e)) % (5 * a):
                return None
            return ((n + e) // 5, c * n * (n + e) // (5 * b), c * n * (n + e) // (5 * a))

        def pred(n):
            return (n + e) % (5 * a * b) == 0
        return tr, pred
    if name == 2:
        b, c, d = consts
        m = 5 * b * c * d - 1

        def tr(n):
            w = c * n + b
            if (b * d * w) % m or (c * d * n * w) % m:
                return None
            return (b * d * w // m, c * d * n * w // m, b * c * d * n)

        def pred(n):
            return (c * n + b) % m == 0
        return tr, pred
    if name == 3:
        b, d, e = consts
        if gcd(b, e) != 1:
            return None
        f = e + 5 * b * b * d
        g, d1 = sqpart(d)
        b1 = b * g

        def tr(n):
            if (n + e) % 5 or (n * (n + f)) % (5 * e) or (n * (n + e) * (n + f)) % (25 * b * b * d * e):
                return None
            return ((n + e) // 5, n * (n + e) * (n + f) // (25 * b * b * d * e), n * (n + f) // (5 * e))

        def pred(n):
            return (n + e + 5 * b1 * b1 * d1) % (5 * b1 * d1 * e) == 0
        return tr, pred
    if name == 4:
        a, b, e = consts
        if gcd(a, b) != 1 or (a + b) % e:
            return None
        c = (a + b) // e

        def tr(n):
            w = n * e + 1
            if (n * w) % 5 or (c * w) % (5 * b) or (c * w) % (5 * a):
                return None
            return (n * w // 5, c * w // (5 * b), c * w // (5 * a))

        def pred(n):
            return (n * e + 1) % (5 * a * b) == 0
        return tr, pred
    if name == 5:
        b, c, k = consts
        if gcd(b, c) != 1:
            return None

        def tr(n):
            w = (c + b * n) * (n + k)
            if (n + k) % 5 or w % (5 * b * k) or (w * n) % (5 * c * k):
                return None
            return (w * n // (5 * c * k), w // (5 * b * k), (n + k) // 5)

        def pred(n):
            return (n + k) % (5 * b * c) == 0 and (c + b * n) % k == 0
        return tr, pred
    if name == 6:
        b, d, e = consts
        if (1 + 5 * b * b * d) % e:
            return None
        k = (1 + 5 * b * b * d) // e
        g, d1 = sqpart(d)
        b1 = b * g

        def tr(n):
            if (n + k) % 5 or (n * (e * n + 1)) % 5 or ((e * n + 1) * (n + k)) % (25 * b * b * d):
                return None
            return (n * (e * n + 1) // 5, (e * n + 1) * (n + k) // (25 * b * b * d), (n + k) // 5)

        def pred(n):
            return (n + k) % (5 * b1 * d1) == 0 and (n * e + 1) % (5 * b1 * d1) == 0
        return tr, pred
    if name == 7:
        c, d, k = consts
        g, d1 = sqpart(d)
        c1 = c * g

        def tr(n):
            w = 5 * c * c * d + n * (n + k)
            if (n + k) % 5 or w % (5 * k):
                return None
            y = w // (5 * k)
            if (y * n * (n + k)) % (5 * c * c * d):
                return None
            return (y * n * (n + k) // (5 * c * c * d), y, (n + k) // 5)

        def pred(n):
            if (n + k) % (5 * c1 * d1):
                return False
            b1 = (n + k) // (5 * c1 * d1)
            return (c1 + b1 * n) % k == 0
        return tr, pred


def main():
    tot_classes = 0
    tot_bad = 0
    for name in range(1, 8):
        nclasses = 0
        nrational = 0   # classes containing an n (necessarily even) where the prediction fails
        bad = 0
        nsets = 0
        for p1 in range(1, PMAX + 1):
            for p2 in range(1, PMAX + 1):
                for p3 in range(1, 3 * PMAX + 1):
                    fp = fam(name, (p1, p2, p3))
                    if fp is None:
                        continue
                    tr, pred = fp
                    nsets += 1
                    inS = bytearray(N + 1)
                    for n in range(1, N + 1):
                        t = tr(n)
                        if t is not None:
                            x, y, z = t
                            assert x > 0 and y > 0 and z > 0
                            assert 5 * x * y * z == n * (y * z + x * z + x * y), (name, p1, p2, p3, n)
                            inS[n] = 1
                    if not any(inS):
                        continue
                    for M in range(1, MMAX + 1):
                        for r in range(1, M + 1):
                            if not inS[r] or gcd(r, M) != 1:
                                continue
                            if not all(inS[r::M]):
                                continue
                            nclasses += 1
                            allpred = True
                            for n in range(r, N + 1, M):
                                ok = pred(n)
                                if not ok:
                                    allpred = False
                                    if n % 2 == 1:
                                        bad += 1
                                        if bad <= 5:
                                            print("  BAD family", name, "consts", (p1, p2, p3), "class", r, M, "n", n)
                            if not allpred:
                                nrational += 1
        print("family", name, "parameter sets", nsets, "full classes found", nclasses,
              "of them with even n outside the integer class", nrational, "violations on odd n", bad)
        tot_classes += nclasses
        tot_bad += bad
    print("TOTAL classes", tot_classes, "violations", tot_bad, "(N", N, "MMAX", MMAX, "PMAX", PMAX, ")")


main()
