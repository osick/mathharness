#!/usr/bin/env python3
"""Referee scratch for `layer-19` (written by the referee; uses none of the author's code).

Run:  python3 -I notes/review/layer-19-20261121T152812Z-scratch.py lean/FiveOverN/Layer19.lean

Parts
  1. arithmetic facts quoted in the proof (factorisation, the eight divisors, Step 0)
  2. Step 1, table rows, and an EXHAUSTIVE check over a full period that hypotheses => (19 | n or the class)
  3. Step 2, every bullet, as exact polynomial identities in t (own polynomial arithmetic)
  4. the triples in the Lean file are the triples of the table (parsed from the Lean source)
  5. attempt to refute: an independent search for a decomposition, not using any formula of the proof,
     for every residue class of n modulo 278460*437 that the statement covers, and for the least
     members of the twenty-one classes
"""
import sys
from math import gcd

Q = 278460
A_RES = [0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18]
B_PAIRS = [(4, 7), (4, 10), (4, 11), (4, 12), (6, 2), (6, 7), (12, 2), (12, 7), (12, 10), (12, 12)]

fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)
        print("FAIL:", msg)


# ---------------------------------------------------------------- exact polynomials in t
class P:
    def __init__(self, c):
        c = list(c)
        while c and c[-1] == 0:
            c.pop()
        self.c = tuple(c)

    @staticmethod
    def of(v):
        return v if isinstance(v, P) else P([v])

    def __add__(self, o):
        o = P.of(o)
        m = max(len(self.c), len(o.c))
        a = list(self.c) + [0] * (m - len(self.c))
        b = list(o.c) + [0] * (m - len(o.c))
        return P([u + v for u, v in zip(a, b)])

    __radd__ = __add__

    def __mul__(self, o):
        o = P.of(o)
        if not self.c or not o.c:
            return P([])
        r = [0] * (len(self.c) + len(o.c) - 1)
        for i, u in enumerate(self.c):
            for j, v in enumerate(o.c):
                r[i + j] += u * v
        return P(r)

    __rmul__ = __mul__

    def __eq__(self, o):
        return self.c == P.of(o).c

    def __hash__(self):
        return hash(self.c)

    def __call__(self, v):
        r = 0
        for u in reversed(self.c):
            r = r * v + u
        return r

    def nonneg_coeffs_and_positive_const(self):
        return bool(self.c) and all(u >= 0 for u in self.c) and self.c[0] > 0

    def __repr__(self):
        return "P" + repr(list(self.c))


t = P([0, 1])

# ---------------------------------------------------------------- 1. arithmetic facts
check(Q == 2 ** 2 * 3 ** 2 * 5 * 7 * 13 * 17, "factorisation of 278460")
for dv, co in [(5, 55692), (10, 27846), (15, 18564), (20, 13923), (35, 7956), (210, 1326), (390, 714),
               (1170, 238)]:
    check(dv * co == Q, f"{dv}*{co} != 278460")
    check(gcd(dv, 19) == 1 and gcd(dv, 23) == 1, f"{dv} not coprime to 19, 23")
check(gcd(Q, 19 * 23) == 1, "278460 not coprime to 437")
check(1170 == 2 * 3 ** 2 * 5 * 13 and 390 == 2 * 3 * 5 * 13 and 210 == 2 * 3 * 5 * 7, "factorisations")
# Step 0
check(152 * 152 == 23104 and 5 * 4 * 152 * 152 == 462080 == 20 * 23104, "step 0 left side")
check(19 * (23104 + 608 + 608) == 462080 and 19 * 24320 == 462080 and 4 * 152 == 608, "step 0 right side")
for j in list(range(1, 400)) + [10 ** 9 + 7, 14656]:
    n = 19 * j
    X, Y, Z = 4 * j, 152 * j, 152 * j
    check(X > 0 and Y > 0 and Z > 0 and 5 * X * Y * Z == n * (Y * Z + X * Z + X * Y), f"step 0 at j={j}")
print("1. arithmetic facts and Step 0 checked")

# ---------------------------------------------------------------- 2. Step 1
# rows: target, m, r, M   (transcribed from the two tables of Step 1)
STEP1 = [
    (3, 10, 41, 190), (4, 5, 61, 95), (5, 5, 81, 95), (6, 20, 101, 380), (9, 10, 161, 190),
    (13, 20, 241, 380), (14, 5, 71, 95), (15, 5, 91, 95), (16, 10, 111, 190), (17, 10, 131, 190),
    (18, 5, 56, 95),
    ((4, 7), 10, 2971, 4370), ((4, 10), 35, 9871, 15295), ((4, 11), 10, 3431, 4370),
    ((4, 12), 20, 1361, 8740), ((6, 2), 35, 14841, 15295), ((6, 7), 210, 13231, 91770),
    ((12, 2), 390, 67471, 170430), ((12, 7), 15, 4681, 6555), ((12, 10), 1170, 273781, 511290),
    ((12, 12), 20, 7441, 8740),
]
# the "written out" decompositions of the tables: r = q*19 + rho, r = q*m + 1, r = q*23 + k
WRITTEN_A = {41: (2, 4), 61: (3, 12), 81: (4, 16), 101: (5, 5), 161: (8, 16), 241: (12, 12), 71: (3, 14),
             91: (4, 18), 111: (5, 11), 131: (6, 13), 56: (2, 11)}
WRITTEN_B = {2971: (129, 156, 297), 9871: (429, 519, 282), 3431: (149, 180, 343), 1361: (59, 71, 68),
             14841: (645, 781, 424), 13231: (575, 696, 63), 67471: (2933, 3551, 173),
             4681: (203, 246, 312), 273781: (11903, 14409, 234), 7441: (323, 391, 372)}
CLASS_OF = {}
for target, m, r, M in STEP1:
    check(Q % m == 0, f"m={m} does not divide 278460")
    check(0 < r < M, f"r={r} not in (0, M)")
    check(r % m == 1, f"r={r} not 1 mod {m}")
    if isinstance(target, tuple):
        k, rho = target
        check(M == 437 * m and 437 == 19 * 23, f"M for {target}")
        check(r % 23 == k and r % 19 == rho, f"residues of r for {target}")
        q23, q19, qm = WRITTEN_B[r]
        check(r == q23 * 23 + k and r == q19 * 19 + rho and r == qm * m + 1, f"written-out rows for {r}")
        check(gcd(m, 437) == 1, "coprime")
    else:
        rho = target
        check(M == 19 * m, f"M for {target}")
        check(r % 19 == rho, f"residue of r for {target}")
        q19, qm = WRITTEN_A[r]
        check(r == q19 * 19 + rho and r == qm * m + 1, f"written-out rows for {r}")
    CLASS_OF[target] = (M, r)
check(sorted(x for x in CLASS_OF if isinstance(x, int)) == [x for x in A_RES if x != 0], "A targets")
check(sorted(x for x in CLASS_OF if isinstance(x, tuple)) == sorted(B_PAIRS), "B targets")
check(len(STEP1) == 21, "21 classes")

# exhaustive over one full period of (n mod 278460, n mod 19, n mod 23): n = 1 + Q*j, j = 0..436
covered = 0
seen_pairs = set()
for j in range(437):
    n = 1 + Q * j
    k, rho = n % 23, n % 19
    seen_pairs.add((k, rho))
    inA, inB = rho in A_RES, (k, rho) in B_PAIRS
    if not (inA or inB):
        continue
    covered += 1
    check(not (inA and inB), "A and B overlap")  # they should not, rho sets are disjoint
    if rho == 0:
        continue
    M, r = CLASS_OF[rho] if inA else CLASS_OF[(k, rho)]
    check(n % M == r, f"n={n} (k={k}, rho={rho}) is not {r} mod {M}")
check(len(seen_pairs) == 437, "the period does not hit every pair (k, rho)")
check(covered == 12 * 23 + 10, "count of covered pairs")
print(f"2. Step 1 checked: tables, and exhaustively {covered} of 437 pairs (k, rho) are covered,"
      f" each in its class (or 19 | n)")

# ---------------------------------------------------------------- 3. Step 2
# transcribed from the bullets of Step 2:
# (M, r, a, x, d1, d2, e1, e2, s, claimed expansions {name: poly})
def rows():
    R = []

    def add(M, r, a, x, d1, d2, e1, e2, s, d2exp=None, d1exp=None, sumexp=None, xfact=None, fivex=None):
        R.append(dict(M=M, r=r, a=a, x=x, d1=d1, d2=d2, e1=e1, e2=e2, s=s, d2exp=d2exp, d1exp=d1exp,
                      sumexp=sumexp, xfact=xfact, fivex=fivex))

    n = 190 * t + 41
    add(190, 41, 19, 38 * t + 12, 1, n * (19 * t + 6), 2 * n * (19 * t + 6), 2, 190 * t * t + 101 * t + 13,
        d2exp=3610 * t * t + 1919 * t + 246, sumexp=3610 * t * t + 1919 * t + 247, xfact=2 * (19 * t + 6),
        fivex=190 * t + 60)
    n = 95 * t + 61
    add(95, 61, 129, 19 * t + 38, 19 * n, t + 2, t + 2, 19 * n, 14 * t + 9,
        d1exp=1805 * t + 1159, sumexp=1806 * t + 1161, xfact=19 * (t + 2), fivex=95 * t + 190)
    n = 95 * t + 81
    add(95, 81, 14, 19 * t + 19, 19 * n, t + 1, t + 1, 19 * n, 129 * t + 110,
        d1exp=1805 * t + 1539, sumexp=1806 * t + 1540, xfact=19 * (t + 1), fivex=95 * t + 95)
    n = 380 * t + 101
    add(380, 101, 19, 76 * t + 24, 2, n * (19 * t + 6), 2 * n * (19 * t + 6), 4, 380 * t * t + 221 * t + 32,
        d2exp=7220 * t * t + 4199 * t + 606, sumexp=7220 * t * t + 4199 * t + 608, xfact=4 * (19 * t + 6),
        fivex=380 * t + 120)
    n = 190 * t + 161
    add(190, 161, 29, 38 * t + 38, t + 1, 38 * n, 38 * n, t + 1, 249 * t + 211,
        d2exp=7220 * t + 6118, sumexp=7221 * t + 6119, xfact=38 * (t + 1), fivex=190 * t + 190)
    n = 380 * t + 241
    add(380, 241, 19, 76 * t + 52, 2, n * (19 * t + 13), 2 * n * (19 * t + 13), 4,
        380 * t * t + 501 * t + 165,
        d2exp=7220 * t * t + 9519 * t + 3133, sumexp=7220 * t * t + 9519 * t + 3135,
        xfact=4 * (19 * t + 13), fivex=380 * t + 260)
    n = 95 * t + 71
    add(95, 71, 24, 19 * t + 19, t + 1, n, 19 * n, 19 * (t + 1), 4 * t + 3,
        sumexp=96 * t + 72, xfact=19 * (t + 1), fivex=95 * t + 95)
    n = 95 * t + 91
    add(95, 91, 4, 19 * t + 19, 1, 19, 19 * n * (t + 1), n * (t + 1), 5,
        sumexp=P([20]), xfact=19 * (t + 1), fivex=95 * t + 95)
    n = 190 * t + 111
    add(190, 111, 19, 38 * t + 26, 1, n * (19 * t + 13), 2 * n * (19 * t + 13), 2,
        190 * t * t + 241 * t + 76,
        d2exp=3610 * t * t + 4579 * t + 1443, sumexp=3610 * t * t + 4579 * t + 1444,
        xfact=2 * (19 * t + 13), fivex=190 * t + 130)
    n = 190 * t + 131
    add(190, 131, 249, 38 * t + 76, t + 2, 38 * n, 38 * n, t + 2, 29 * t + 20,
        d2exp=7220 * t + 4978, sumexp=7221 * t + 4980, xfact=38 * (t + 2), fivex=190 * t + 380)
    n = 95 * t + 56
    add(95, 56, 19, 19 * t + 15, 1, n, n * (19 * t + 15), 19 * t + 15, 5 * t + 3,
        sumexp=95 * t + 57, fivex=95 * t + 75)
    # case (B)
    n = 4370 * t + 2971
    add(4370, 2971, 19, 874 * t + 598, 1, 46 * n, 46 * n * (19 * t + 13), 19 * t + 13, 10580 * t + 7193,
        d2exp=201020 * t + 136666, sumexp=201020 * t + 136667, xfact=46 * (19 * t + 13),
        fivex=4370 * t + 2990)
    n = 15295 * t + 9871
    add(15295, 9871, 5424, 3059 * t + 3059, t + 1, 161 * n, 3059 * n, 19 * (t + 1), 454 * t + 293,
        d2exp=2462495 * t + 1589231, sumexp=2462496 * t + 1589232, xfact=3059 * (t + 1),
        fivex=15295 * t + 15295)
    n = 4370 * t + 3431
    add(4370, 3431, 19, 874 * t + 690, 23, 19 * t + 15, 2 * n * (19 * t + 15), 46 * n, t + 2,
        sumexp=19 * t + 38, xfact=46 * (19 * t + 15), fivex=4370 * t + 3450)
    n = 8740 * t + 1361
    add(8740, 1361, 19, 1748 * t + 276, 19 * t + 3, 92, 92 * n, n * (19 * t + 3), t + 5,
        sumexp=19 * t + 95, xfact=92 * (19 * t + 3), fivex=8740 * t + 1380)
    n = 15295 * t + 14841
    add(15295, 14841, 454, 3059 * t + 3059, t + 1, 161 * n, 3059 * n, 19 * (t + 1), 5424 * t + 5263,
        d2exp=2462495 * t + 2389401, sumexp=2462496 * t + 2389402, xfact=3059 * (t + 1),
        fivex=15295 * t + 15295)
    n = 91770 * t + 13231
    add(91770, 13231, 69, 18354 * t + 2660, 69 * t + 10, 266, 266 * n, n * (69 * t + 10), t + 4,
        sumexp=69 * t + 276, xfact=266 * (69 * t + 10), fivex=91770 * t + 13300)
    n = 170430 * t + 67471
    add(170430, 67471, 2488979, 34086 * t + 511290, 2 * (t + 15), 11362 * n, 17043 * n, 3 * (t + 15),
        778 * t + 308,
        d2exp=1936425660 * t + 766605502, sumexp=1936425662 * t + 766605532, xfact=34086 * (t + 15),
        fivex=170430 * t + 2556450)
    n = 6555 * t + 4681
    add(6555, 4681, 69, 1311 * t + 950, 19, 69 * t + 50, n * (69 * t + 50), 19 * n, t + 1,
        sumexp=69 * t + 69, xfact=19 * (69 * t + 50), fivex=6555 * t + 4750)
    n = 511290 * t + 273781
    add(511290, 273781, 494, 102258 * t + 54855, 1, 207 * n, 207 * n * (494 * t + 265), 494 * t + 265,
        214245 * t + 114722,
        d2exp=105837030 * t + 56672667, sumexp=105837030 * t + 56672668, xfact=207 * (494 * t + 265),
        fivex=511290 * t + 274275)
    n = 8740 * t + 7441
    add(8740, 7441, 1299, 1748 * t + 1748, t + 1, 92 * n, 1748 * n, 19 * (t + 1), 619 * t + 527,
        d2exp=804080 * t + 684572, sumexp=804081 * t + 684573, xfact=1748 * (t + 1),
        fivex=8740 * t + 8740)
    return R


ROWS = rows()
check(len(ROWS) == 21, "21 bullets")
check(sorted((R["M"], R["r"]) for R in ROWS) == sorted(CLASS_OF.values()), "bullets = classes of Step 1")
check(3059 == 161 * 19 and 34086 == 2 * 17043 == 3 * 11362 and 1748 == 92 * 19, "factor remarks")
BLUEPRINT_TRIPLE = {}
for R in ROWS:
    M, r, a = R["M"], R["r"], R["a"]
    tag = f"class {r} mod {M}"
    n = M * t + r
    x, d1, d2, e1, e2, s = (P.of(R[k]) for k in ("x", "d1", "d2", "e1", "e2", "s"))
    check(a >= 1, tag + ": a positive")
    check(5 * x == n + a, tag + ": 5x = n + a")
    if R["fivex"] is not None:
        check(5 * x == R["fivex"], tag + ": expansion of 5x")
    if R["xfact"] is not None:
        check(x == R["xfact"], tag + ": factorisation of x")
    check(n * x == d1 * e1, tag + ": nx = d1 e1")
    check(n * x == d2 * e2, tag + ": nx = d2 e2")
    check(d1 + d2 == a * s, tag + ": d1 + d2 = a s")
    if R["sumexp"] is not None:
        check(d1 + d2 == R["sumexp"], tag + ": expansion of d1 + d2")
    if R["d1exp"] is not None:
        check(d1 == R["d1exp"], tag + ": expansion of d1")
    if R["d2exp"] is not None:
        check(d2 == R["d2exp"], tag + ": expansion of d2")
    for nm, q in (("x", x), ("d1", d1), ("d2", d2), ("e1", e1), ("e2", e2), ("s", s)):
        check(q.nonneg_coeffs_and_positive_const(), tag + f": {nm} not visibly positive for t >= 0")
    y, z = e1 * s, e2 * s
    check(5 * x * y * z == n * (y * z + x * z + x * y), tag + ": 5xyz = n(yz+xz+xy) as polynomials")
    # and numerically, with the boundary t = 0
    for tv in list(range(0, 60)) + [10 ** 6 + 3, 123456789012345]:
        nv, xv, yv, zv = n(tv), x(tv), y(tv), z(tv)
        check(nv >= 2 and xv > 0 and yv > 0 and zv > 0, tag + f": positivity at t={tv}")
        check(5 * xv * yv * zv == nv * (yv * zv + xv * zv + xv * yv), tag + f": identity at t={tv}")
        check((nv * xv) % d1(tv) == 0 and (nv * xv) % d2(tv) == 0 and (d1(tv) + d2(tv)) % a == 0,
              tag + f": divisibilities at t={tv}")
    BLUEPRINT_TRIPLE[(M, r)] = (x, y, z)
print("3. Step 2 checked: 21 bullets, every displayed identity as an exact polynomial identity")

# the summary table "The twenty-one triples" (a, x, s columns and the y, z columns)
SUMMARY = {
    (190, 41): (19, 38 * t + 12, 190 * t * t + 101 * t + 13, lambda n, s: (2 * n * (19 * t + 6) * s, 2 * s)),
    (95, 61): (129, 19 * t + 38, 14 * t + 9, lambda n, s: ((t + 2) * s, 19 * n * s)),
    (95, 81): (14, 19 * t + 19, 129 * t + 110, lambda n, s: ((t + 1) * s, 19 * n * s)),
    (380, 101): (19, 76 * t + 24, 380 * t * t + 221 * t + 32,
                 lambda n, s: (2 * n * (19 * t + 6) * s, 4 * s)),
    (190, 161): (29, 38 * t + 38, 249 * t + 211, lambda n, s: (38 * n * s, (t + 1) * s)),
    (380, 241): (19, 76 * t + 52, 380 * t * t + 501 * t + 165,
                 lambda n, s: (2 * n * (19 * t + 13) * s, 4 * s)),
    (95, 71): (24, 19 * t + 19, 4 * t + 3, lambda n, s: (19 * n * s, 19 * (t + 1) * s)),
    (95, 91): (4, 19 * t + 19, P([5]), lambda n, s: (95 * n * (t + 1), 5 * n * (t + 1))),
    (190, 111): (19, 38 * t + 26, 190 * t * t + 241 * t + 76,
                 lambda n, s: (2 * n * (19 * t + 13) * s, 2 * s)),
    (190, 131): (249, 38 * t + 76, 29 * t + 20, lambda n, s: (38 * n * s, (t + 2) * s)),
    (95, 56): (19, 19 * t + 15, 5 * t + 3, lambda n, s: (n * (19 * t + 15) * s, (19 * t + 15) * s)),
    (4370, 2971): (19, 874 * t + 598, 10580 * t + 7193,
                   lambda n, s: (46 * n * (19 * t + 13) * s, (19 * t + 13) * s)),
    (15295, 9871): (5424, 3059 * t + 3059, 454 * t + 293, lambda n, s: (3059 * n * s, 19 * (t + 1) * s)),
    (4370, 3431): (19, 874 * t + 690, t + 2, lambda n, s: (2 * n * (19 * t + 15) * s, 46 * n * s)),
    (8740, 1361): (19, 1748 * t + 276, t + 5, lambda n, s: (92 * n * s, n * (19 * t + 3) * s)),
    (15295, 14841): (454, 3059 * t + 3059, 5424 * t + 5263,
                     lambda n, s: (3059 * n * s, 19 * (t + 1) * s)),
    (91770, 13231): (69, 18354 * t + 2660, t + 4, lambda n, s: (266 * n * s, n * (69 * t + 10) * s)),
    (170430, 67471): (2488979, 34086 * t + 511290, 778 * t + 308,
                      lambda n, s: (17043 * n * s, 3 * (t + 15) * s)),
    (6555, 4681): (69, 1311 * t + 950, t + 1, lambda n, s: (n * (69 * t + 50) * s, 19 * n * s)),
    (511290, 273781): (494, 102258 * t + 54855, 214245 * t + 114722,
                       lambda n, s: (207 * n * (494 * t + 265) * s, (494 * t + 265) * s)),
    (8740, 7441): (1299, 1748 * t + 1748, 619 * t + 527, lambda n, s: (1748 * n * s, 19 * (t + 1) * s)),
}
check(set(SUMMARY) == set(BLUEPRINT_TRIPLE), "summary table rows")
for (M, r), (a, x, s, yz) in SUMMARY.items():
    n = M * t + r
    y, z = yz(n, P.of(s))
    R = next(R for R in ROWS if (R["M"], R["r"]) == (M, r))
    check(a == R["a"] and P.of(x) == P.of(R["x"]) and P.of(s) == P.of(R["s"]), f"summary a,x,s {r} mod {M}")
    check((P.of(x), P.of(y), P.of(z)) == BLUEPRINT_TRIPLE[(M, r)], f"summary y,z {r} mod {M}")
print("   summary table agrees with the bullets")

# ---------------------------------------------------------------- 4. the Lean triples
def split_top(sx):
    out, depth, cur = [], 0, ""
    for ch in sx:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return out


if len(sys.argv) > 1:
    import re
    src = open(sys.argv[1], encoding="utf-8").read()
    found = {}
    for mth in re.finditer(r"theorem mod_(\d+)_(\d+) \(n : Nat\) \(hn : 2 ≤ n\) \(h : n % (\d+) = (\d+)\) : "
                           r"Solvable n := by\n(.*?)(?=\n\n)", src, re.S):
        M, r, M2, r2, body = int(mth.group(1)), int(mth.group(2)), int(mth.group(3)), int(mth.group(4)), \
            mth.group(5)
        check((M, r) == (M2, r2), f"name mod_{M}_{r} does not match its statement")
        if (M, r) == (19, 0):
            found[(M, r)] = None
            continue
        ob = re.search(r"∃ t, n = (\d+) \* t \+ (\d+) := ⟨n / (\d+), by omega⟩", body)
        check(ob is not None and (int(ob.group(1)), int(ob.group(2)), int(ob.group(3))) == (M, r, M),
              f"mod_{M}_{r}: substitution n = M t + r")
        ex = re.search(r"exact ⟨(.*)⟩", body, re.S)
        parts = [p.strip().replace("\n", " ") for p in split_top(ex.group(1))]
        xs, ys, zs = parts[0], parts[1], parts[2]
        for term in (xs, ys, zs):
            check(re.fullmatch(r"[0-9t+*() ]+", term) is not None, f"mod_{M}_{r}: unexpected term {term!r}")
        lx, ly, lz = (P.of(eval(term, {"__builtins__": {}}, {"t": t})) for term in (xs, ys, zs))
        found[(M, r)] = (lx, ly, lz)
        check((lx, ly, lz) == BLUEPRINT_TRIPLE.get((M, r)), f"mod_{M}_{r}: Lean triple differs from the table")
        n = M * t + r
        check(5 * lx * ly * lz == n * (ly * lz + lx * lz + lx * ly), f"mod_{M}_{r}: Lean triple identity")
    check(set(found) == set(BLUEPRINT_TRIPLE) | {(19, 0)}, "the Lean file has exactly the 22 theorems mod_M_r")
    print(f"4. Lean source: {len(found)} theorems mod_M_r, statements match names, triples are those of the"
          f" table")

# ---------------------------------------------------------------- 5. independent search
def factor(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def divisors(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    return ds


def search(n, limit_x=None):
    """Complete search in increasing x: x <= y <= z forces n/5 < x <= 3n/5, and with a = 5x - n, N = n x,
    a/N = 1/y + 1/z  <=>  (a y - N)(a z - N) = N^2 with both factors positive.  Returns the first triple
    found, or None when the whole range (or limit_x values of x) was searched."""
    fn = factor(n)
    lo, hi = n // 5 + 1, (3 * n) // 5
    if limit_x is not None:
        hi = min(hi, lo + limit_x)
    for x in range(lo, hi + 1):
        a = 5 * x - n
        N = n * x
        f = dict(fn)
        for p, e in factor(x).items():
            f[p] = f.get(p, 0) + e
        N2 = N * N
        for D in divisors({p: 2 * e for p, e in f.items()}):
            if D > N:
                continue
            if (D + N) % a == 0 and (N2 // D + N) % a == 0:
                y, z = (D + N) // a, (N2 // D + N) // a
                assert x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)
                return x, y, z
    return None


# sanity of the search itself on values where the answer is known by hand
assert search(2) is not None and search(3) is not None and search(19) is not None
# 5/1 = 1/x+1/y+1/z has no solution (sum <= 3): the search must say so
assert search(1) is None

bad = []
done = 0
for j in range(1, 438):          # n = 1 + Q j >= 2, a full period of the pairs (k, rho), n = 1 excluded
    n = 1 + Q * j
    k, rho = n % 23, n % 19
    if not (rho in A_RES or (k, rho) in B_PAIRS):
        continue
    done += 1
    res = search(n, limit_x=20000)
    if res is None:
        bad.append(n)
check(done == 286, "286 covered residue classes searched")
print(f"5a. independent search, one n for each of the {done} covered classes modulo 278460*437:"
      f" {done - len(bad)} decomposed, undecided {bad}")
check(not bad, "search undecided for some n (not a refutation, but look)")

bad = []
for target, m, r, M in STEP1:
    for tv in range(0, 4):
        n = M * tv + r
        if search(n, limit_x=20000) is None:
            bad.append(n)
print(f"5b. independent search, the four least members of each of the 21 classes: undecided {bad}")
check(not bad, "search undecided for least members")

# the least n the statement speaks about
n0 = 1 + Q
print(f"   least n in scope: {n0} = 1 + 278460, n mod 19 = {n0 % 19}, n mod 23 = {n0 % 23}, "
      f"independent triple {search(n0)}")
x0, y0, z0 = (q((n0 - 111) // 190) for q in BLUEPRINT_TRIPLE[(190, 111)])
print(f"   proof's triple for it (t = {(n0 - 111) // 190}): {(x0, y0, z0)},"
      f" identity holds: {5 * x0 * y0 * z0 == n0 * (y0 * z0 + x0 * z0 + x0 * y0)}")

print("\nRESULT:", "all checks passed" if not fails else f"{len(fails)} FAILURES")
sys.exit(1 if fails else 0)
