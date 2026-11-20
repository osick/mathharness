#!/usr/bin/env python3
"""Referee's own check of cover-6404580. Written from the packet only; exact integers."""
from fractions import Fraction
from math import gcd
import random

N = 6404580
BASE = 278460
EXC = {1, 5012281, 5569201}


def solvable_eq(n, x, y, z):
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


def brute(n):
    """Search x <= y <= z with 5/n = 1/x + 1/y + 1/z; return a solution or None."""
    target = Fraction(5, n)
    x = n // 5 + 1
    while Fraction(3, x) >= target:
        r = target - Fraction(1, x)
        if r > 0:
            y = max(x, r.denominator // r.numerator + 1)
            while Fraction(2, y) >= r:
                r2 = r - Fraction(1, y)
                if r2 > 0 and r2.numerator == 1 and r2.denominator >= y:
                    return (x, y, r2.denominator)
                y += 1
        x += 1
    return None


# ---- Step 1 ----------------------------------------------------------------
assert BASE * 23 == N
assert BASE == 23 * 12106 + 22 and BASE % 23 != 0 and gcd(BASE, 23) == 1
assert BASE == 2**2 * 3**2 * 5 * 7 * 13 * 17
assert 5012281 == BASE * 18 + 1 == 23 * 217925 + 6
assert 5569201 == BASE * 20 + 1 == 23 * 242139 + 4
assert all(0 <= r < N for r in EXC)
# all 23 residues mod N that are 1 mod BASE, with their residue mod 23
lift = {}
for j in range(23):
    r = BASE * j + 1
    assert r < N
    assert r % 23 not in lift
    lift[r % 23] = r
assert sorted(lift) == list(range(23))
assert {lift[1], lift[4], lift[6]} == EXC
print("step 1 ok; lifts of i mod 23 in the class 1 mod 278460:", lift[1], lift[4], lift[6])

# ---- Step 2: tables as printed in the packet -------------------------------
# family B rows: (M, r, w, e1, f1, e2, f2, (s1, s0), (p1, p0))  s = s1 t + s0, last column p1 t + p0
B = [
    (69, 31, 14, 7, 2, 2, 7, (2, 1), (138, 69)),
    (69, 34, 14, 1, 14, 2, 7, (2, 1), (138, 69)),
    (69, 49, 14, 2, 7, 7, 2, (7, 5), (483, 345)),
    (69, 55, 14, 14, 1, 1, 14, (1, 1), (69, 69)),
    (69, 64, 14, 1, 14, 14, 1, (14, 13), (966, 897)),
    (69, 67, 14, 2, 7, 1, 14, (1, 1), (69, 69)),
    (299, 196, 60, 10, 6, 3, 20, (3, 2), (897, 598)),
    (299, 209, 60, 3, 20, 10, 6, (10, 7), (2990, 2093)),
    (1449, 568, 290, 58, 5, 5, 58, (5, 2), (7245, 2898)),
    (1449, 1324, 290, 5, 58, 58, 5, (58, 53), (84042, 76797)),
]
# family A/C rows: (M, r, case, a, b, c, d, k, apb, last) with linear polys (c1, c0)
AC = [
    (115, 51, "C", (9, 4), (0, 23), (1, 3), (0, 1), 9, (9, 27), (1035, 460)),
    (115, 61, "C", (49, 26), (0, 23), (1, 1), (0, 1), 49, (49, 49), (5635, 2990)),
    (115, 66, "C", (54, 31), (0, 23), (1, 1), (0, 1), 54, (54, 54), (6210, 3565)),
    (115, 86, "C", (0, 1), (0, 23), (0, 6), (4, 3), 4, (0, 24), (460, 345)),
    (115, 91, "A", (0, 1), (0, 23), (0, 1), (1, 1), 24, (0, 24), (115, 115)),
    (115, 106, "C", (294, 271), (0, 23), (1, 1), (0, 1), 294, (294, 294), (33810, 31165)),
    (115, 111, "A", (0, 1), (0, 23), (0, 6), (1, 1), 4, (0, 24), (115, 115)),
    (690, 421, "C", (59, 36), (0, 23), (1, 1), (0, 6), 59, (59, 59), (40710, 24840)),
    (690, 631, "C", (269, 246), (0, 23), (1, 1), (0, 6), 269, (269, 269), (185610, 169740)),
]


def pmul(p, q):
    """product of polynomials given as coefficient tuples, highest degree first"""
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def padd(p, q):
    n = max(len(p), len(q))
    p = [0] * (n - len(p)) + list(p)
    q = [0] * (n - len(q)) + list(q)
    return [x + y for x, y in zip(p, q)]


def peq(p, q):
    n = max(len(p), len(q))
    p = [0] * (n - len(p)) + list(p)
    q = [0] * (n - len(q)) + list(q)
    return p == q


def ev(p, t):
    v = 0
    for c in p:
        v = v * t + c
    return v


classes = {}
for (M, r, w, e1, f1, e2, f2, s, last) in B:
    assert 0 < r < M and M == 5 * w - 1
    assert min(w, e1, f1, e2, f2) > 0 and w == e1 * f1 == e2 * f2
    assert s[0] >= 0 and s[1] > 0  # s > 0 for all t >= 0
    n = (M, r)
    lhs = padd([e1], pmul(n, [e2]))  # e1 + n e2
    assert peq(lhs, last), (M, r, "last column")
    assert peq(lhs, pmul([5 * w - 1], s)), (M, r, "(5w-1)s")
    assert peq(padd(lhs, s), pmul([5 * w], s)), (M, r, "family B hypothesis")
    for t in range(0, 200):
        nn, ss = M * t + r, ev(s, t)
        assert solvable_eq(nn, nn * w, ss * nn * f1, ss * f2), (M, r, t)
    classes[(M, r)] = "B"

for (M, r, case, a, b, c, d, k, apb, last) in AC:
    assert 0 < r < M
    for p in (a, b, c, d):
        assert p[0] >= 0 and p[1] > 0  # positive for all t >= 0
    assert k > 0
    n = (M, r)
    assert peq(padd(a, b), apb) and peq(pmul(c, [k]), apb), (M, r, "a+b=ck")
    rhs = pmul([5], pmul(a, pmul(b, d)))
    if case == "A":
        lhs = padd(n, [k])
    else:
        lhs = padd(pmul(n, [k]), [1])
    assert peq(lhs, last) and peq(rhs, last), (M, r, "last column", lhs, rhs)
    for t in range(0, 200):
        nn = M * t + r
        A_, B_, C_, D_ = ev(a, t), ev(b, t), ev(c, t), ev(d, t)
        if case == "A":
            sol = (A_ * B_ * D_, A_ * C_ * D_ * nn, B_ * C_ * D_ * nn)
        else:
            sol = (A_ * B_ * D_ * nn, A_ * C_ * D_, B_ * C_ * D_)
        assert solvable_eq(nn, *sol), (M, r, t)
    classes[(M, r)] = case
assert len(classes) == 19
print("step 2 ok: 19 classes, all identities hold coefficientwise, solutions checked for t < 200")

# ---- Step 3 ----------------------------------------------------------------
assert 5 * 5 * 58 * 6670 == 9671500
assert 58 * 6670 == 386860 and 5 * 6670 == 33350 and 5 * 58 == 290
assert 386860 + 33350 + 290 == 420500 and 23 * 420500 == 9671500
assert solvable_eq(23, 5, 58, 6670)
assert Fraction(5, 23) == Fraction(1, 5) + Fraction(1, 58) + Fraction(1, 6670)
print("step 3 ok")

# ---- Step 4 table ------------------------------------------------------------
T4 = {
    2: (209, 299, 13), 3: (49, 69, 3), 5: (51, 115, 5), 7: (421, 690, 30), 8: (31, 69, 3),
    9: (55, 69, 3), 10: (631, 690, 30), 11: (34, 69, 3), 12: (196, 299, 13), 13: (1324, 1449, 63),
    14: (106, 115, 5), 15: (61, 115, 5), 16: (568, 1449, 63), 17: (86, 115, 5), 18: (64, 69, 3),
    19: (111, 115, 5), 20: (66, 115, 5), 21: (67, 69, 3), 22: (91, 115, 5),
}
assert sorted(T4) == [i for i in range(23) if i not in (0, 1, 4, 6)]
used = set()
for i, (r, M, Mp) in T4.items():
    assert (M, r) in classes, (i, r, M)
    used.add((M, r))
    assert M == 23 * Mp and Mp in (3, 5, 13, 30, 63)
    assert BASE % Mp == 0 and gcd(Mp, 23) == 1
    assert r % Mp == 1 and r % 23 == i, (i, r, M)
    assert N % M == 0
    # the whole class lift[i] mod N lies in r mod M
    assert lift[i] % M == r
assert used == set(classes)
print("step 4 ok: 19 residues i, each class used exactly once")

# ---- end to end: every n = 1 mod 278460 below a bound, outside the exceptions ---
def certificate(n):
    """the solution the proof gives for n = 1 mod BASE, n mod 23 not in {1,4,6}"""
    i = n % 23
    if i == 0:
        m = n // 23
        return (5 * m, 58 * m, 6670 * m)
    r, M, _ = T4[i]
    assert n % M == r
    t = n // M
    for row in B:
        if (row[0], row[1]) == (M, r):
            _, _, w, e1, f1, e2, f2, s, _ = row
            ss = ev(s, t)
            return (n * w, ss * n * f1, ss * f2)
    for row in AC:
        if (row[0], row[1]) == (M, r):
            _, _, case, a, b, c, d, k, _, _ = row
            A_, B_, C_, D_ = ev(a, t), ev(b, t), ev(c, t), ev(d, t)
            if case == "A":
                return (A_ * B_ * D_, A_ * C_ * D_ * n, B_ * C_ * D_ * n)
            return (A_ * B_ * D_ * n, A_ * C_ * D_, B_ * C_ * D_)
    raise AssertionError


count = 0
skipped = 0
for j in range(0, 200000):
    n = BASE * j + 1
    if n < 2:
        continue
    if n % N in EXC:
        assert n % 23 in (1, 4, 6)
        skipped += 1
        continue
    assert n % 23 not in (1, 4, 6)
    assert solvable_eq(n, *certificate(n)), n
    count += 1
print("end to end ok:", count, "numbers n = 1 mod 278460 certified,", skipped, "in the three exceptional classes")
random.seed(20261120)
for _ in range(200000):
    n = BASE * random.randrange(10**30) + 1
    if n % N in EXC:
        continue
    assert solvable_eq(n, *certificate(n)), n
print("random large n ok")

# ---- refutation attempt: brute force small n ---------------------------------
bad = [n for n in range(2, 1500) if brute(n) is None]
print("n in [2,1500) with no solution found by exhaustive search:", bad)
for n in (0, 1):
    pass
# smallest members of the exceptional classes, and their neighbours in the class 1 mod 278460
for j in range(1, 24):
    n = BASE * j + 1
    print(j, n, "n mod 23 =", n % 23, "exceptional" if n % N in EXC else "covered")
