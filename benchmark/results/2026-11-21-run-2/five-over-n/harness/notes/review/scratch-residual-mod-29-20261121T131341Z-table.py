"""Referee scratch (residual-mod-29): check the table of the proof, row by row.

The rows are typed in by hand from the review packet (not taken from the author's generator).
Polynomials in k are lists of integer coefficients, lowest degree first.
"""
from math import gcd

M = 278460
P = 29
EXCL = {1, 2, 5, 6, 8, 11, 15, 18, 21, 22}

# a: (W, g, rho, type, c1, c2, q, t, s)
ROWS = {
    3: (290, 10, 61, "one", [2], [9, 29], [1], [14, 90, 145], [19, 151, 290]),
    4: (6090, 210, 3571, "one", [7], [107, 174], [1], [329, 1070, 870], [2196, 7316, 6090]),
    7: (435, 15, 181, "one", [1, 1], [87], [1], [149], [62, 149]),
    9: (29, 1, 9, "two", [2], [1, 3], [1], None, [3]),
    10: (435, 15, 271, "one", [3], [20, 29], [1], [69, 200, 145], [187, 571, 435]),
    12: (870, 30, 331, "one", [1], [12, 29], [6], [149, 720, 870], [137, 691, 870]),
    13: (29, 1, 13, "two", [3], [1, 2], [1], None, [2]),
    14: (29, 1, 14, "two", [1], [1, 2], [3], None, [2]),
    16: (145, 5, 16, "one", [1], [9, 29], [1], [14, 90, 145], [5, 61, 145]),
    17: (870, 30, 481, "one", [1], [17, 29], [6], [299, 1020, 870], [282, 991, 870]),
    19: (29, 1, 19, "two", [1], [2, 3], [2], None, [3]),
    20: (174, 6, 49, "two", [5], [2, 7], [1], None, [7]),
    23: (29, 1, 23, "two", [6], [1, 1], [1], None, [1]),
    24: (29, 1, 24, "two", [1], [5, 6], [1], None, [6]),
    25: (435, 15, 286, "one", [1, 1], [87], [1], [254], [167, 254]),
    26: (29, 1, 26, "two", [3], [1, 1], [2], None, [1]),
    27: (29, 1, 27, "two", [2], [1, 1], [3], None, [1]),
    28: (29, 1, 28, "two", [1], [1, 1], [6], None, [1]),
}


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def mul(p, q):
    if not p or not q:
        return []
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def ev(p, k):
    return sum(c * k**i for i, c in enumerate(p))


def main():
    assert M == 2**2 * 3**2 * 5 * 7 * 13 * 17
    assert gcd(M, P) == 1
    wanted = set(range(1, P)) - EXCL
    assert set(ROWS) == wanted, (sorted(set(ROWS) ^ wanted))
    assert len(wanted) == 18
    gs = set()
    for a, (W, g, rho, typ, c1, c2, q, t, s) in sorted(ROWS.items()):
        assert W == P * g
        assert M % g == 0
        assert gcd(g, P) == 1
        assert 0 <= rho < W
        assert rho % g == 1 % g
        assert rho % P == a
        gs.add(g)
        # coefficients non-negative, constant terms of c1, c2, q, s positive
        for name, poly in (("c1", c1), ("c2", c2), ("q", q), ("s", s)):
            assert all(c >= 0 for c in poly), (a, name)
            assert poly[0] > 0, (a, name)
        if t is not None:
            assert all(c >= 0 for c in t), (a, "t")
        n = [rho, W]
        if typ == "one":
            assert t is not None
            # c1 t = c2 + s
            assert mul(c1, t) == add(c2, s), (a, "c1 t = c2 + s", mul(c1, t), add(c2, s))
            # n t + 1 = 5 c2 q s
            assert add(mul(n, t), [1]) == mul([5], mul(c2, mul(q, s))), (a, "nt+1")
        else:
            assert t is None
            lhs = add(add(mul(n, s), c1), c2)
            rhs = mul([5], mul(mul(c1, c2), mul(q, s)))
            assert lhs == rhs, (a, "type two", lhs, rhs)
        # and numerically: the explicit triple that the two lemmas produce, in the Lean form
        for k in range(0, 400):
            nn = W * k + rho
            C1, C2, Q, S = ev(c1, k), ev(c2, k), ev(q, k), ev(s, k)
            assert min(C1, C2, Q, S) > 0
            if typ == "one":
                T = ev(t, k)
                assert T >= 0
                assert C1 * T == C2 + S and nn * T + 1 == 5 * C2 * Q * S
                x, y, z = C1 * Q * S, C1 * C2 * Q, nn * C2 * Q * S
            else:
                assert nn * S + C1 + C2 == 5 * C1 * C2 * Q * S
                x, y, z = C1 * C2 * Q, nn * C2 * Q * S, nn * C1 * Q * S
            if nn >= 1:
                assert x > 0 and y > 0 and z > 0
                assert 5 * x * y * z == nn * (y * z + x * z + x * y), (a, k)
        print("row a =", a, "ok: W, g, rho, signs, identity as polynomials, k = 0..399 numerically")
    print("values of g that occur:", sorted(gs))
    assert gs == {1, 5, 6, 10, 15, 30, 210}

    # the case a = 0
    assert 5 * 6 * 175 * 30450 == 159862500
    assert 175 * 30450 + 6 * 30450 + 6 * 175 == 5512500
    assert 29 * 5512500 == 159862500
    for k in range(1, 400):
        x, y, z = 6 * k, 175 * k, 30450 * k
        assert 5 * x * y * z == 29 * k * (y * z + x * z + x * y)
    print("case a = 0 ok")

    # the two worked examples in the text
    # a = 3: n t + 1 = 42050k^3 + 34945k^2 + 9550k + 855
    W, g, rho, typ, c1, c2, q, t, s = ROWS[3]
    assert mul(c1, t) == [28, 180, 290]
    assert add(mul([rho, W], t), [1]) == [855, 9550, 34945, 42050]
    W, g, rho, typ, c1, c2, q, t, s = ROWS[9]
    assert add(add(mul([rho, W], s), c1), c2) == [30, 90]
    print("worked examples ok")

    # the whole statement, directly: every n in the class up to a bound, through the table
    cnt = 0
    for j in range(1, 200001):
        n = M * j + 1
        a = n % P
        if a in EXCL:
            continue
        cnt += 1
        if a == 0:
            k = n // P
            x, y, z = 6 * k, 175 * k, 30450 * k
        else:
            W, g, rho, typ, c1, c2, q, t, s = ROWS[a]
            assert n % W == rho, (n, a)
            k = (n - rho) // W
            C1, C2, Q, S = ev(c1, k), ev(c2, k), ev(q, k), ev(s, k)
            if typ == "one":
                x, y, z = C1 * Q * S, C1 * C2 * Q, n * C2 * Q * S
            else:
                x, y, z = C1 * C2 * Q, n * C2 * Q * S, n * C1 * Q * S
        assert x > 0 and y > 0 and z > 0
        assert 5 * x * y * z == n * (y * z + x * z + x * y), n
    print("first 200000 members of the class 1 mod 278460:", cnt, "non-excluded, all solved through the table")


if __name__ == "__main__":
    main()
