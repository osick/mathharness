#!/usr/bin/env python3
# Referee checks for Statement 21 (pure Python).
import sys, time
from math import gcd
from fractions import Fraction as Fr

T0 = time.time()

def divisors(m):
    return [q for q in range(1, m + 1) if m % q == 0]

def red(b, d):
    g = 1
    q = 2
    while q * q <= d:
        while d % (q * q) == 0:
            d //= q * q
            g *= q
        q += 1
    return b * g, d

# integer family sets (hypotheses as defined at the top of Statement 21)
def II3(n, b, c, d): return (c * n + b) % (5 * b * c * d - 1) == 0
def I1(n, a, b, e): return (a + b) % e == 0 and (n * e + 1) % (5 * a * b) == 0
def I2(n, b, d, e): return (5 * b * b * d + 1) % e == 0 and (n * e + 1) % (5 * b * d) == 0
def IIabe(n, a, b, e): return (a + b) % e == 0 and (n + e) % (5 * a * b) == 0
def IIbde(n, b, d, e): return (n + e + 5 * b * b * d) % (5 * b * d * e) == 0
def Ibck(n, b, c, k): return (n + k) % (5 * b * c) == 0 and (c + b * n) % k == 0
def Icdk(n, c, d, k):
    return (n + k) % (5 * c * d) == 0 and (c + ((n + k) // (5 * c * d)) * n) % k == 0

# ---------- T3: formulas of the proof against (abd, acdn, bcdn) / (abdn, acd, bcd)
def t3():
    bad = 0
    for n in range(1, 40):
        for p in range(1, 5):
            for q in range(1, 5):
                for s in range(1, 5):
                    n_ = Fr(n)
                    # family 1: a=p,b=q,e=s, c=(a+b)/e (rational is fine for the identity)
                    a, b, e = Fr(p), Fr(q), Fr(s); c = (a + b) / e; d = (n_ + e) / (5 * a * b)
                    x = (n_ + e) / 5
                    bad += (a*b*d, a*c*d*n_, b*c*d*n_) != (x, c*n_*x/b, c*n_*x/a)
                    # family 3: b=p,d=q,e=s
                    b, d, e = Fr(p), Fr(q), Fr(s); a = (n_ + e) / (5*b*d); c = (a + b) / e
                    f = e + 5*b*b*d
                    bad += (a*b*d, a*c*d*n_, b*c*d*n_) != ((n_+e)/5, n_*(n_+e)*(n_+f)/(25*b*b*d*e), n_*(n_+f)/(5*e))
                    C = (n_ + f) / (5 * e)
                    bad += ((n_+e)/5 != e*C - b*b*d) or (a*c*d*n_ != n_*((n_+e)/5)*C/(b*b*d))
                    # family 4: a=p,b=q,e=s
                    a, b, e = Fr(p), Fr(q), Fr(s); c = (a + b) / e; d = (n_*e + 1) / (5*a*b)
                    bad += (a*b*d*n_, a*c*d, b*c*d) != (n_*(n_*e+1)/5, c*(n_*e+1)/(5*b), c*(n_*e+1)/(5*a))
                    # family 5: b=p,c=q,k=s
                    b, c, k = Fr(p), Fr(q), Fr(s); d = (n_ + k) / (5*b*c); e = (1 + 5*b*b*d) / k; a = c*e - b
                    V = (n_ + k) / 5
                    bad += a != (c + b*n_) / k
                    bad += (a*b*d*n_, a*c*d, b*c*d) != ((c+b*n_)*V*n_/(c*k), (c+b*n_)*V/(b*k), V)
                    bad += 5*a*b*d != n_*e + 1
                    # family 6: b=p,d=q,e=s, k=(1+5b^2d)/e
                    b, d, e = Fr(p), Fr(q), Fr(s); k = (1 + 5*b*b*d) / e; c = (n_ + k) / (5*b*d); a = c*e - b
                    U = (e*n_ + 1) / 5; V = (n_ + k) / 5
                    bad += (a*b*d*n_, a*c*d, b*c*d) != (n_*U, U*V/(b*b*d), V)
                    bad += (e*V != U + b*b*d) or (5*a*b*d != n_*e + 1)
                    # family 7: c=p,d=q,k=s
                    c, d, k = Fr(p), Fr(q), Fr(s); b = (n_ + k) / (5*c*d); e = (1 + 5*b*b*d) / k; a = c*e - b
                    V = (n_ + k) / 5; y = (c*c*d + n_*V) / k
                    bad += (a*b*d*n_, a*c*d, b*c*d) != (y*n_*V/(c*c*d), y, V)
                    bad += 5*a*b*d != n_*e + 1
                    # family 2: b=p,c=q,d=s
                    b, c, d = Fr(p), Fr(q), Fr(s); m = 5*b*c*d - 1; a = (c*n_ + b)/m; e = (n_ + 5*b*b*d)/m
                    bad += (5*a*b*d != n_ + e) or (c*e != a + b)
    print("T3 formula mismatches:", bad)

# ---------- exact integrality sets of the rational formulas; D = period
def fam_sets(B, B3):
    out = []
    R = range(1, B + 1)
    for p in R:
        for q in R:
            for s in range(1, B3 + 1):
                # 1: a=p,b=q,e=s
                if (p + q) % s == 0 and gcd(p, q) == 1:
                    a, b, e = p, q, s; c = (a + b) // e
                    ok = lambda n, a=a, b=b, e=e, c=c: (n+e) % 5 == 0 and (c*n*(n+e)) % (5*b) == 0 and (c*n*(n+e)) % (5*a) == 0
                    out.append((1, (a, b, e), 5*a*b, ok, lambda n, a=a, b=b, e=e: IIabe(n, a, b, e), None))
                # 2: b=p,c=q,d=s
                if s <= B:
                    b, c, d = p, q, s; m = 5*b*c*d - 1
                    ok = lambda n, b=b, c=c, d=d, m=m: ((c*n+b)*b*d) % m == 0 and ((c*n+b)*c*d*n) % m == 0 and (n + 5*b*b*d) % m == 0
                    out.append((2, (b, c, d), m, ok, lambda n, b=b, c=c, d=d: II3(n, b, c, d), None))
                # 3: b=p,d=q,e=s
                if gcd(p, s) == 1:
                    b, d, e = p, q, s; f = e + 5*b*b*d
                    ok = lambda n, b=b, d=d, e=e, f=f: (n+e) % 5 == 0 and (n*(n+f)) % (5*e) == 0 and (n*(n+e)*(n+f)) % (25*b*b*d*e) == 0
                    b2, d2 = red(b, d)
                    out.append((3, (b, d, e), 25*b*b*d*e, ok, lambda n, b2=b2, d2=d2, e=e: IIbde(n, b2, d2, e), None))
                # 4: a=p,b=q,e=s
                if (p + q) % s == 0 and gcd(p, q) == 1:
                    a, b, e = p, q, s; c = (a + b) // e
                    ok = lambda n, a=a, b=b, e=e, c=c: (n*(n*e+1)) % 5 == 0 and (c*(n*e+1)) % (5*b) == 0 and (c*(n*e+1)) % (5*a) == 0
                    out.append((4, (a, b, e), 5*a*b, ok, lambda n, a=a, b=b, e=e: I1(n, a, b, e), None))
                # 5: b=p,c=q,k=s
                if gcd(p, q) == 1:
                    b, c, k = p, q, s
                    ok = lambda n, b=b, c=c, k=k: (n+k) % 5 == 0 and ((c+b*n)*(n+k)) % (5*b*k) == 0 and ((c+b*n)*(n+k)*n) % (5*c*k) == 0
                    out.append((5, (b, c, k), 5*b*c*k, ok, lambda n, b=b, c=c, k=k: Ibck(n, b, c, k), gcd(k, 5*b*c)))
                # 6: b=p,d=q,e=s with e | 1+5b^2d
                if (1 + 5*p*p*q) % s == 0:
                    b, d, e = p, q, s; k = (1 + 5*b*b*d) // e
                    ok = lambda n, b=b, d=d, e=e, k=k: (n+k) % 5 == 0 and (n*(e*n+1)) % 5 == 0 and ((e*n+1)*(n+k)) % (25*b*b*d) == 0
                    b2, d2 = red(b, d)
                    out.append((6, (b, d, e), 25*b*b*d, ok, lambda n, b2=b2, d2=d2, e=e: I2(n, b2, d2, e), None))
                # 7: c=p,d=q,k=s
                c, d, k = p, q, s
                ok = lambda n, c=c, d=d, k=k: (n+k) % 5 == 0 and (5*c*c*d + n*(n+k)) % (5*k) == 0 and ((5*c*c*d + n*(n+k))*n*(n+k)) % (25*k*c*c*d) == 0
                c2, d2 = red(c, d)
                out.append((7, (c, d, k), 25*k*c*c*d, ok, lambda n, c2=c2, d2=d2, k=k: Icdk(n, c2, d2, k), gcd(k, 5*c2*d2)))
    return out

def t6(B, B3):
    stats = {i: [0, 0, 0, 0] for i in range(1, 8)}  # classes, odd violations, classes with even n outside F, gcd violations
    examples = []
    for fam, par, D, ok, inF, gg in fam_sets(B, B3):
        N = 2 * D
        I = [False] + [ok(n) for n in range(1, N + 1)]
        if not any(I):
            continue
        Fm = [False] + [inF(n) for n in range(1, N + 1)]
        for M in divisors(D):
            for r in range(1, M + 1):
                if gcd(r, M) != 1:
                    continue
                if all(I[n] for n in range(r, N + 1, M)):
                    st = stats[fam]
                    st[0] += 1
                    vo = [n for n in range(r, N + 1, M) if n % 2 == 1 and not Fm[n]]
                    ve = [n for n in range(r, N + 1, M) if n % 2 == 0 and not Fm[n]]
                    if vo:
                        st[1] += 1
                        if len(examples) < 10:
                            examples.append((fam, par, r, M, vo[:3]))
                    if ve:
                        st[2] += 1
                        if fam in (2, 4, 6) and len(examples) < 10:
                            examples.append((fam, par, r, M, 'even', ve[:3]))
                    if gg is not None and gg != 1:
                        st[3] += 1
    print("T6 (exact, constants<=%d, third<=%d): fam: [classes, odd-violations, classes-with-even-outside, gcd-violations]" % (B, B3))
    for i in range(1, 8):
        print("   ", i, stats[i])
    print("    examples of violations:", examples)

# ---------- T4: 2-adic period of I-cdk
def t4():
    bad = 0; nontight = 0; cnt = 0
    for c in range(1, 4):
        for d in range(1, 4):
            for k in range(1, 200):
                if gcd(k, 5 * c * d) != 1:
                    continue
                j = 0
                while k % (2 ** (j + 1)) == 0:
                    j += 1
                mu = [0, 1, 1, 1][j] if j <= 3 else j - 1
                pred = 5 * c * d * (k // 2 ** j) * 2 ** mu
                m = 5 * c * d * k
                N = 2 * m
                S = [False] + [Icdk(n, c, d, k) for n in range(1, N + 1)]
                # consistency with Statement 9(d)
                for n in range(1, N + 1):
                    alt = (n + k) % (5*c*d) == 0 and (n*n + 5*c*c*d) % k == 0
                    if alt != S[n]:
                        bad += 1
                for rho in range(1, m + 1):
                    if not S[rho] or gcd(rho, 2 * m) != 1:
                        continue
                    cnt += 1
                    gmin = None
                    for g in divisors(N):
                        if all(S[n] for n in range(rho % g if rho % g else g, N + 1, g)):
                            gmin = g
                            break
                    if gmin % pred != 0:
                        bad += 1
                        print("  T4 VIOLATION", c, d, k, rho, gmin, pred)
                    elif gmin != pred:
                        nontight += 1
    print("T4 I-cdk period: classes tested", cnt, "violations", bad, "non-tight", nontight)

# ---------- T5: six families are a single class mod nominal modulus (when non-empty)
def t5():
    worst = {}
    for p in range(1, 7):
        for q in range(1, 7):
            for s in range(1, 13):
                for name, fn, m, cond in (
                    ("II3", lambda n: II3(n, p, q, s), 5*p*q*s - 1, True),
                    ("I1", lambda n: I1(n, p, q, s), 5*p*q, True),
                    ("I2", lambda n: I2(n, p, q, s), 5*p*q, True),
                    ("IIabe", lambda n: IIabe(n, p, q, s), 5*p*q, True),
                    ("IIbde", lambda n: IIbde(n, p, q, s), 5*p*q*s, True),
                    ("Ibck(gcd=1)", lambda n: Ibck(n, p, q, s), 5*p*q*s, gcd(s, 5*p*q) == 1),
                    ("Ibck(gcd>1)", lambda n: Ibck(n, p, q, s), 5*p*q*s, gcd(s, 5*p*q) != 1),
                ):
                    if not cond:
                        continue
                    cnt = sum(1 for n in range(1, m + 1) if fn(n))
                    per = all(fn(n) == fn(n + m) for n in range(1, m + 1))
                    w = worst.setdefault(name, [0, True, None])
                    if cnt > w[0]:
                        w[0] = cnt; w[2] = (p, q, s)
                    w[1] = w[1] and per
    print("T5 max #classes mod nominal modulus, periodic?, params:", worst)

# ---------- T8: is 'odd' necessary?  look for class r mod M (M odd, 5|M) with a polynomial solution
# but no integer family set containing the whole class (exhaustive: nominal modulus must divide M).
def covered(r, M):
    ns = [r, r + M, r + 2 * M]
    dv = divisors(M)
    for m in dv:
        if m % 5 == 4:
            t = (m + 1) // 5
            for b in divisors(t):
                for c in divisors(t // b):
                    d = t // (b * c)
                    if all(II3(n, b, c, d) for n in ns):
                        return ("II3", b, c, d)
    for q in dv:
        if q % 5:
            continue
        w = q // 5
        for a in divisors(w):
            b = w // a
            for e in divisors(a + b):
                if all(I1(n, a, b, e) for n in ns):
                    return ("I1", a, b, e)
                if all(IIabe(n, a, b, e) for n in ns):
                    return ("IIabe", a, b, e)
            # here a=b_, b=d_ for I2 / II-bde / I-bck(b,c) / I-cdk(c,d)
            for e in divisors(5 * a * a * b + 1):
                if all(I2(n, a, b, e) for n in ns):
                    return ("I2", a, b, e)
            for e in divisors(M // q):
                if all(IIbde(n, a, b, e) for n in ns):
                    return ("IIbde", a, b, e)
                if all(Ibck(n, a, b, e) for n in ns):
                    return ("Ibck", a, b, e)
                if all(Icdk(n, a, b, e) for n in ns):
                    return ("Icdk", a, b, e)
    return None

def t8(Mmax, B, B3):
    fams = [f for f in fam_sets(B, B3) if f[0] in (1, 3, 5, 7)]
    found = []
    tested = 0
    for fam, par, D, ok, inF, gg in fams:
        if D > 40000:
            continue
        N = 2 * D
        I = [False] + [ok(n) for n in range(1, N + 1)]
        if not any(I):
            continue
        for M in divisors(D):
            if M % 2 == 0 or M > Mmax:
                continue
            for r in range(1, M + 1):
                if gcd(r, M) != 1:
                    continue
                if all(I[n] for n in range(r, N + 1, M)):
                    tested += 1
                    cv = covered(r, M)
                    if cv is None:
                        found.append((r, M, fam, par))
    seen = {}
    for r, M, fam, par in found:
        seen.setdefault((r, M), (fam, par))
    print("T8: odd-modulus classes with polynomial solution tested:", tested)
    print("T8: classes with NO integer family set containing the whole class:", len(seen))
    for key in sorted(seen, key=lambda z: (z[1], z[0]))[:12]:
        print("    r mod M =", key, " via family", seen[key])
    print("T8: covered(2,5) =", covered(2, 5), " covered(4,5) =", covered(4, 5), " covered(3,5) =", covered(3, 5))

if __name__ == "__main__":
    t3()
    print("time", round(time.time() - T0, 1))
    t5()
    print("time", round(time.time() - T0, 1))
    t4()
    print("time", round(time.time() - T0, 1))
    t8(400, 6, 12)
    print("time", round(time.time() - T0, 1))
    t6(4, 12)
    print("time", round(time.time() - T0, 1))
