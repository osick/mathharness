"""Referee's independent checks for cover-one-278460 (exact integers / Fractions only).

Does not import anything from the project.
"""
from fractions import Fraction
from math import isqrt

L = 278460


def solvable_search(n, xmax_factor=1):
    """Independent brute-force search for 5/n = 1/x + 1/y + 1/z, x <= y <= z.

    x ranges over n/5 < x <= 3n/5, y over the range forced by x; z is determined.
    Returns a solution or None (complete search: None means NOT solvable).
    """
    for x in range(n // 5 + 1, 3 * n // 5 + 1):
        # remaining r = 5/n - 1/x = (5x - n) / (n x) = p / q
        p = 5 * x - n
        q = n * x
        if p <= 0:
            continue
        # 1/y + 1/z = p/q, y <= z: q/p < y <= 2q/p
        ylo = max(x, q // p + 1)
        yhi = 2 * q // p
        for y in range(ylo, yhi + 1):
            num = p * y - q
            if num > 0 and (q * y) % num == 0:
                z = q * y // num
                return x, y, z
    return None


def is_solution(n, x, y, z):
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


# --- Attempt 1: complete brute force over small n, no formulas ---------------------
bad = []
for n in range(2, 1501):
    s = solvable_search(n)
    if s is None:
        bad.append(n)
    else:
        assert is_solution(n, *s)
        assert Fraction(5, n) == Fraction(1, s[0]) + Fraction(1, s[1]) + Fraction(1, s[2])
print("attempt 1: unsolvable n in [2,1500] by complete search:", bad)

# --- Attempt 2: the two classes, with the certificate of the proof -----------------
def cert(n, b0):
    assert n % 1190 == {13: 421, 21: 701}[b0]
    t = n // 1190
    b = 34 * t + b0
    c, d, m = 1, 7, 34
    assert n + m == 5 * b * c * d
    assert (5 * b * b * d + 1) % m == 0
    k = (5 * b * b * d + 1) // m
    a = c * k - b
    assert a > 0 and a + b == c * k and n * k + 1 == 5 * a * b * d
    x, y, z = a * b * d * n, a * c * d, b * c * d
    assert is_solution(n, x, y, z)
    assert Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
    return t, a, b, k


for t in list(range(0, 3000)) + [10**6, 10**9 + 7, 10**30 + 1]:
    t1, a, b, k = cert(1190 * t + 421, 13)
    assert k == 1190 * t * t + 910 * t + 174 and a == 1190 * t * t + 876 * t + 161
    t1, a, b, k = cert(1190 * t + 701, 21)
    assert k == 1190 * t * t + 1470 * t + 454 and a == 1190 * t * t + 1436 * t + 433
print("attempt 2: certificate valid for t < 3000 and three large t, both classes")

# boundary: smallest members n = 421 and n = 701 (t = 0)
print("  t=0:", cert(421, 13), cert(701, 21))

# --- Attempt 3: the residues 98281 and 114661 themselves ---------------------------
assert L == 1190 * 234
assert 98281 == 1190 * 82 + 701 and 114661 == 1190 * 96 + 421
for e, b0 in ((98281, 21), (114661, 13)):
    for j in range(0, 2000):
        n = L * j + e
        cert(n, b0)
print("attempt 3: n = 278460 j + e, e in {98281,114661}, j < 2000: certificate valid")

# --- Attempt 4: polynomial identities, coefficient by coefficient ------------------
def polymul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def polyadd(p, q):
    n = max(len(p), len(q))
    p = p + [0] * (n - len(p))
    q = q + [0] * (n - len(q))
    return [x + y for x, y in zip(p, q)]


def scal(s, p):
    return [s * x for x in p]


for r, b, k, a in (
    (421, [13, 34], [174, 910, 1190], [161, 876, 1190]),
    (701, [21, 34], [454, 1470, 1190], [433, 1436, 1190]),
):
    n = [r, 1190]
    # a + b = 1 * k
    assert polyadd(a, b) == k
    # n k + 1 = 5 a b 7
    lhs = polyadd(polymul(n, k), [1])
    rhs = scal(35, polymul(a, b))
    assert lhs == rhs, (lhs, rhs)
    # 34 k = 35 b^2 + 1,  n + 34 = 35 b
    assert scal(34, k) == polyadd(scal(35, polymul(b, b)), [1])
    assert polyadd(n, [34]) == scal(35, b)
    # the Lean goal after substitution: 5 x y z = n (yz + xz + xy), x = a b d n, y = a c d, z = b c d
    x = scal(7, polymul(polymul(a, b), n))
    y = scal(7, a)
    z = scal(7, b)
    L5 = scal(5, polymul(polymul(x, y), z))
    R = polymul(n, polyadd(polyadd(polymul(y, z), polymul(x, z)), polymul(x, y)))
    assert L5 == R
    assert all(co > 0 for co in a) and all(co > 0 for co in b) and all(co > 0 for co in k)
print("attempt 4: identities hold as polynomials in t, all coefficients of a, b, k positive")

# --- Attempt 5: does the statement need the excluded class? n = 1 is not solvable --
print("n = 1 by complete search:", solvable_search(1), "(None expected: 5 > 3)")
