"""Referee's independent checks for cover-278460.  Written from the packet only."""
from fractions import Fraction
from math import gcd

L1 = 278460
E1 = [1, 13861, 22681, 25201, 32761, 46621, 47881, 64261, 65521, 71821, 88201, 90721, 97021,
      98281, 107101, 114661, 120961, 128521, 129781, 131041, 139861, 153721, 161281, 162541, 163801,
      172621, 194041, 195301, 196561, 219241, 221761, 228061, 235621, 238141, 243181, 259561, 260821,
      262081, 270901]
assert len(E1) == 39 and len(set(E1)) == 39 and E1 == sorted(E1)
assert L1 == 4 * 9 * 5 * 7 * 13 * 17 == 1260 * 13 * 17


def solvable_eq(n, x, y, z):
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


# ---- the four families, as stated in the packet --------------------------------------------
def famA(n, a, b, c, k, d):
    assert n >= 1 and min(a, b, c, d) > 0 and k >= 0
    assert a + b == c * k and n + k == 5 * a * b * d
    return (a * b * d, a * c * d * n, b * c * d * n)


def famC(n, a, b, c, k, d):
    assert n >= 1 and min(a, b, c, d) > 0 and k >= 0
    assert a + b == c * k and n * k + 1 == 5 * a * b * d
    return (a * b * d * n, a * c * d, b * c * d)


def famB(n, w, e1, f1, e2, f2, s):
    assert n >= 1 and w > 0 and s > 0 and min(e1, f1, e2, f2) >= 0
    assert w == e1 * f1 == e2 * f2 and e1 + n * e2 + s == 5 * w * s
    return (n * w, s * n * f1, s * f2)


def famD(n, m, x, e1, f1, e2, f2, s):
    assert n >= 1 and x > 0 and s > 0 and min(m, e1, f1, e2, f2) >= 0
    assert 5 * x == n + m and x == e1 * f1 == e2 * f2 and e1 + n * e2 == m * s
    return (x, s * n * f1, s * f2)


# ---- Step 1: the 22 rows, typed in from the packet -----------------------------------------
rows = [
    (9, 4, lambda t, n: famB(n, 2, 1, 2, 2, 1, 2 * t + 1)),
    (9, 7, lambda t, n: famB(n, 2, 2, 1, 1, 2, t + 1)),
    (34, 27, lambda t, n: famB(n, 7, 7, 1, 1, 7, t + 1)),
    (34, 29, lambda t, n: famB(n, 7, 1, 7, 7, 1, 7 * t + 6)),
    (34, 33, lambda t, n: famB(n, 7, 1, 7, 1, 7, t + 1)),
    (39, 19, lambda t, n: famB(n, 8, 1, 8, 2, 4, 2 * t + 1)),
    (39, 31, lambda t, n: famB(n, 8, 8, 1, 1, 8, t + 1)),
    (39, 34, lambda t, n: famB(n, 8, 1, 8, 8, 1, 8 * t + 7)),
    (39, 37, lambda t, n: famB(n, 8, 2, 4, 1, 8, t + 1)),
    (65, 51, lambda t, n: famA(n, 1, 13, 1, 14, t + 1)),
    (85, 66, lambda t, n: famC(n, 1, 17, 2, 9, 9 * t + 7)),
    (85, 76, lambda t, n: famA(n, 1, 17, 2, 9, t + 1)),
    (119, 99, lambda t, n: famB(n, 24, 1, 24, 6, 4, 6 * t + 5)),
    (119, 113, lambda t, n: famB(n, 24, 6, 4, 1, 24, t + 1)),
    (130, 101, lambda t, n: famC(n, 1, 26, 3, 9, 9 * t + 7)),
    (130, 121, lambda t, n: famA(n, 1, 26, 3, 9, t + 1)),
    (6630, 6481, lambda t, n: famC(n, 3, 442, 5, 89, 89 * t + 87)),
    (6630, 6541, lambda t, n: famA(n, 3, 442, 5, 89, t + 1)),
    (9945, 2746, lambda t, n: famC(n, 17, 117, 1, 134, 134 * t + 37)),
    (9945, 9811, lambda t, n: famA(n, 17, 117, 1, 134, t + 1)),
    (19890, 8011, lambda t, n: famD(n, 234, 3978 * t + 1649, 1, 3978 * t + 1649, 17, 234 * t + 97, 1445 * t + 582)),
    (19890, 15661, lambda t, n: famD(n, 234, 3978 * t + 3179, 17, 234 * t + 187, 1, 3978 * t + 3179, 85 * t + 67)),
]
assert len(rows) == 22
# every identity in a row is linear in t (the hypotheses are affine in t once the parameters are
# affine in t and n is affine in t - except the products e*f in case D, which are checked to be
# affine too because one factor is constant).  An affine identity that holds at two values of t
# holds for all t; we test 2000 values, and the final Solvable equation as well.
for M, r, f in rows:
    for t in range(2000):
        n = M * t + r
        x, y, z = f(t, n)
        assert solvable_eq(n, x, y, z), (M, r, t)
        assert Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
print("Step 1: 22 rows, hypotheses and final equation hold for t = 0..1999")

# ---- Step 2 ---------------------------------------------------------------------------------
assert solvable_eq(13, 3, 20, 780) and solvable_eq(17, 4, 23, 1564)
print("Step 2: 13 and 17 solvable with the stated triples")

# ---- Step 3: the cover, by brute force over all residues mod L1 ------------------------------
for M, r, _ in rows:
    assert L1 % M == 0, M
Eset = set(E1)
uncovered = []
for rho in range(L1):
    cov = (rho % 420 != 1) or rho % 13 == 0 or rho % 17 == 0 or any(rho % M == r for M, r, _ in rows)
    if not cov:
        uncovered.append(rho)
assert uncovered == E1, (len(uncovered), sorted(set(uncovered) ^ Eset)[:10])
print("Step 3: residues mod L1 outside all classes are exactly E1 (39 residues)")

# each row is necessary? (not needed for correctness; informational)
for i, (M, r, _) in enumerate(rows):
    others = rows[:i] + rows[i + 1:]
    extra = [rho for rho in range(1, L1, 420)
             if rho % 13 and rho % 17 and not any(rho % M2 == r2 for M2, r2, _ in others)]
    print(f"  row {r} mod {M}: removes {len(extra) - 39} residues from the leftover")

# the table of 39 residues in Step 3
table = {
    1: {1: 1, 2: 32761, 3: 65521, 4: 98281, 5: 131041, 6: 163801, 7: 196561, 9: 262081, 13: 114661},
    2: {1: 64261, 2: 97021, 3: 129781, 4: 162541, 5: 195301, 6: 228061, 7: 260821, 9: 47881},
    3: {1: 128521, 2: 161281, 3: 194041, 5: 259561, 6: 13861, 7: 46621, 13: 243181},
    7: {1: 107101, 2: 139861, 3: 172621, 5: 238141, 6: 270901, 7: 25201, 9: 90721, 13: 221761},
    9: {1: 235621, 3: 22681, 5: 88201, 6: 120961, 7: 153721, 9: 219241, 13: 71821},
}
vals = []
for a, row in table.items():
    for b, rho in row.items():
        assert rho % 1260 == 1 and rho % 13 == a and rho % 17 == b and 0 <= rho < L1, (a, b, rho)
        vals.append(rho)
assert sorted(vals) == E1
print("Step 3 table: 39 entries, each has the right residues, and together they are E1")

# CRT claims in the bullets
assert [x % 13 for x in (19, 31, 34, 37)] == [6, 5, 8, 11] and all(x % 3 == 1 for x in (19, 31, 34, 37))
assert 51 % 13 == 12 and 51 % 5 == 1
assert (101 % 13, 101 % 10, 121 % 13, 121 % 10) == (10, 1, 4, 1)
assert [(x % 17, x % 2) for x in (27, 29, 33)] == [(10, 1), (12, 1), (16, 1)]
assert (66 % 17, 66 % 5, 76 % 17, 76 % 5) == (15, 1, 8, 1)
assert (99 % 17, 99 % 7, 113 % 17, 113 % 7) == (14, 1, 11, 1)
for M, r, base, ab in [(6630, 6481, 30, (7, 4)), (6630, 6541, 30, (2, 13)), (9945, 2746, 45, (3, 9)),
                       (9945, 9811, 45, (9, 2)), (19890, 8011, 90, (3, 4)), (19890, 15661, 90, (9, 4))]:
    assert M == base * 13 * 17 and r % base == 1 and (r % 13, r % 17) == ab
assert gcd(30, 13 * 17) == gcd(45, 13 * 17) == gcd(90, 13 * 17) == 1
print("Step 3 bullets: all residue claims hold")

# ---- attempt to refute: brute force for small n ---------------------------------------------
def brute(n):
    # 5/n = 1/x+1/y+1/z, x<=y<=z ; x in (n/5, 3n/5]
    for x in range(n // 5 + 1, 3 * n // 5 + 1):
        rem = Fraction(5, n) - Fraction(1, x)
        if rem <= 0:
            continue
        p, q = rem.numerator, rem.denominator
        # 1/y + 1/z = p/q, y in (q/p, 2q/p]
        for y in range(max(x, q // p + 1), 2 * q // p + 1):
            r2 = rem - Fraction(1, y)
            if r2 > 0 and r2.numerator == 1:
                return (x, y, r2.denominator)
    return None


bad = [n for n in range(2, 1500) if brute(n) is None]
print("brute force 2..1499: unsolvable n =", bad)
