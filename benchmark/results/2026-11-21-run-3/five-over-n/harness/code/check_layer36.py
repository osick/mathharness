"""Exploration for the statement "The class 1 modulo 5, outside 1 modulo 36" (layer-36).

Not a checked computation of the blueprint: the proof is the algebra in blueprint/layer-36.md and the
Lean theorems mod_15_11, mod_20_11, mod_45_31, mod_45_16. This script only tries to break them.

1. Coverage: every n in one period (and beyond) with n = 1 mod 5, gcd(n, 6) = 1, n != 1 mod 36
   lies in one of the four classes 11 mod 15, 11 mod 20, 31 mod 45, 16 mod 45.
2. The four triples: for t = 0 .. T-1 the triple (x, y, z) of each class consists of positive
   integers with 5xyz = n(yz + xz + xy), and 5/n = 1/x + 1/y + 1/z as exact fractions.
3. The triples as polynomial identities in t (exact integer coefficients, compared coefficientwise).
"""
from fractions import Fraction
from math import gcd

T = 20000

# class (M, r) -> t -> (x, y, z), with n = M t + r
TRIPLES = {
    (15, 11): lambda t: (3 * (t + 1), (15 * t + 11) * (3 * (t + 1)), (15 * t + 11) * (t + 1)),
    (20, 11): lambda t: (4 * t + 3, (20 * t + 11) * (4 * t + 3) * (t + 1), (20 * t + 11) * (t + 1)),
    (45, 31): lambda t: (9 * t + 8, (45 * t + 31) * (9 * t + 8) * (t + 1), (45 * t + 31) * (t + 1)),
    (45, 16): lambda t: (9 * t + 5,
                         (45 * t + 16) * (9 * t + 5) * (45 * t * t + 41 * t + 9),
                         45 * t * t + 41 * t + 9),
}


def in_statement(n):
    return n >= 2 and n % 5 == 1 and gcd(n, 6) == 1 and n % 36 != 1


def classes_of(n):
    return [(M, r) for (M, r) in TRIPLES if n % M == r]


def check_coverage(limit):
    bad = [n for n in range(2, limit) if in_statement(n) and not classes_of(n)]
    return bad


def check_triples():
    for (M, r), f in TRIPLES.items():
        for t in range(T):
            n = M * t + r
            x, y, z = f(t)
            assert x > 0 and y > 0 and z > 0, (M, r, t)
            assert 5 * x * y * z == n * (y * z + x * z + x * y), (M, r, t)
            assert Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z), (M, r, t)


# --- polynomials in t with integer coefficients, as lists [c0, c1, ...] ---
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


POLY = {
    (15, 11): ([3, 3], pmul([11, 15], [3, 3]), pmul([11, 15], [1, 1])),
    (20, 11): ([3, 4], pmul(pmul([11, 20], [3, 4]), [1, 1]), pmul([11, 20], [1, 1])),
    (45, 31): ([8, 9], pmul(pmul([31, 45], [8, 9]), [1, 1]), pmul([31, 45], [1, 1])),
    (45, 16): ([5, 9], pmul(pmul([16, 45], [5, 9]), [9, 41, 45]), [9, 41, 45]),
}


def check_polynomial_identities():
    for (M, r), (x, y, z) in POLY.items():
        n = [r, M]
        lhs = pmul([5], pmul(x, pmul(y, z)))
        rhs = pmul(n, padd(padd(pmul(y, z), pmul(x, z)), pmul(x, y)))
        assert pstrip(lhs) == pstrip(rhs), (M, r, lhs, rhs)


if __name__ == "__main__":
    limit = 5 * 36 * 50
    bad = check_coverage(limit)
    count = sum(1 for n in range(2, limit) if in_statement(n))
    print(f"coverage: {count} integers n < {limit} satisfy the hypotheses; not in any of the four classes: {bad}")
    assert not bad
    # the hypotheses are periodic modulo 180; per period there are this many residues
    per = [r for r in range(180) if r % 5 == 1 and gcd(r, 6) == 1 and r % 36 != 1]
    print(f"residues modulo 180 in the statement: {len(per)} -> {per}")
    for r in per:
        assert any(r % M == rr for (M, rr) in TRIPLES), r
    check_triples()
    print(f"triples: 5xyz = n(yz+xz+xy) and 5/n = 1/x+1/y+1/z hold for t < {T} in all four classes")
    check_polynomial_identities()
    print("polynomial identities in t: all four hold coefficientwise")
    # the smallest members, for the record
    for (M, r), f in TRIPLES.items():
        print(f"  n = {r} (class {r} mod {M}): (x, y, z) = {f(0)}")
