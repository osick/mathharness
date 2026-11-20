# Session 5.  COMPLETE list of the level-1 19-core classes of the families A1, B2, A2, B3, A3
# (result.md Statement 13).  A class (m, r) is a level-1 q-core class if q || m and r = 1 mod m/q.
# The loop bounds are the ones PROVED in Statement 13; every hit is re-tested from the definition.
# usage: python3 level1.py [q]      (bounds below are derived for q = 19 only)
import sys
from math import gcd

q = 19


def vq(m):
    k = 0
    while m % q == 0:
        m //= q
        k += 1
    return k


def is_core1(m, r):
    return vq(m) == 1 and (r - 1) % (m // q) == 0


found = {}   # family -> {c: [(letters, m, r)]}


def add(fam, letters, m, r):
    r %= m
    assert is_core1(m, r)
    found.setdefault(fam, {}).setdefault(r % q, []).append((letters, m, r))


# ---- A1 (e, f, t), a = (e+f)/t, class -a mod 5ef.  Proved: min(e,f) <= 11, max(e,f) <= 285.
for e in range(1, 286):
    for f in range(1, 286):
        if min(e, f) > 11:
            continue
        s = e + f
        for t in range(1, s + 1):
            if s % t:
                continue
            a = s // t
            m = 5 * e * f
            r = (-a) % m
            if is_core1(m, r):
                add('A1', (e, f, t), m, r)
                # B2 with letters (t, e, f) has the inverse class (Statement 4b/12b)
                if gcd(a, m) == 1:
                    add('B2', (t, e, f), m, pow(a, -1, m) * -1)

# ---- A2 (e, w, t), m = 5ewt - 1, class -e/t mod m.  Proved: min(e,t)*w <= 7, max(e,t) <= 137.
for e in range(1, 141):
    for t in range(1, 141):
        for w in range(1, 8):
            if min(e, t) * w > 7:
                continue
            m = 5 * e * w * t - 1
            r = (-e * pow(t, -1, m)) % m
            if is_core1(m, r):
                add('A2', (e, w, t), m, r)

# ---- B3 (a, f, w) with a | S = 1 + 5 f^2 w, class -a mod 5fw.
# Proved: a = jN - 1, S/a = j'N - 1, N = 5fw/19, f (5 w j j' - 361) = 19 (j + j'),
# and for j <= j': wj <= 79; j' <= 361/(5wj - 38) if 5wj >= 39, else j' <= 2375.
for w in range(1, 80):
    for j in range(1, 80 // w + 1):
        if 5 * w * j >= 39:
            jmax = 361 // (5 * w * j - 38)
        else:
            jmax = 2375
        for j2 in range(j, jmax + 1):
            D = 5 * w * j * j2 - 361
            if D < 1 or (19 * (j + j2)) % D:
                continue
            f = 19 * (j + j2) // D
            if (5 * f * w) % 19:
                continue
            N = 5 * f * w // 19
            a, a2 = j * N - 1, j2 * N - 1
            if a * a2 != 1 + 5 * f * f * w:
                continue
            m = 5 * f * w
            for x in (a, a2):
                if is_core1(m, (-x) % m):
                    add('B3', (x, f, w), m, -x)

# ---- A3 (a, f, w), class -a - 5 f^2 w mod 5afw.
# Proved: 19(a+1) = N i, 19 b = N i' - 361 with N = 5fw, a b = 19 S, f (5 w i i' - 6859) = 361 i + 19 i',
# and (I) wi <= 3: i' <= 30685; (II) wi' <= 72: i <= 595087/(w i');
# (III) otherwise (5wi - 19)(5wi' - 361) <= 6859 (5w + 1), w <= 1447.
seenA3 = set()


def tryA3(w, i, i2):
    D = 5 * w * i * i2 - 6859
    if D < 1:
        return
    num = 361 * i + 19 * i2
    if num % D:
        return
    f = num // D
    N = 5 * f * w
    if (N * i - 19) % 19 or (N * i2 - 361) % 19:
        return
    a = (N * i - 19) // 19
    b = (N * i2 - 361) // 19
    if a < 1 or b < 1 or a * b != 19 * (1 + 5 * f * f * w):
        return
    m = 5 * a * f * w
    r = (-a - 5 * f * f * w) % m
    if is_core1(m, r) and (a, f, w) not in seenA3:
        seenA3.add((a, f, w))
        add('A3', (a, f, w), m, r)


for w in range(1, 4):                       # (I)
    for i in range(1, 3 // w + 1):
        for i2 in range(1, 30686):
            tryA3(w, i, i2)
for w in range(1, 73):                      # (II)
    for i2 in range(1, 72 // w + 1):
        for i in range(1, 595087 // (w * i2) + 1):
            tryA3(w, i, i2)
for w in range(1, 1448):                    # (III)
    B = 6859 * (5 * w + 1)
    i2min = -(-73 // w)
    i = -(-4 // w)
    while (5 * w * i - 19) * (5 * w * i2min - 361) <= B:
        i2 = i2min
        while (5 * w * i - 19) * (5 * w * i2 - 361) <= B:
            tryA3(w, i, i2)
            i2 += 1
        i += 1

# ---- cross-check of the parametrisations against a direct search with small letters
direct = {'A1': set(), 'A2': set(), 'B3': set(), 'A3': set()}
for e in range(1, 61):
    for f in range(1, 61):
        for t in range(1, e + f + 1):
            if (e + f) % t == 0:
                m = 5 * e * f
                if is_core1(m, (-(e + f) // t) % m):
                    direct['A1'].add((e, f, t))
for e in range(1, 61):
    for w in range(1, 61):
        for t in range(1, 61):
            m = 5 * e * w * t - 1
            if m % q == 0 and is_core1(m, (-e * pow(t, -1, m)) % m):
                direct['A2'].add((e, w, t))
for f in range(1, 121):
    for w in range(1, 121):
        if (f * w) % q:
            continue
        S = 1 + 5 * f * f * w
        m = 5 * f * w
        # B3: a | S, a = -1 mod m/q
        N = m // q
        a = N - 1
        while a <= S:
            if a >= 1 and S % a == 0 and is_core1(m, (-a) % m):
                direct['B3'].add((a, f, w))
            a += N
for f in range(1, 41):
    for w in range(1, 41):
        for a in range(1, 3001):
            m = 5 * a * f * w
            if m % q == 0 and is_core1(m, (-a - 5 * f * f * w) % m):
                direct['A3'].add((a, f, w))
for fam in direct:
    have = set()
    for c in found.get(fam, {}):
        for (letters, m, r) in found[fam][c]:
            have.add(letters)
    missing = direct[fam] - have
    print('cross-check', fam, 'direct', len(direct[fam]), 'missing in parametrised list:', sorted(missing)[:10])

allc = set()
for fam in ('A1', 'B2', 'A2', 'B3', 'A3'):
    d = found.get(fam, {})
    n = sum(len(v) for v in d.values())
    print(fam, 'classes:', n, 'residues c mod', q, ':', sorted(d))
    allc |= set(d)
    if '-v' in sys.argv:
        for c in sorted(d):
            for x in d[c]:
                print('   ', c, x)
print('residues hit:', sorted(allc))
print('residues not hit (other than 0, 1):', sorted(set(range(2, q)) - allc))
