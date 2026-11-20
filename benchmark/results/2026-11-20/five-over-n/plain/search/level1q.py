# Session 5.  Level-1 q-core classes of all seven families for an odd prime q != 5
# (general-q version of level1.py / level1b.py; bounds as in result.md Statement 13 with 19 -> q).
# usage: python3 level1q.py q [-v]
import sys
from math import gcd

q = int(sys.argv[1])
assert q % 2 == 1 and q != 5
q2, q3, q4, q5 = q * q, q ** 3, q ** 4, q ** 5


def vq(m):
    k = 0
    while m % q == 0:
        m //= q
        k += 1
    return k


def is_core1(m, r):
    return vq(m) == 1 and (r - 1) % (m // q) == 0 and r % q not in (0, 1)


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


def core_residues(inS, P):
    k = vq(P)
    P2 = P // q ** k
    if k == 0:
        return set()
    qk = q ** k
    inv = pow(P2, -1, qk)
    res = set()
    for c in range(2, q):
        ok = True
        for h in range(q ** (k - 1)):
            n = 1 + P2 * (((c + q * h - 1) * inv) % qk)
            if not inS(n):
                ok = False
                break
        if ok:
            res.add(c)
    return res


found = {}


def add(fam, letters, c):
    found.setdefault(fam, {}).setdefault(c, set()).add(letters)


# ---- A1 / B2
emax = 3 * q // 5
for e in range(1, emax + 1):
    fmax = q * e + (q2 + q) // 5
    for f in range(e, fmax + 1):
        s = e + f
        m = 5 * e * f
        if vq(m) != 1:
            continue
        for t in divisors(s):
            a = s // t
            r = (-a) % m
            if is_core1(m, r):
                add('A1', (e, f, t), r % q)
                add('B2', (t, e, f), pow(r, -1, q))

# ---- A2
for e in range(1, (2 * q + 1) // 5 + 1):
    for w in range(1, (2 * q + 1) // (5 * e) + 1):
        for t in range(e, q * e + (q + 1) // 5 + 1):
            m = 5 * e * w * t - 1
            if m % q:
                continue
            r = (-e * pow(t, -1, m)) % m
            if is_core1(m, r):
                add('A2', (e, w, t), r % q)
                add('A2', (t, w, e), pow(r, -1, q))

# ---- B3
for w in range(1, (q2 + 2 * q) // 5 + 1):
    for j in range(1, (q2 + 2 * q) // (5 * w) + 1):
        if 5 * w * j > 2 * q:
            jmax = q2 // (5 * w * j - 2 * q)
        else:
            jmax = (q * (5 * w * j * j + q2) + q2) // (5 * w * j)
        for j2 in range(j, jmax + 1):
            D = 5 * w * j * j2 - q2
            if D < 1 or (q * (j + j2)) % D:
                continue
            f = q * (j + j2) // D
            if (5 * f * w) % q:
                continue
            N = 5 * f * w // q
            a, a2 = j * N - 1, j2 * N - 1
            if a < 1 or a * a2 != 1 + 5 * f * f * w:
                continue
            m = 5 * f * w
            for x in (a, a2):
                if is_core1(m, (-x) % m):
                    add('B3', (x, f, w), (-x) % q)


# ---- A3:  f (5 w i i' - q^3) = q^2 i + q i'
def tryA3(w, i, i2):
    D = 5 * w * i * i2 - q3
    if D < 1:
        return
    num = q2 * i + q * i2
    if num % D:
        return
    f = num // D
    N = 5 * f * w
    if (N * i) % q:
        return
    a = (N * i - q) // q
    if a < 1:
        return
    m = 5 * a * f * w
    r = (-a - 5 * f * f * w) % m
    if is_core1(m, r):
        add('A3', (a, f, w), r % q)


for w in range(1, q // 5 + 1):                       # (I) 5wi <= q
    for i in range(1, q // (5 * w) + 1):
        for i2 in range(1, (5 * q2 * w * i * i + q4 + q3) // (5 * w * i) + 1):
            tryA3(w, i, i2)
for w in range(1, q2 // 5 + 1):                      # (II) 5wi' <= q^2
    for i2 in range(1, q2 // (5 * w) + 1):
        K = 5 * q * w * i2 * i2 + q5
        for D in divisors(K):
            if (D + q3) % (5 * w * i2) == 0:
                tryA3(w, (D + q3) // (5 * w * i2), i2)
for w in range(1, (q + q2 + q3) // 5 + 1):           # (III)
    B = q3 * (5 * w + 1)
    i0 = q // (5 * w) + 1
    i20 = q2 // (5 * w) + 1
    i = i0
    while (5 * w * i - q) * (5 * w * i20 - q2) <= B:
        i2 = i20
        while (5 * w * i - q) * (5 * w * i2 - q2) <= B:
            tryA3(w, i, i2)
            i2 += 1
        i += 1


# ---- B1
def b1_test(a, e, f):
    def inS(n):
        return (n + a) % (5 * e * f) == 0 and (e + n * f) % a == 0
    return core_residues(inS, 5 * e * f * a)


pairs = set()
for (i, l) in ((1, 0), (0, 1), (1, 1)):
    Pp, R = q ** i, q ** (i + l)
    lim = (2 * R + Pp) // 5
    for e in range(1, lim + 1):
        for s in range(1, lim // e + 1):
            K = R * (5 * e * e * s + Pp)
            for D in divisors(K):
                if (D + Pp) % (5 * e * s) == 0:
                    f = (D + Pp) // (5 * e * s)
                    pairs.add((e, f))
                    pairs.add((f, e))
for (e, f) in sorted(pairs):
    if vq(5 * e * f) > 1:
        continue
    M2 = 5 * e * f // q ** vq(5 * e * f)
    for a in divisors(q * (e + f)):
        if (a + 1) % M2:
            continue
        for c in b1_test(a, e, f):
            add('B1', (a, e, f), c)


# ---- B4:  e (5 w i1 i2 - 4 q^3) = 4 q^2 i1 + q i2
def b4_test(a, e, w):
    def inS(n):
        if (n + a) % (5 * e * w):
            return False
        f = (n + a) // (5 * e * w)
        return (e + n * f) % a == 0
    return core_residues(inS, 5 * e * w * a)


candB4 = set()


def tryB4(w, i1, i2):
    D = 5 * w * i1 * i2 - 4 * q3
    if D < 1:
        return
    num = 4 * q2 * i1 + q * i2
    if num % D:
        return
    e = num // D
    N = 5 * e * w
    if (N * i1) % q:
        return
    a = (N * i1 - q) // q
    if a < 1 or (4 * q * (1 + 5 * e * e * w)) % a or gcd(a, N) != 1:
        return
    candB4.add((a, e, w))


for w in range(1, q // 5 + 1):                       # (I) 5 w i1 <= q
    for i1 in range(1, q // (5 * w) + 1):
        for i2 in range(1, (20 * q2 * w * i1 * i1 + 4 * q4 + 4 * q3) // (5 * w * i1) + 1):
            tryB4(w, i1, i2)
for w in range(1, 4 * q2 // 5 + 1):                  # (II) 5 w i2 <= 4 q^2
    for i2 in range(1, 4 * q2 // (5 * w) + 1):
        K = 5 * q * w * i2 * i2 + 16 * q5
        for D in divisors(K):
            if (D + 4 * q3) % (5 * w * i2) == 0:
                tryB4(w, (D + 4 * q3) // (5 * w * i2), i2)
for w in range(1, (q + 4 * q2 + 4 * q3) // 5 + 1):   # (III)
    B = 4 * q3 * (5 * w + 1)
    i10 = q // (5 * w) + 1
    i20 = 4 * q2 // (5 * w) + 1
    i1 = i10
    while (5 * w * i1 - q) * (5 * w * i20 - 4 * q2) <= B:
        i2 = i20
        while (5 * w * i1 - q) * (5 * w * i2 - 4 * q2) <= B:
            tryB4(w, i1, i2)
            i2 += 1
        i1 += 1
for (a, e, w) in sorted(candB4):
    for c in b4_test(a, e, w):
        add('B4', (a, e, w), c)

allc = set()
for fam in ('A1', 'B2', 'A2', 'B3', 'A3', 'B1', 'B4'):
    d = found.get(fam, {})
    print('q =', q, fam, 'triples:', sum(len(v) for v in d.values()), 'residues:', sorted(d))
    allc |= set(d)
    if '-v' in sys.argv:
        for c in sorted(d):
            print('   ', c, sorted(d[c]))
print('q =', q, 'residues with a level-1 core class:', sorted(allc))
print('q =', q, 'RESIDUES WITHOUT (other than 0, 1):', sorted(set(range(2, q)) - allc))
