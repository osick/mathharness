"""Search for a covering of residue classes by parametric solution families.

Two master identities (all letters positive integers):
  (A)  5*e*f*w*t = n*t + e + f      =>  5/n = 1/(e f w) + 1/(n f w t) + 1/(n e w t)
  (B)  5*e*f*w*t = n*(t+f) + e      =>  5/n = 1/(e f w) + 1/(n f w t) + 1/(e w t)

Families = fix some letters, the others become linear in n on a residue class:
  A1: fix e,f,t (t | e+f), a=(e+f)/t : n = -a mod 5ef,             w = (n+a)/(5ef)
  A2: fix e,w,t, m=5ewt-1            : n*t = -e mod m,             f = (n*t+e)/m
  B1: fix a,e,f                      : n = -a mod 5ef, n*f = -e mod a,
                                        w = (n+a)/(5ef), t = (e+n*f)/a
  B2: fix e,f,t, q=5eft              : n*(t+f) = -e mod q,         w = (n*(t+f)+e)/q
  A3: fix a,f,w                      : e = (n+a)/(5fw), t = (e+f)/a      (A with e,t linear)
  B3: fix a,f,w                      : e = (n+a)/(5fw), t = (e+n*f)/a    (B with e,t linear)
  B4: fix a,e,w                      : f = (n+a)/(5ew), t = (e+n*f)/a    (B with f linear, t quadratic)

Usage: python3 search.py M out.json [B]     (pure Python, no numpy)
A candidate is a class (m, r) with m | M and gcd(r, m) = 1.
"""
import sys, json
from math import gcd
from collections import Counter

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]


def lcm(a, b):
    return a * b // gcd(a, b)


def divs(M):
    D = [d for d in range(1, int(M ** 0.5) + 1) if M % d == 0]
    return sorted(set(D + [M // d for d in D]))


def lin_solutions(A, B, m):
    """all n in [0,m) with A*n = B mod m"""
    g = gcd(A, m)
    if B % g:
        return []
    m1 = m // g
    n0 = (B // g) * pow((A // g) % m1, -1, m1) % m1 if m1 > 1 else 0
    return list(range(n0, m, m1))


def candidates(M, B=3000):
    D = divs(M)
    Dset = set(D)
    cands = {}

    def add(m, r, fam):
        if M % m or gcd(m, r) != 1:
            return
        key = (m, r % m)
        if key not in cands:
            cands[key] = fam

    # A1 and B2 and B1 loop over e,f
    for e in range(1, B + 1):
        for f in range(1, B // e + 1):
            q = 5 * e * f
            if M % q == 0:
                # A1
                if e <= f:
                    for t in range(1, e + f + 1):
                        if (e + f) % t == 0:
                            a = (e + f) // t
                            add(q, -a, ("A1", e, f, t))
                # B1
                for a in D:
                    m = lcm(q, a)
                    n0 = (-a) % q
                    # n = n0 + q j, (q f) j = -(e + n0 f) mod a
                    for j in lin_solutions((q * f) % a, (-(e + n0 * f)) % a, a):
                        if j < m // q:
                            add(m, n0 + q * j, ("B1", a, e, f))
            # B2
            for t in range(1, B // (e * f) + 1):
                qq = 5 * e * f * t
                g = gcd(t + f, qq)
                if e % g or M % (qq // g):
                    continue
                m = qq // g
                sols = lin_solutions((t + f) % qq, (-e) % qq, qq)
                for r in set(s % m for s in sols):
                    add(m, r, ("B2", e, f, t))
    # A3, B3, B4: fix a and two of the letters (u,v) with 5uv*a-ish modulus
    for u in range(1, B + 1):
        for v in range(1, B // u + 1):
            q = 5 * u * v
            if M % q:
                continue
            for a in D:
                if M % lcm(q, a) and M % (q * a // gcd(a, 1 + 5 * u * u * v)):
                    continue
                # A3: (f,w)=(u,v): e=(n+a)/q, t=(e+f)/a ; n = -a - 5f^2 w mod q*a
                if M % (q * a) == 0:
                    add(q * a, -a - 5 * u * u * v, ("A3", a, u, v))
                # B3: (f,w)=(u,v): e=(n+a)/q, t=(e+n f)/a ; e*(1+5f^2w) = 0 mod a
                g = gcd(a, 1 + 5 * u * u * v)
                if M % (q * a // g) == 0:
                    add(q * a // g, -a, ("B3", a, u, v))
                # B3 again with a = g0*a', g0 | S = 1+5f^2w (a need not divide M: only a/gcd(a,S) matters)
                S = 1 + 5 * u * u * v
                if a == D[0] and S <= 2 * 10 ** 8:
                    for g0 in divs(S):
                        if g0 == 1:
                            continue
                        for a1 in D:
                            if M % (q * a1):
                                continue
                            aa = g0 * a1
                            mm = q * aa // gcd(aa, S)
                            if M % mm == 0:
                                add(mm, -aa, ("B3", aa, u, v))
                # B4: (e,w)=(u,v): f=(n+a)/q, t=(e+n f)/a ; e + (q f - a) f = 0 mod a
                if M % (q * a) == 0 and a <= 20000:
                    for f0 in range(a):
                        if (u + (q * f0 - a) * f0) % a == 0:
                            add(q * a, q * f0 - a, ("B4", a, u, v))
    # B2 exhaustively: 5ft | M is necessary; e = d*e2 with d | t+f, e2 | M/(5ft)
    DM = D
    for f in DM:
        if M % (5 * f):
            continue
        for t in DM:
            if M % (5 * f * t):
                continue
            rest = M // (5 * f * t)
            s_ = t + f
            for d in divs(s_):
                for e2 in DM:
                    if rest % e2:
                        continue
                    e = d * e2
                    qq = 5 * e * f * t
                    g = gcd(s_, qq)
                    if e % g or M % (qq // g):
                        continue
                    m = qq // g
                    sols = lin_solutions(s_ % qq, (-e) % qq, qq)
                    for r in set(x % m for x in sols):
                        add(m, r, ("B2", e, f, t))
    # A2: m = 5ewt-1 | M
    for m in D:
        if m % 5 != 4:
            continue
        P = (m + 1) // 5  # e*w*t
        for e in divs(P):
            for t in divs(P // e):
                w = P // e // t
                for r in lin_solutions(t % m, (-e) % m, m):
                    add(m, r, ("A2", e, w, t))
    return cands


def solution(fam, n):
    """return (x,y,z) for n in the class of the family (exact integers), or None"""
    kind = fam[0]
    if kind == "A1":
        _, e, f, t = fam
        a = (e + f) // t
        w, rem = divmod(n + a, 5 * e * f)
        if rem: return None
        return (e * f * w, n * f * w * t, n * e * w * t)
    if kind == "A2":
        _, e, w, t = fam
        f, rem = divmod(n * t + e, 5 * e * w * t - 1)
        if rem: return None
        return (e * f * w, n * f * w * t, n * e * w * t)
    if kind == "B1":
        _, a, e, f = fam
        w, rem = divmod(n + a, 5 * e * f)
        t, rem2 = divmod(e + n * f, a)
        if rem or rem2: return None
        return (e * f * w, n * f * w * t, e * w * t)
    if kind == "A3":
        _, a, f, w = fam
        e, rem = divmod(n + a, 5 * f * w)
        t, rem2 = divmod(e + f, a)
        if rem or rem2: return None
        return (e * f * w, n * f * w * t, n * e * w * t)
    if kind == "B3":
        _, a, f, w = fam
        e, rem = divmod(n + a, 5 * f * w)
        t, rem2 = divmod(e + n * f, a)
        if rem or rem2: return None
        return (e * f * w, n * f * w * t, e * w * t)
    if kind == "B4":
        _, a, e, w = fam
        f, rem = divmod(n + a, 5 * e * w)
        t, rem2 = divmod(e + n * f, a)
        if rem or rem2: return None
        return (e * f * w, n * f * w * t, e * w * t)
    if kind == "B2":
        _, e, f, t = fam
        w, rem = divmod(n * (t + f) + e, 5 * e * f * t)
        if rem: return None
        return (e * f * w, n * f * w * t, e * w * t)


def check(m, r, fam):
    for k in range(0, 6):
        n = m * k + r
        if n < 2:
            continue
        s = solution(fam, n)
        assert s is not None, (m, r, fam, n)
        x, y, z = s
        assert x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y), (m, r, fam, n)


def cover(M, cands):
    base = bytearray(M)
    for p in PRIMES:
        if M % p == 0:
            base[::p] = b"\x01" * len(range(0, M, p))
    cov = bytearray(base)
    chosen = []
    for (m, r) in sorted(cands):
        sl = cov[r::m]
        if 0 in sl:
            chosen.append((m, r))
            cov[r::m] = b"\x01" * len(sl)
    cnt = [0] * M
    for (m, r) in chosen:
        for i in range(r, M, m):
            cnt[i] += 1
    final = []
    for (m, r) in sorted(chosen, reverse=True):
        if all(cnt[i] >= 2 or base[i] for i in range(r, M, m)):
            for i in range(r, M, m):
                cnt[i] -= 1
        else:
            final.append((m, r))
    final.sort()
    unc = [i for i in range(M) if not cov[i]]
    return final, unc


if __name__ == "__main__":
    M = int(sys.argv[1])
    B = int(sys.argv[3]) if len(sys.argv) > 3 else 3000
    cands = candidates(M, B)
    print("candidates", len(cands), file=sys.stderr)
    final, unc = cover(M, cands)
    for (m, r) in final:
        check(m, r, cands[(m, r)])
    print("M", M, "chosen", len(final), "uncovered", len(unc), unc[:50])
    out = [dict(m=m, r=r, fam=cands[(m, r)]) for (m, r) in final]
    json.dump(out, open(sys.argv[2], "w"))
    print(sorted(Counter(m for m, r in final).items()))
    print(sorted(Counter(cands[k][0] for k in final).items()))
