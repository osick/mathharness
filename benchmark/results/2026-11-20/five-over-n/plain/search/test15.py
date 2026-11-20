# Session 7: numerical test of Statement 15 (inversion of q-core classes), all seven families.
# For small letters: find every q-core residue rho mod q^K of the family set from the DEFINITION
# (K = exponent of q in the period P of the set, test n = 1 mod P2, n = rho mod q^K), apply the
# rule of Statement 15 and test from the definition that the image family contains every
# n' = 1 mod P2', n' = 1/rho mod q^K.
# Run from the project root:  python3 search/test15.py 19 [bound_small] [bound_a]
import sys
from math import gcd

q = int(sys.argv[1])
BS = int(sys.argv[2]) if len(sys.argv) > 2 else 12
BA = int(sys.argv[3]) if len(sys.argv) > 3 else 500


def inA1(L, n):
    e, f, t = L
    if (e + f) % t:
        return False
    return (n + (e + f) // t) % (5 * e * f) == 0


def inA2(L, n):
    e, w, t = L
    return (n * t + e) % (5 * e * w * t - 1) == 0


def inA3(L, n):
    a, f, w = L
    if (n + a) % (5 * f * w):
        return False
    return ((n + a) // (5 * f * w) + f) % a == 0


def inB1(L, n):
    a, e, f = L
    return (n + a) % (5 * e * f) == 0 and (e + n * f) % a == 0


def inB2(L, n):
    e, f, t = L
    return (n * (t + f) + e) % (5 * e * f * t) == 0


def inB3(L, n):
    a, f, w = L
    if (n + a) % (5 * f * w):
        return False
    e = (n + a) // (5 * f * w)
    return (e + n * f) % a == 0


def inB4(L, n):
    a, e, w = L
    if (n + a) % (5 * e * w):
        return False
    f = (n + a) // (5 * e * w)
    return (e + n * f) % a == 0


MEM = {"A1": inA1, "A2": inA2, "A3": inA3, "B1": inB1, "B2": inB2, "B3": inB3, "B4": inB4}


def period(fam, L):
    x, y, z = L
    if fam == "A1":
        return 5 * x * y
    if fam == "A2":
        return 5 * x * y * z - 1
    if fam == "B2":
        return 5 * x * y * z
    return 5 * x * y * z  # A3, B1, B3, B4: 5 * a * u * v


def split(P):
    K = 0
    while P % q == 0:
        P //= q
        K += 1
    return K, P


def crt(r1, m1, r2, m2):
    # m1, m2 coprime
    return (r1 + m1 * (((r2 - r1) * pow(m1, -1, m2)) % m2)) % (m1 * m2)


def core_residues(fam, L):
    P = period(fam, L)
    K, P2 = split(P)
    if K == 0:
        return K, P2, []
    Q = q ** K
    res = []
    for rho in range(1, Q):
        if rho % q == 0:
            continue
        n = crt(1 % P2, P2, rho, Q) + P
        if MEM[fam](L, n) and MEM[fam](L, n + P) and MEM[fam](L, n + 2 * P):
            res.append(rho)
    return K, P2, res


def image(fam, L):
    x, y, z = L
    if fam == "A1":
        e, f, t = L
        return "B2", (t, e, f)
    if fam == "B2":
        e, f, t = L
        assert (f + t) % e == 0, (fam, L)
        return "A1", (f, t, e)
    if fam == "A2":
        e, w, t = L
        return "A2", (t, w, e)
    if fam == "B3":
        a, f, w = L
        S0 = 1 + 5 * f * f * w
        assert S0 % a == 0, (fam, L)
        return "B3", (S0 // a, f, w)
    if fam == "A3":
        a, f, w = L
        if a % q:
            S0 = 1 + 5 * f * f * w
            assert S0 % a == 0, (fam, L)
            return "B3", (S0 // a, f, w)
        assert (a + 1) % (5 * f * w) == 0, (fam, L)
        return "A3", (a, (a + 1) // (5 * f * w), w)
    if fam == "B4":
        a, e, w = L
        if a % q:
            S0 = 1 + 5 * e * e * w
            assert S0 % a == 0, (fam, L)
            return "B3", (S0 // a, e, w)
        assert (a + 1) % (5 * e * w) == 0, (fam, L)
        return "B4", (a, (a + 1) // (5 * e * w), w)
    if fam == "B1":
        a, e, f = L
        if a % q:
            assert (e + f) % a == 0, (fam, L)
            return "B2", ((e + f) // a, e, f)
        return "B1", (a, f, e)


def check(fam, L, stats):
    K, P2, res = core_residues(fam, L)
    if not res:
        return
    fam2, L2 = image(fam, L)
    P_ = period(fam2, L2)
    K2, P22 = split(P_)
    assert K2 >= 1, (fam, L, fam2, L2)
    Q = q ** K
    Q2 = q ** K2
    for rho in res:
        inv = pow(rho, -1, Q)
        if K2 <= K:
            targets = [inv % Q2]
        else:
            targets = [inv + Q * j for j in range(Q2 // Q)]
        for tr in targets:
            n = crt(1 % P22, P22, tr, Q2) + P_
            ok = MEM[fam2](L2, n) and MEM[fam2](L2, n + P_) and MEM[fam2](L2, n + 2 * P_)
            assert ok, ("FAIL", fam, L, rho, fam2, L2, tr)
        stats[(fam, fam2, K)] = stats.get((fam, fam2, K), 0) + 1
        stats.setdefault("res", {}).setdefault(K, set()).add(rho)


stats = {}
for x in range(1, BS + 1):
    for y in range(1, BS + 1):
        for z in range(1, BS + 1):
            check("A2", (x, y, z), stats)
BB = 6 * BS
for e in range(1, BB + 1):
    for f in range(1, BB + 1):
        s = e + f
        for t in range(1, s + 1):
            if s % t == 0:
                check("A1", (e, f, t), stats)
for e in range(1, 3 * BS + 1):
    for f in range(1, 3 * BS + 1):
        for t in range(1, 3 * BS + 1):
            if (5 * e * f * t) % q == 0:
                check("B2", (e, f, t), stats)
for u in range(1, BS + 1):
    for v in range(1, BS + 1):
        for a in range(1, BA + 1):
            if (5 * a * u * v) % q:
                continue
            for fam in ("A3", "B1", "B3", "B4"):
                check(fam, (a, u, v), stats)
# q-multiples in the small letters with larger range for one of them
for u in range(q, 6 * q + 1, q):
    for v in range(1, 5):
        for a in range(1, 4 * BA + 1):
            for fam in ("A3", "B1", "B3", "B4"):
                check(fam, (a, u, v), stats)
                if fam == "B1":
                    check(fam, (a, v, u), stats)
                if fam in ("A3", "B3", "B4"):
                    check(fam, (a, v, u), stats)
print("q =", q, "all images verified from the definition")
for key in sorted(k for k in stats if k != "res"):
    print("  %s -> %s, K = %d: %d (letters, residue) pairs" % (key[0], key[1], key[2], stats[key]))
for K, s in sorted(stats["res"].items()):
    closed = all(pow(r, -1, q ** K) in s for r in s)
    print("  residues found at K = %d: %d, closed under inversion in this sample: %s" % (K, len(s), closed))
    if K == 1:
        print("   ", sorted(s))
