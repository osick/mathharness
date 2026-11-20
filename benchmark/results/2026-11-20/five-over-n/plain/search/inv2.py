"""Session 8: is the set of covered T-core points closed under inversion for TWO primes?

usage: python3 search/inv2.py p,q UV AT [verbose]
T = {p, q}.  A "ball" (d, rho): all T-adic units = rho mod d (d a T-number > 1).  A family class that
contains all n = rho mod d, n = 1 mod m2 (m2 prime to T) covers the ball.  The script lists the balls
of all seven families for small letters u*v <= UV (third letter a = aT * a1, aT a T-number <= AT, a1
prime to T any admissible divisor), adds the inverse balls that Statement 15 / 4b PROVE to be covered
(pure types A1<->B2, A2, B3 for every T), and then asks for every MIXED ball of A3, B1, B4 (one prime
of T divides a, the other divides 5uv, or residue != 1 at the second prime) whether the inverse ball
lies in a ball of the list.  Every A3/B1/B4 ball is re-tested from the definition.
"NOT FOUND" is not a counterexample (the list is bounded); "found" is evidence only.
"""
import sys
from math import gcd
from itertools import product

p, q = [int(x) for x in sys.argv[1].split(",")]
T = (p, q)
UV = int(sys.argv[2]); AT = int(sys.argv[3]); VERB = len(sys.argv) > 4


def tsplit(m):
    mt = 1
    for r in T:
        while m % r == 0:
            m //= r; mt *= r
    return mt, m


def divisors(n):
    ds = [1]; d = 2; m = n
    while d * d <= m:
        if m % d == 0:
            k = 0
            while m % d == 0:
                m //= d; k += 1
            ds = [x * d ** i for x in ds for i in range(k + 1)]
        d += 1
    if m > 1:
        ds = [x * y for x in ds for y in (1, m)]
    return ds


def crt(r1, m1, r2, m2):
    # m1, m2 coprime
    if m1 == 1: return r2 % m2
    if m2 == 1: return r1 % m1
    return (r1 + m1 * ((r2 - r1) * pow(m1, -1, m2) % m2)) % (m1 * m2)


def member(fam, L3, n):
    if fam == "A3":
        a, f, w = L3
        if (n + a) % (5 * f * w): return False
        e = (n + a) // (5 * f * w)
        if (e + f) % a: return False
        t = (e + f) // a
        return 5 * e * f * w * t == n * t + e + f
    if fam == "B1":
        a, e, f = L3
        if (n + a) % (5 * e * f) or (e + n * f) % a: return False
        w = (n + a) // (5 * e * f); t = (e + n * f) // a
        return 5 * e * f * w * t == n * (t + f) + e
    if fam == "B4":
        a, e, w = L3
        if (n + a) % (5 * e * w): return False
        f = (n + a) // (5 * e * w)
        if (e + n * f) % a: return False
        t = (e + n * f) // a
        return 5 * e * f * w * t == n * (t + f) + e
    raise ValueError


TN = sorted(p ** i * q ** j for i in range(0, 40) for j in range(0, 40) if p ** i * q ** j <= AT)
cov = {}          # (d, rho) -> description
mixed = []        # (d, rho, fam, letters, kind)


def add(d, rho, desc):
    if d > 1 and gcd(rho, d) == 1:
        cov.setdefault((d, rho % d), desc)


pairs = [(u, v) for u in range(1, UV + 1) for v in range(1, UV // u + 1)]
# pure types -------------------------------------------------------------
for e, f in pairs:
    if e <= f:
        m = 5 * e * f; mt, m2 = tsplit(m)
        for t in divisors(e + f):
            a = (e + f) // t
            if gcd(a, m) == 1 and (a + 1) % m2 == 0 and mt > 1:
                add(mt, -a, ("A1", (e, f, t)))
                add(mt, -pow(a, -1, mt), ("B2", (t, e, f)))
for f, w in pairs:
    m = 5 * f * w; mt, m2 = tsplit(m)
    if mt > 1:
        for a in divisors(1 + 5 * f * f * w):
            if (a + 1) % m2 == 0:
                add(mt, -a, ("B3", (a, f, w)))
for e, w in pairs:
    for t in range(1, 4 * UV // (e * w) + 1):
        m = 5 * e * w * t - 1; mt, m2 = tsplit(m)
        if mt > 1 and (e + t) % m2 == 0:
            add(mt, -e * pow(t, -1, mt), ("A2", (e, w, t)))
            add(mt, -t * pow(e, -1, mt), ("A2", (t, w, e)))
npure = len(cov)

# A3, B1, B4 --------------------------------------------------------------
tested = 0
def record(fam, L3, P, r0, aT, uvT):
    """class r0 mod P of the family; test core property, record the ball."""
    global tested
    PT, P2 = tsplit(P)
    if PT == 1 or gcd(r0, PT) != 1 or (r0 - 1) % P2:
        return
    for k in (1, 2, 5):
        n = crt(r0 % PT, PT, 1, P2) + k * P
        assert member(fam, L3, n), (fam, L3, n)
    tested += 1
    rho = r0 % PT
    kind = "mixed" if (aT > 1 and uvT > 1) else ("a" if aT > 1 else "uv")
    add(PT, rho, (fam, L3))
    mixed.append((PT, rho, fam, L3, kind))

for u, v in pairs:
    uvT, M1 = tsplit(5 * u * v)
    # A3 (a, f=u, w=v)
    S = 1 + 5 * u * u * v
    for a1 in divisors(S):
        if tsplit(a1)[0] != 1: continue
        for aT in TN:
            a = aT * a1
            if (a + 1) % M1: continue
            P = 5 * a * u * v
            record("A3", (a, u, v), P, (-a - 5 * u * u * v) % P, aT, uvT)
    # B4 (a, e=u, w=v)
    for a1 in divisors(S):
        if tsplit(a1)[0] != 1: continue
        for aT in TN:
            a = aT * a1
            if (a + 1) % M1 or gcd(a, 5 * u * v) != 1: continue
            c = (-5 * u * u * v) % aT if aT > 1 else 0
            roots = [x for x in range(aT) if (x * x - c) % aT == 0] if aT > 1 else [0]
            for x in roots:
                if aT > 1 and gcd(x, aT) != 1: continue
                r0 = crt(crt(x, aT, 1, a1), a, (-a) % (5 * u * v), 5 * u * v)
                record("B4", (a, u, v), 5 * a * u * v, r0, aT, uvT)
    # B1 (a, e=u, f=v)
    for a1 in divisors(u + v):
        if tsplit(a1)[0] != 1: continue
        for aT in TN:
            a = aT * a1
            if (a + 1) % M1 or gcd(a, 5 * u * v) != 1: continue
            r0 = crt((-u * pow(v, -1, a)) % a, a, (-a) % (5 * u * v), 5 * u * v)
            record("B1", (a, u, v), 5 * a * u * v, r0, aT, uvT)

# proved partners of the single-prime-type balls are NOT added: we test all of them the same way
def find(d, rho):
    for dd in divisors(d):
        if dd > 1 and (dd, rho % dd) in cov:
            return dd, cov[(dd, rho % dd)]
    return None

def single(d, rho):
    """is the ball inside a listed ball whose modulus is a power of ONE prime of T?  Such balls are the
    easy ones (the residue at that prime is reached without any condition at the other prime).
    CAREFUL: Statement 15 does NOT give their inverse ball in general: its partner class may require
    n = 1 at the other prime of T (result.md 15b).  The split mixed / MIXED-2 is descriptive only."""
    for dd in divisors(d):
        if dd > 1 and (dd % p != 0 or dd % q != 0) and (dd, rho % dd) in cov:
            return True
    return False

if len(sys.argv) > 5:      # query mode: python3 inv2.py p,q UV AT q d rho [d rho ...]
    qs = [int(x) for x in sys.argv[5:]]
    print("T =", T, "UV =", UV, "AT =", AT, "| balls of pure types:", npure, "| A3/B1/B4 classes:", tested)
    for d, rho in zip(qs[0::2], qs[1::2]):
        print("  ball", rho, "mod", d, ":", find(d, rho), "| inverse", pow(rho, -1, d), ":", find(d, pow(rho, -1, d)))
    sys.exit()

stat = {}
missing = []
for (d, rho, fam, L3, kind) in mixed:
    inv = pow(rho, -1, d)
    hit = find(d, inv)
    if kind == "mixed" and not single(d, rho):
        kind = "MIXED-2"      # genuinely two-prime: not inside a one-prime ball of the list
        if VERB and hit is not None:
            print("MIXED-2", fam, L3, "ball", rho, "mod", d, "-> inverse", inv, "in", hit)
    key = (fam, kind)
    s = stat.setdefault(key, [0, 0])
    s[0] += 1
    if hit is None:
        s[1] += 1
        missing.append((d, rho, inv, fam, L3, kind))
print("T =", T, "UV =", UV, "AT =", AT, "| balls of pure types:", npure, "| A3/B1/B4 core classes tested from the definition:", tested)
for key in sorted(stat):
    print("  %s %-5s balls %5d  inverse ball NOT found in the list: %d" % (key[0], key[1], stat[key][0], stat[key][1]))
missing.sort(key=lambda z: (z[5] != "MIXED-2", z[0]))
for z in missing[:25]:
    print("  NOT FOUND:", z[5], z[3], z[4], "ball", z[1], "mod", z[0], "inverse", z[2])
