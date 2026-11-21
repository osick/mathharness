"""Referee scratch for residual-mod-23: check every row of the table in the proof.

The rows are typed in here by hand from the packet (not read from code/ or lean/).
Polynomials in k are lists of integer coefficients, lowest degree first.
"""
from math import gcd

M = 278460


def padd(p, q):
    n = max(len(p), len(q))
    r = [0] * n
    for i, c in enumerate(p):
        r[i] += c
    for i, c in enumerate(q):
        r[i] += c
    return trim(r)


def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def ev(p, k):
    return sum(c * k**i for i, c in enumerate(p))


# a: (W, g, rho, type, c1, c2, q, t, s)   t is None for type two
ROWS = {
    2: (299, 13, 209, "two", [3], [7, 10], [2], None, [10]),
    3: (69, 3, 49, "two", [2], [5, 7], [1], None, [7]),
    5: (115, 5, 51, "one", [3, 1], [23], [1], [9], [4, 9]),
    7: (690, 30, 421, "one", [1, 1], [23], [6], [59], [36, 59]),
    8: (69, 3, 31, "two", [7], [1, 2], [1], None, [2]),
    9: (69, 3, 55, "two", [14], [1, 1], [1], None, [1]),
    10: (690, 30, 631, "one", [1, 1], [23], [6], [269], [246, 269]),
    11: (69, 3, 34, "two", [1], [1, 2], [7], None, [2]),
    12: (299, 13, 196, "two", [10], [2, 3], [2], None, [3]),
    13: (1449, 63, 1324, "two", [5], [53, 58], [1], None, [58]),
    14: (115, 5, 106, "one", [1, 1], [23], [1], [294], [271, 294]),
    15: (115, 5, 61, "one", [1, 1], [23], [1], [49], [26, 49]),
    16: (690, 30, 361, "one", [2], [43, 69], [1], [134, 430, 345], [225, 791, 690]),
    17: (115, 5, 86, "one", [1, 1], [1], [23], [4], [3, 4]),
    18: (69, 3, 64, "two", [1], [13, 14], [1], None, [14]),
    19: (115, 5, 111, "one", [1, 1], [1], [23], [29], [28, 29]),
    20: (115, 5, 66, "one", [1, 1], [23], [1], [54], [31, 54]),
    21: (69, 3, 67, "two", [2], [1, 1], [7], None, [1]),
    22: (115, 5, 91, "one", [1], [1], [19, 24], [24], [23]),
}

assert M == 2**2 * 3**2 * 5 * 7 * 13 * 17 and gcd(M, 23) == 1
assert sorted(ROWS) == [a for a in range(1, 23) if a not in (1, 4, 6)]
assert len(ROWS) == 19

for a, (W, g, rho, typ, c1, c2, q, t, s) in sorted(ROWS.items()):
    # the congruence bookkeeping
    assert W == 23 * g, a
    assert M % g == 0, a
    assert gcd(g, 23) == 1, a
    assert 0 <= rho < W, a
    assert rho % g == 1, a
    assert rho % 23 == a, a
    # coefficients non-negative, constant terms of c1, c2, q, s positive
    for p in (c1, c2, q, s):
        assert all(c >= 0 for c in p) and p[0] > 0, a
    n = [rho, W]
    if typ == "one":
        assert all(c >= 0 for c in t), a
        lhs1, rhs1 = pmul(c1, t), padd(c2, s)
        lhs2, rhs2 = padd(pmul(n, t), [1]), pmul([5], pmul(c2, pmul(q, s)))
        assert lhs1 == rhs1, (a, lhs1, rhs1)
        assert lhs2 == rhs2, (a, lhs2, rhs2)
    else:
        assert t is None
        lhs = padd(pmul(n, s), padd(c1, c2))
        rhs = pmul([5], pmul(c1, pmul(c2, pmul(q, s))))
        assert lhs == rhs, (a, lhs, rhs)
    # and, independently of the two lemmas, the explicit triple for many k
    for k in list(range(0, 400)) + [10**6 + 7, 10**12 + 39]:
        nn = W * k + rho
        C1, C2, Q, S = ev(c1, k), ev(c2, k), ev(q, k), ev(s, k)
        assert min(C1, C2, Q, S) > 0
        if typ == "one":
            x, y, z = C1 * C2 * Q, S * nn * C2 * Q, S * C1 * Q
        else:
            x, y, z = C1 * C2 * Q, S * nn * C2 * Q, S * nn * C1 * Q
        assert min(x, y, z) > 0
        assert 5 * x * y * z == nn * (y * z + x * z + x * y), (a, k)
    print(f"a={a:2d} W={W:4d} g={g:2d} rho={rho:4d} type {typ}: ok")

# the worked examples printed in the proof
k_poly = lambda *c: list(c)
assert padd(pmul([49, 69], [7]), padd([2], [5, 7])) == [350, 490]
assert pmul([5 * 2 * 1 * 7], [5, 7]) == [350, 490]
assert pmul([9], [3, 1]) == [27, 9] == padd([23], [4, 9])
assert padd(pmul([9], [51, 115]), [1]) == [460, 1035] == pmul([5 * 23], [4, 9])
assert pmul([2], [134, 430, 345]) == [268, 860, 690] == padd([43, 69], [225, 791, 690])
assert padd(pmul([361, 690], [134, 430, 345]), [1]) == [48375, 247690, 421245, 238050]
assert pmul([5], pmul([43, 69], [225, 791, 690])) == [48375, 247690, 421245, 238050]
# the case a = 0
assert 6670 == 5 * 1334 == 58 * 115 and 1334 + 115 + 1 == 1450 and 1450 * 23 == 33350 == 5 * 6670
for k in range(1, 2000):
    x, y, z, nn = 5 * k, 58 * k, 6670 * k, 23 * k
    assert 5 * x * y * z == nn * (y * z + x * z + x * y)
print("worked examples and the case a = 0: ok")

# the reduction itself: every n = 1 mod M with n mod 23 = a lies in the class rho mod W of its row
for a in range(23):
    # the class n = 1 mod M, n = a mod 23 is one class mod 23 M; take its least member and some more
    n0 = next(n for n in range(1, 23 * M, M) if n % 23 == a)
    assert n0 % M == 1 and n0 % 23 == a
    if a in ROWS:
        W, g, rho = ROWS[a][:3]
        assert (23 * M) % W == 0
        assert n0 % W == rho, (a, n0 % W, rho)
print("reduction to the class rho mod W for all 19 rows: ok")
print("least members:", {a: next(n for n in range(1, 23 * M, M) if n % 23 == a) for a in range(23)})
