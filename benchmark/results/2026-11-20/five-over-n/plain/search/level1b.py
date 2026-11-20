# Session 5.  COMPLETE list of the level-1 19-core classes of the families B1 and B4
# (result.md Statement 13).  Candidates come from parametrisations with PROVED bounds;
# every candidate is tested from the definition of the family (function core_residues).
import sys
from math import gcd

q = 19


def split(P):
    k = 0
    while P % q == 0:
        P //= q
        k += 1
    return k, P


def core_residues(inS, P):
    """S = set of n with inS(n), periodic mod P.  Returns the set of c in 2..q-1 such that
    all n = 1 mod (q-free part of P), n = c mod q lie in S (<=> there is a level-1 core class in S
    with residue c mod q)."""
    k, P2 = split(P)
    if k == 0:
        return set()
    qk = q ** k
    inv = pow(P2, -1, qk)
    res = set()
    for c in range(2, q):
        ok = True
        for h in range(q ** (k - 1)):
            rho = c + q * h
            n = 1 + P2 * (((rho - 1) * inv) % qk)
            if n == 1:
                n += P
            if not inS(n):
                ok = False
                break
        if ok:
            res.add(c)
    return res


def divisors(K):
    ds = []
    d = 1
    while d * d <= K:
        if K % d == 0:
            ds.append(d)
            if d * d != K:
                ds.append(K // d)
        d += 1
    return ds


def b1_test(a, e, f):
    P = 5 * e * f * a

    def inS(n):
        return (n + a) % (5 * e * f) == 0 and (e + n * f) % a == 0
    return core_residues(inS, P)


def b4_test(a, e, w):
    P = 5 * e * w * a

    def inS(n):
        if (n + a) % (5 * e * w):
            return False
        f = (n + a) // (5 * e * w)
        return (e + n * f) % a == 0
    return core_residues(inS, P)


found = {'B1': {}, 'B4': {}}

# ---- B1 (a, e, f).  Proved necessary: a = 19^l a', a' | e+f, 5ef = 19^i M', M' | a+1, (i,l) in
# {(1,0),(0,1),(1,1)}; with u = (e+f)/a', s = (a+1)/M':  u (5efs - 19^i) = 19^(i+l) (e+f);
# for e <= f: es <= 148 and D = 5efs - 19^i divides 19^(i+l) (5 e^2 s + 19^i).
pairs = set()
for (i, l) in ((1, 0), (0, 1), (1, 1)):
    Pp, R = q ** i, q ** (i + l)
    for e in range(1, 149):
        for s in range(1, 148 // e + 1):
            K = R * (5 * e * e * s + Pp)
            for D in divisors(K):
                if (D + Pp) % (5 * e * s) == 0:
                    f = (D + Pp) // (5 * e * s)
                    pairs.add((e, f))
                    pairs.add((f, e))
print('B1 candidate pairs (e,f):', len(pairs), 'max letter', max(max(p) for p in pairs))
for (e, f) in sorted(pairs):
    for a in divisors(q * (e + f)):
        for c in b1_test(a, e, f):
            found['B1'].setdefault(c, []).append((a, e, f))

# ---- B4 (a, e, w).  Proved necessary: gcd(a, 5ew) = 1, a | 76 (1 + 5 e^2 w), 5ew | 19 (a+1).
# With N = 5ew, 19(a+1) = N i1, a b = 76 (1 + 5e^2 w), 19 (b + 76) = N i2:
#   e (5 w i1 i2 - 27436) = 1444 i1 + 19 i2.
candB4 = set()


def tryB4(w, i1, i2):
    D = 5 * w * i1 * i2 - 27436
    if D < 1:
        return
    num = 1444 * i1 + 19 * i2
    if num % D:
        return
    e = num // D
    N = 5 * e * w
    if (N * i1) % 19:
        return
    a = (N * i1 - 19) // 19
    if a < 1 or (76 * (1 + 5 * e * e * w)) % a:
        return
    candB4.add((a, e, w))


# (I) w i1 <= 3: i2 <= 122740 / (w i1)
for w in range(1, 4):
    for i1 in range(1, 3 // w + 1):
        for i2 in range(1, 122740 // (w * i1) + 1):
            tryB4(w, i1, i2)
# (II) w i2 <= 288: D = 5 w i1 i2 - 27436 divides 95 w i2^2 + 39617584
for w in range(1, 289):
    for i2 in range(1, 288 // w + 1):
        K = 95 * w * i2 * i2 + 39617584
        for D in divisors(K):
            if (D + 27436) % (5 * w * i2) == 0:
                tryB4(w, (D + 27436) // (5 * w * i2), i2)
# (III) w i1 >= 4, w i2 >= 289: (5 w i1 - 19)(5 w i2 - 1444) <= 27436 (5w + 1), w <= 5779
for w in range(1, 5780):
    B = 27436 * (5 * w + 1)
    i2min = -(-289 // w)
    i1 = -(-4 // w)
    while (5 * w * i1 - 19) * (5 * w * i2min - 1444) <= B:
        i2 = i2min
        while (5 * w * i1 - 19) * (5 * w * i2 - 1444) <= B:
            tryB4(w, i1, i2)
            i2 += 1
        i1 += 1
print('B4 candidates (a,e,w):', len(candB4))
for (a, e, w) in sorted(candB4):
    if gcd(a, 5 * e * w) != 1:
        continue
    for c in b4_test(a, e, w):
        found['B4'].setdefault(c, []).append((a, e, w))

# ---- cross-check against a direct search with small letters (independent of the parametrisations)
def qfree(x):
    while x % q == 0:
        x //= q
    return x


if '-nocheck' not in sys.argv:
    dB1, dB4 = set(), set()
    for e in range(1, 31):
        for f in range(1, 31):
            M2 = qfree(5 * e * f)
            a = M2 - 1
            while a <= 6000:
                if a >= 1 and b1_test(a, e, f):
                    dB1.add((a, e, f))
                a += M2
    for e in range(1, 41):
        for w in range(1, 41):
            M2 = qfree(5 * e * w)
            a = M2 - 1
            while a <= 20000:
                if a >= 1 and b4_test(a, e, w):
                    dB4.add((a, e, w))
                a += M2
    hB1 = set(x for v in found['B1'].values() for x in v)
    hB4 = set(x for v in found['B4'].values() for x in v)
    print('cross-check B1 direct', len(dB1), 'missing in parametrised list:', sorted(dB1 - hB1)[:10])
    print('cross-check B4 direct', len(dB4), 'missing in parametrised list:', sorted(dB4 - hB4)[:10])

allc = set()
for fam in ('B1', 'B4'):
    d = found[fam]
    print(fam, 'letter triples:', sum(len(v) for v in d.values()), 'residues c mod', q, ':', sorted(d))
    allc |= set(d)
    if '-v' in sys.argv:
        for c in sorted(d):
            print('   ', c, d[c])
print('residues hit by B1, B4:', sorted(allc))
