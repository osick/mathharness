"""Core classes.  usage: core.py q B K [amaxfactor]
q prime (19 or 23), B bound on the product of the two small letters, K max power of q.
A family class (m, r) is a q-CORE class if q | m, r != 0 mod q and r = 1 mod (q-free part of m).
It then contains the profinite points that are 1 at all primes != q and = r mod q^k at q (q^k || m).
Prints the core classes found, grouped by c = r mod q.  Every class is verified on 3 members exactly.
Families: A1, B2 (only the partner of A1, Statement 4b), A2 (complete for the pairs (e,w)), B3 special
(complete for the pairs (f,w)), A3, B1, B4 with a <= amaxfactor*B (B4: a <= 20000)."""
import sys, pickle
from math import gcd
T = [int(x) for x in sys.argv[1].split(",")]; q = T[-1]; B = int(sys.argv[2]); K = int(sys.argv[3])
AF = int(sys.argv[4]) if len(sys.argv) > 4 else 40


def split(m):
    k = 0
    for p in T:
        while m % p == 0:
            m //= p; k += 1
    return k, m


def tpart(m):
    return m // split(m)[1]


WANT = eval(sys.argv[5]) if len(sys.argv) > 5 else None   # dict p -> allowed residues mod p
TP = sorted(set(5 ** i * q ** j for i in range(0, 7 if 5 in T else 1) for j in range(0, K + 1)) - {1})
if len(T) == 2 and 5 not in T:
    TP = sorted(set(T[0] ** i * q ** j for i in range(0, K + 1) for j in range(0, K + 1)) - {1})


def verify(fam, L3, m, r):
    for i in range(1, 4):
        n = r + m * i
        if fam == "A1":
            e, f, t = L3
            if (e + f) % t: return False
            a = (e + f) // t
            if (n + a) % (5 * e * f): return False
            w = (n + a) // (5 * e * f)
            ok = 5 * e * f * w * t == n * t + e + f
        elif fam == "A2":
            e, w, t = L3; mm = 5 * e * w * t - 1
            if (n * t + e) % mm: return False
            f = (n * t + e) // mm
            ok = 5 * e * f * w * t == n * t + e + f
        elif fam == "A3":
            a, f, w = L3
            if (n + a) % (5 * f * w): return False
            e = (n + a) // (5 * f * w)
            if (e + f) % a: return False
            t = (e + f) // a
            ok = 5 * e * f * w * t == n * t + e + f
        elif fam == "B1":
            a, e, f = L3
            if (n + a) % (5 * e * f) or (e + n * f) % a: return False
            w = (n + a) // (5 * e * f); t = (e + n * f) // a
            ok = 5 * e * f * w * t == n * (t + f) + e
        elif fam == "B2":
            e, f, t = L3
            if (n * (t + f) + e) % (5 * e * f * t): return False
            w = (n * (t + f) + e) // (5 * e * f * t)
            ok = 5 * e * f * w * t == n * (t + f) + e
        elif fam == "B3":
            a, f, w = L3
            if (n + a) % (5 * f * w): return False
            e = (n + a) // (5 * f * w)
            if (e + n * f) % a: return False
            t = (e + n * f) // a
            ok = 5 * e * f * w * t == n * (t + f) + e
        elif fam == "B4":
            a, e, w = L3
            if (n + a) % (5 * e * w): return False
            f = (n + a) // (5 * e * w)
            if (e + n * f) % a: return False
            t = (e + n * f) // a
            ok = 5 * e * f * w * t == n * (t + f) + e
        if not ok or min(e, f, w, t) <= 0: return False
    return True


if len(T) >= 3:      # generic: all products of powers p^i, i <= K, of the primes of T other than 5
    TP = {1}
    for p in T:
        if p != 5: TP = {x * p ** i for x in TP for i in range(K + 1)}
    TP = sorted(TP - {1})
found = {}
nfail = [0]


def report(fam, L3, m, r):
    r %= m
    k, m2 = split(m)
    if k == 0: return
    if (r - 1) % m2: return
    tp = m // m2
    if WANT:
        for p in T:
            if tp % p == 0 and r % p not in WANT[p]: return
    if not verify(fam, L3, m, r):
        nfail[0] += 1
        if nfail[0] < 10: print("VERIFY FAILED", fam, L3, m, r)
        return
    key = (tp, r % tp)
    old = found.get(key)
    if old is None or m < old[2]:
        found[key] = (fam, L3, m, r, m2)


amax = AF * B
for u in range(1, B + 1):
    for v in range(1, B // u + 1):
        P = 5 * u * v; kP, m2 = split(P)
        S = 1 + 5 * u * u * v
        # A1: e=u<=f=v, a | e+f, a = -1 mod m2, class -a mod 5ef;  B2 partner
        if kP and u <= v:
            s = u + v; t = 1
            while t <= s and s // t >= m2 - 1:
                if s % t == 0:
                    a = s // t
                    if (a + 1) % m2 == 0:
                        report("A1", (u, v, t), P, -a)
                        if gcd(a, P) == 1:
                            report("B2", (t, u, v), P, -pow(a, -1, P))
                            report("B2", (t, v, u), P, -pow(a, -1, P))
                t += 1
        # A2: e=u, w=v: class -5e^2w mod m = 5ewt-1 = q^k m2', m2' | 5e^2w+1 = S
        if True:
            for qk in TP:
                if gcd(qk, P) > 1: continue
                for which in (0, 1):
                    if which == 0:
                        mm2 = (-pow(qk, -1, P)) % P
                    else:
                        d = (-qk) % P
                        if d == 0 or S % d: continue
                        mm2 = S // d
                    if mm2 == 0 or S % mm2 or split(mm2)[0]: continue
                    m = qk * mm2
                    if (m + 1) % P: continue
                    report("A2", (u, v, (m + 1) // P), m, -5 * u * u * v)
        # B3 special: f=u, w=v, a | S, a = -1 mod m2, class -a mod 5fw
        if kP:
            s = 1
            lim = S // max(m2 - 1, 1) + 1
            while m2 * s - 1 <= lim and s < 100000:
                a = m2 * s - 1; s += 1
                if a > 0 and S % a == 0:
                    report("B3", (a, u, v), P, -a)
        # A3 (a, f=u, w=v) and B4 (a, e=u, w=v): a = -1 mod m2, q-free part of a divides S
        s = 1
        while m2 * s - 1 <= amax:
            a = m2 * s - 1; s += 1
            if a <= 0: continue
            ka, a2 = split(a)
            if ka + kP == 0 or S % a2: continue
            report("A3", (a, u, v), 5 * a * u * v, -a - 5 * u * u * v)
            if gcd(a, P) == 1 and a <= 20000:
                for f0 in range(a):
                    if (u + P * f0 * f0) % a == 0:
                        report("B4", (a, u, v), P * a, P * f0 - a)
        # B1 (a, e=u, f=v): n = -a mod 5ef, nf = -e mod a; a = -1 mod m2, q-free part of a | e+f
        s = 1
        while m2 * s - 1 <= amax:
            a = m2 * s - 1; s += 1
            if a <= 0: continue
            ka, a2 = split(a)
            if ka + kP == 0 or (u + v) % a2: continue
            c = (v * P) % a; g2 = gcd(c, a)
            if u % g2: continue
            if g2 == a:
                report("B1", (a, u, v), P, -a)
                continue
            i0 = ((-u // g2) * pow(c // g2, -1, a // g2)) % (a // g2)
            report("B1", (a, u, v), P * (a // g2), -a + P * i0)

print("T =", T, "B =", B, "K =", K, "verify failures", nfail[0], "classes", len(found))
pickle.dump(found, open("../search/tmp/core2_%s_%d.pkl" % ("_".join(map(str, T)), B), "wb"))
