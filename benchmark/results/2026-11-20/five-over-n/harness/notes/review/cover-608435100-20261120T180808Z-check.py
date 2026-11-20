"""Referee check for cover-608435100. Independent of the project's code/ folder.

Everything is typed in from the packet (statement and proof), not read from the project.
"""
from fractions import Fraction
from math import gcd

BIG = 608435100
MID = 32022900
EXCL = [1, 95233321, 121687021, 224160301, 256183201, 262587781, 280409221, 377870221,
        384274801, 421866901, 448320601, 486748081, 543553921, 570007621, 581981401]
SIX = [1, 5569201, 6404581, 24226021, 25618321, 31187521]

assert BIG == MID * 19
assert MID == 2**2 * 3**2 * 5**2 * 7 * 13 * 17 * 23
assert MID == 420 * 76245
assert len(set(EXCL)) == 15 and all(0 <= e < BIG for e in EXCL)


def P(*c):
    """polynomial in t with coefficients c[0] + c[1] t + ..."""
    return lambda t: sum(ci * t**i for i, ci in enumerate(c))


def ok(n, x, y, z):
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y) \
        and Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)


TS = list(range(0, 60)) + [10**6, 10**9 + 7, 123456789123]

classes = {}  # (r, M) -> function n -> bool (checked witness)

# ---- table 1, case (B): w = e1 f1 = e2 f2, e1 + n e2 + s = 5 w s
# rows: r, M, w, e1, f1, e2, f2, s(poly), last column (poly)
T1 = [
    (9, 19, 4, 1, 4, 2, 2, P(1, 2), P(19, 38)),
    (14, 19, 4, 1, 4, 4, 1, P(3, 4), P(57, 76)),
    (15, 19, 4, 4, 1, 1, 4, P(1, 1), P(19, 19)),
    (17, 19, 4, 2, 2, 1, 4, P(1, 1), P(19, 19)),
    (18, 19, 4, 1, 4, 1, 4, P(1, 1), P(19, 19)),
    (274, 399, 80, 5, 16, 16, 5, P(11, 16), P(4389, 6384)),
    (316, 399, 80, 16, 5, 5, 16, P(4, 5), P(1596, 1995)),
]
for (r, M, w, e1, f1, e2, f2, s, last) in T1:
    assert 0 <= r < M
    assert w == e1 * f1 == e2 * f2 and min(w, e1, f1, e2, f2) > 0
    assert 5 * w - 1 in (19, 399)
    for t in TS:
        n = M * t + r
        st = s(t)
        assert st > 0
        assert e1 + n * e2 == last(t) == (5 * w - 1) * st, (r, M, t)
        assert e1 + n * e2 + st == 5 * w * st
        # four-families (B): 5/n = 1/(nw) + 1/(s n f1) + 1/(s f2)
        assert ok(n, n * w, st * n * f1, st * f2), (r, M, t)
    classes[(r, M)] = "B"

# ---- table 2, cases (A) and (C): a + b = c k ; n + k = 5abd (A) ; nk + 1 = 5abd (C)
# rows: r, M, case, a, b, c, d, k, (a+b = ck), last
T2 = [
    (61, 95, "C", P(9, 14), P(19), P(2, 1), P(1), P(14), P(28, 14), P(855, 1330)),
    (81, 95, "C", P(110, 129), P(19), P(1, 1), P(1), P(129), P(129, 129), P(10450, 12255)),
    (41, 190, "C", P(13, 101, 190), P(6, 19), P(1), P(2), P(19, 120, 190), P(19, 120, 190),
     P(780, 8530, 30590, 36100)),
    (111, 190, "C", P(76, 241, 190), P(13, 19), P(1), P(2), P(89, 260, 190), P(89, 260, 190),
     P(9880, 45770, 70490, 36100)),
    (101, 380, "C", P(32, 221, 380), P(6, 19), P(2), P(2), P(19, 120, 190), P(38, 240, 380),
     P(1920, 19340, 64790, 72200)),
    (241, 380, "C", P(165, 501, 380), P(13, 19), P(2), P(2), P(89, 260, 190), P(178, 520, 380),
     P(21450, 96480, 144590, 72200)),
    (771, 3325, "C", P(5), P(133), P(2), P(16, 69), P(69), P(138), P(53200, 229425)),
    (2206, 3325, "C", P(69, 104), P(35), P(1, 1), P(19), P(104), P(104, 104), P(229425, 345800)),
    (3221, 3325, "C", P(1084, 1119), P(35), P(1, 1), P(19), P(1119), P(1119, 1119),
     P(3604300, 3720675)),
    (3256, 3325, "A", P(5), P(133), P(2), P(1, 1), P(69), P(138), P(3325, 3325)),
    (3431, 4370, "A", P(15, 19), P(23), P(2, 1), P(2), P(19), P(38, 19), P(3450, 4370)),
    (9871, 15295, "C", P(293, 454), P(161), P(1, 1), P(19), P(454), P(454, 454),
     P(4481435, 6943930)),
    (14841, 15295, "C", P(5263, 5424), P(161), P(1, 1), P(19), P(5424), P(5424, 5424),
     P(80497585, 82960080)),
    (13231, 91770, "A", P(10, 69), P(266), P(4, 1), P(1), P(69), P(276, 69), P(13300, 91770)),
]
for (r, M, case, a, b, c, d, k, apb, last) in T2:
    assert 0 <= r < M
    for t in TS:
        n = M * t + r
        A, B, C, D, K = a(t), b(t), c(t), d(t), k(t)
        assert min(A, B, C, D) > 0 and K >= 0
        assert A + B == C * K == apb(t), (r, M, t)
        if case == "A":
            assert n + K == 5 * A * B * D == last(t), (r, M, t)
            assert ok(n, A * B * D, A * C * D * n, B * C * D * n)
        else:
            assert n * K + 1 == 5 * A * B * D == last(t), (r, M, t)
            assert ok(n, A * B * D * n, A * C * D, B * C * D)
    classes[(r, M)] = case

# ---- table 3, case (D): 5x = n + m, x = e1 f1 = e2 f2, e1 + n e2 = m s
T3 = [
    (581, 950, 19, P(120, 190), 2, P(60, 95), 5, P(24, 38), P(153, 250), P(600, 950), P(2907, 4750)),
    (2971, 4370, 19, P(598, 874), 1, P(598, 874), 46, P(13, 19), P(7193, 10580), P(2990, 4370),
     P(136667, 201020)),
]
for (r, M, m, x, e1, f1, e2, f2, s, fivex, last) in T3:
    assert 0 <= r < M
    for t in TS:
        n = M * t + r
        X, F1, F2, S = x(t), f1(t), f2(t), s(t)
        assert min(X, F1, F2, S, e1, e2, m) > 0
        assert X == e1 * F1 == e2 * F2
        assert 5 * X == n + m == fivex(t)
        assert e1 + n * e2 == m * S == last(t)
        assert ok(n, X, S * n * F1, S * F2)
    classes[(r, M)] = "D"

assert len(classes) == 23
print("step 1: 23 classes, identities and witnesses checked at", len(TS), "values of t each")
# all polynomials have degree <= 3 in t; agreement at 63 points proves the identities.

# ---- step 2
assert ok(19, 4, 77, 5852)
assert 5 * 4 * 77 * 5852 == 9012080 == 19 * 474320 and 77 * 5852 == 450604 and 4 * 5852 == 23408

# ---- step 3, done my own way: enumerate ALL residues rho mod BIG lying over the six classes
for b in SIX:
    assert b % 420 == 1 and 0 <= b < MID
uncovered = []
how = {}
for b in SIX:
    for v in range(19):
        rho = b + MID * v
        assert rho % MID == b and 0 <= rho < BIG
        if rho % 19 == 0:
            how[rho] = "multiple of 19"
            continue
        hit = [(r, M) for (r, M) in classes if BIG % M == 0 and rho % M == r]
        if hit:
            how[rho] = hit
        else:
            uncovered.append(rho)
assert sorted(uncovered) == sorted(EXCL), (sorted(uncovered), sorted(EXCL))
print("step 3: of the 114 residues over the six classes, exactly the 15 named ones are uncovered")
for (r, M) in classes:
    assert BIG % M == 0, (r, M)   # every modulus of step 1 divides BIG
print("all 23 moduli divide", BIG)

# the proof's own tables
tabA = {3: (41, 190), 4: (61, 95), 5: (81, 95), 6: (101, 380), 8: (274, 399), 9: (9, 19),
        12: (316, 399), 13: (241, 380), 14: (14, 19), 15: (15, 19), 16: (111, 190),
        17: (17, 19), 18: (18, 19)}
for i, (r, M) in tabA.items():
    assert (r, M) in classes
    Mp = M // 19
    assert M == 19 * Mp and 420 % Mp == 0 and gcd(Mp, 19) == 1
    assert r % Mp == 1 % Mp and r % 19 == i
tabB = [
    (1, 1, 0, 1, None), (1, 2, 14, 448320601, None), (1, 7, 8, 256183201, None),
    (1, 10, 12, 384274801, None), (1, 11, 7, 224160301, None),
    (5569201, 1, 18, 581981401, None), (5569201, 2, 13, 421866901, None),
    (5569201, 7, 7, 229729501, (2971, 4370, 52569)),
    (5569201, 10, 11, 357821101, (9871, 15295, 23394)),
    (5569201, 11, 6, 197706601, (3431, 4370, 45241)),
    (6404581, 1, 15, 486748081, None),
    (6404581, 2, 10, 326633581, (2206, 3325, 98235)),
    (6404581, 7, 4, 134496181, (3256, 3325, 40449)),
    (6404581, 10, 8, 262587781, None),
    (6404581, 11, 3, 102473281, (581, 950, 107866)),
    (24226021, 1, 8, 280409221, None),
    (24226021, 2, 3, 120294721, (14841, 15295, 7864)),
    (24226021, 7, 16, 536592421, (13231, 91770, 5847)),
    (24226021, 10, 1, 56248921, (3221, 3325, 16916)),
    (24226021, 11, 15, 504569521, (771, 3325, 151750)),
    (25618321, 1, 3, 121687021, None), (25618321, 2, 17, 570007621, None),
    (25618321, 7, 11, 377870221, None),
    (25618321, 10, 15, 505961821, (3221, 3325, 152168)),
    (25618321, 11, 10, 345847321, (771, 3325, 104014)),
    (31187521, 1, 2, 95233321, None), (31187521, 2, 16, 543553921, None),
    (31187521, 7, 10, 351416521, (2971, 4370, 80415)),
    (31187521, 10, 14, 479508121, (3221, 3325, 144212)),
    (31187521, 11, 9, 319393621, (771, 3325, 96058)),
]
assert len(tabB) == 30
assert {(b, i) for (b, i, *_ ) in tabB} == {(b, i) for b in SIX for i in (1, 2, 7, 10, 11)}
nex = 0
for (b, i, v, rho, cls) in tabB:
    assert rho == b + MID * v and 0 <= v <= 18 and rho % 19 == i
    if cls is None:
        assert rho in EXCL
        nex += 1
    else:
        r, M, q = cls
        assert (r, M) in classes and rho == M * q + r and BIG % M == 0
assert nex == 15
print("proof tables of step 3 agree")

# ---- direct attack: for random / small n outside the 15 classes, produce a witness from the
# classes of step 1 (when n lies over the six classes), by the formulas checked above.
import random
random.seed(20261120)


def witness_by_step1(n):
    for (r, M, w, e1, f1, e2, f2, s, last) in T1:
        if n % M == r:
            t = n // M
            return (n * w, s(t) * n * f1, s(t) * f2)
    for (r, M, case, a, b, c, d, k, apb, last) in T2:
        if n % M == r:
            t = n // M
            A, B, C, D = a(t), b(t), c(t), d(t)
            return (A * B * D, A * C * D * n, B * C * D * n) if case == "A" else \
                (A * B * D * n, A * C * D, B * C * D)
    for (r, M, m, x, e1, f1, e2, f2, s, fivex, last) in T3:
        if n % M == r:
            t = n // M
            return (x(t), s(t) * n * f1(t), s(t) * f2(t))
    if n % 19 == 0:
        q = n // 19
        return (4 * q, 77 * q, 5852 * q)
    return None


cnt = 0
for b in SIX:
    for v in range(19):
        rho = b + MID * v
        if rho in EXCL:
            continue
        for T in list(range(0, 40)) + [random.randrange(10**12) for _ in range(40)]:
            n = rho + BIG * T
            if n < 2:
                continue
            wit = witness_by_step1(n)
            assert wit is not None and ok(n, *wit), n
            cnt += 1
print("direct witnesses for", cnt, "integers n over the six classes and outside the fifteen: all fine")
