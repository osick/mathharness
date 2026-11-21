"""Exploration for the statement "The class 1 modulo 10, outside 0 and 1 modulo 7" (layer-7).

Not a checked computation of the blueprint: the proof is the algebra in blueprint/layer-7.md and the
Lean theorems mod_35_16, mod_35_31, mod_70_11, mod_35_26, mod_35_6. This script only tries to break them.

1. Coverage: every n in one period (and beyond) with n = 1 mod 10 and n != 0, 1 mod 7 lies in one of
   the five classes 16 mod 35, 31 mod 35, 11 mod 70, 26 mod 35, 6 mod 35.
2. The divisor-pair data: for t = 0 .. T-1 and each class, 5x = n + a, d1 | nx, d2 | nx, a | d1 + d2,
   and the triple (x, y, z) built from them equals the triple written in the proof, consists of positive
   integers, and satisfies 5xyz = n(yz + xz + xy) and 5/n = 1/x + 1/y + 1/z as exact fractions.
3. The triples as polynomial identities (exact integer coefficients, compared coefficientwise): in t for
   the three classes without a division by 2, in u for the two classes 16 mod 35 and 6 mod 35 split by
   the parity of t (t = 2u and t = 2u + 1), as in the Lean proofs.
"""
from fractions import Fraction

T = 20000


def half(m):
    assert m % 2 == 0, m
    return m // 2


# class (M, r) -> t -> (a, x, d1, d2), with n = M t + r
DATA = {
    (35, 16): lambda t: (14, 7 * t + 6, 35 * t + 16, (35 * t + 16) * (7 * t + 6)),
    (35, 31): lambda t: (4, 7 * (t + 1), 1, 7),
    (70, 11): lambda t: (14, 14 * t + 5, 1, (70 * t + 11) * (14 * t + 5)),
    (35, 26): lambda t: (9, 7 * (t + 1), t + 1, 35 * t + 26),
    (35, 6): lambda t: (14, 7 * t + 4, 7 * t + 4, (35 * t + 6) * (7 * t + 4)),
}

# class (M, r) -> t -> (x, y, z) as written in the proof, with n = M t + r
TRIPLES = {
    (35, 16): lambda t: (7 * t + 6,
                         (7 * t + 6) * half((35 * t + 16) * (t + 1)),
                         half((35 * t + 16) * (t + 1))),
    (35, 31): lambda t: (7 * (t + 1), 14 * (35 * t + 31) * (t + 1), 2 * (35 * t + 31) * (t + 1)),
    (70, 11): lambda t: (14 * t + 5,
                         (70 * t + 11) * (14 * t + 5) * (70 * t * t + 36 * t + 4),
                         70 * t * t + 36 * t + 4),
    (35, 26): lambda t: (7 * (t + 1), 7 * (35 * t + 26) * (4 * t + 3), 7 * (t + 1) * (4 * t + 3)),
    (35, 6): lambda t: (7 * t + 4,
                        (35 * t + 6) * half((7 * t + 4) * (5 * t + 1)),
                        half((7 * t + 4) * (5 * t + 1))),
}


def in_statement(n):
    return n >= 2 and n % 10 == 1 and n % 7 not in (0, 1)


def classes_of(n):
    return [(M, r) for (M, r) in TRIPLES if n % M == r]


def check_coverage(limit):
    return [n for n in range(2, limit) if in_statement(n) and not classes_of(n)]


def check_triples():
    for (M, r), f in TRIPLES.items():
        for t in range(T):
            n = M * t + r
            a, x, d1, d2 = DATA[(M, r)](t)
            assert a > 0 and 5 * x == n + a, (M, r, t)
            assert d1 > 0 and d2 > 0 and (n * x) % d1 == 0 and (n * x) % d2 == 0, (M, r, t)
            assert (d1 + d2) % a == 0, (M, r, t)
            s = (d1 + d2) // a
            x1, y, z = f(t)
            assert (x1, y, z) == (x, (n * x // d1) * s, (n * x // d2) * s), (M, r, t)
            assert x > 0 and y > 0 and z > 0, (M, r, t)
            assert 5 * x * y * z == n * (y * z + x * z + x * y), (M, r, t)
            assert Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z), (M, r, t)


# --- polynomials in one variable with integer coefficients, as lists [c0, c1, ...] ---
def padd(p, q):
    m = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(m)]


def pmul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def pstrip(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


# name -> (n, x, y, z) as polynomials; these are the triples of the Lean proofs
POLY = {
    "31 mod 35, in t": ([31, 35], [7, 7], pmul([14], pmul([31, 35], [1, 1])), pmul([2], pmul([31, 35], [1, 1]))),
    "11 mod 70, in t": ([11, 70], [5, 14], pmul(pmul([11, 70], [5, 14]), [4, 36, 70]), [4, 36, 70]),
    "26 mod 35, in t": ([26, 35], [7, 7], pmul([7], pmul([26, 35], [3, 4])), pmul([7], pmul([1, 1], [3, 4]))),
    # 16 mod 35 with t = 2u: n = 70u + 16, x = 14u + 6, s = (35u + 8)(2u + 1)
    "16 mod 35, t = 2u": ([16, 70], [6, 14], pmul([6, 14], pmul([8, 35], [1, 2])), pmul([8, 35], [1, 2])),
    # 16 mod 35 with t = 2u + 1: n = 70u + 51, x = 14u + 13, s = (70u + 51)(u + 1)
    "16 mod 35, t = 2u+1": ([51, 70], [13, 14], pmul([13, 14], pmul([51, 70], [1, 1])), pmul([51, 70], [1, 1])),
    # 6 mod 35 with t = 2u: n = 70u + 6, x = 14u + 4, s = (7u + 2)(10u + 1)
    "6 mod 35, t = 2u": ([6, 70], [4, 14], pmul([6, 70], pmul([2, 7], [1, 10])), pmul([2, 7], [1, 10])),
    # 6 mod 35 with t = 2u + 1: n = 70u + 41, x = 14u + 11, s = (14u + 11)(5u + 3)
    "6 mod 35, t = 2u+1": ([41, 70], [11, 14], pmul([41, 70], pmul([11, 14], [3, 5])), pmul([11, 14], [3, 5])),
}


def peval(p, v):
    return sum(c * v ** i for i, c in enumerate(p))


def check_polynomial_identities():
    for name, (n, x, y, z) in POLY.items():
        lhs = pmul([5], pmul(x, pmul(y, z)))
        rhs = pmul(n, padd(padd(pmul(y, z), pmul(x, z)), pmul(x, y)))
        assert pstrip(lhs) == pstrip(rhs), (name, lhs, rhs)


def check_parity_split():
    """The polynomials in u agree with the triples in t at t = 2u and t = 2u + 1."""
    for (M, r), even, odd in (((35, 16), "16 mod 35, t = 2u", "16 mod 35, t = 2u+1"),
                              ((35, 6), "6 mod 35, t = 2u", "6 mod 35, t = 2u+1")):
        for u in range(2000):
            for name, t in ((even, 2 * u), (odd, 2 * u + 1)):
                n, x, y, z = POLY[name]
                assert peval(n, u) == M * t + r, (name, u)
                assert (peval(x, u), peval(y, u), peval(z, u)) == TRIPLES[(M, r)](t), (name, u)


if __name__ == "__main__":
    limit = 70 * 200
    bad = check_coverage(limit)
    count = sum(1 for n in range(2, limit) if in_statement(n))
    print(f"coverage: {count} integers n < {limit} satisfy the hypotheses; not in any of the five classes: {bad}")
    assert not bad
    # the hypotheses are periodic modulo 70; per period there are this many residues
    per = [r for r in range(70) if r % 10 == 1 and r % 7 not in (0, 1)]
    print(f"residues modulo 70 in the statement: {len(per)} -> {per}")
    for r in per:
        assert any(r % M == rr for (M, rr) in TRIPLES), r
    check_triples()
    print(f"divisor-pair data and triples: all conditions, 5xyz = n(yz+xz+xy) and 5/n = 1/x+1/y+1/z "
          f"hold for t < {T} in all five classes")
    check_polynomial_identities()
    print(f"polynomial identities: all {len(POLY)} hold coefficientwise")
    check_parity_split()
    print("parity split: the polynomials in u agree with the triples in t for u < 2000")
    # the smallest members with n >= 2, for the record
    for (M, r), f in TRIPLES.items():
        print(f"  n = {r} (class {r} mod {M}): (x, y, z) = {f(0)}")
