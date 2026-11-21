"""Exploration for the statement "The class 1 modulo 2730, outside 1, 4, 6 and 12 modulo 23" (layer-23).

Not a checked computation of the blueprint: the proof is the algebra in blueprint/layer-23.md and the
Lean theorems mod_23_0, mod_8970_8581, mod_690_601, mod_115_51, mod_690_421, mod_345_31, mod_115_101,
mod_690_631, mod_690_241, mod_2415_841, mod_115_106, mod_115_61, mod_690_361, mod_115_86, mod_115_41,
mod_115_111, mod_115_66, mod_690_481, mod_115_91.  This script only tries to break them.

1. Coverage: every n in one period (and beyond) with n = 1 mod 2730 and n != 1, 4, 6, 12 mod 23 lies in
   the class that the proof assigns to its residue modulo 23 (the class 0 mod 23 for the residue 0).
2. The divisor-pair data: for t = 0 .. T-1 and each of the eighteen classes, 5x = n + a, d1 | nx,
   d2 | nx, a | d1 + d2, and the triple (x, y, z) built from them equals the triple written in the proof,
   consists of positive integers, and satisfies 5xyz = n(yz + xz + xy) and 5/n = 1/x + 1/y + 1/z as exact
   fractions.  The multiples of 23: the triple (5k, 58k, 6670k) for n = 23k, k = 1 .. T.
3. The triples of the Lean proofs as polynomial identities in t (exact integer coefficients, compared
   coefficientwise), and that these polynomials are the triples of 2.
4. Each class also holds for the n in it that are NOT 1 mod 2730 (the Lean theorems have no such
   hypothesis): this is part of 2, because t runs over all t >= 0.
5. The residual class: the classes modulo 6404580 = 278460 * 23 that are 1 mod 278460 and are not covered
   by the layer are exactly those with residue 1, 4, 6, 12 modulo 23.
"""
from fractions import Fraction

T = 20000

EXCLUDED = (1, 4, 6, 12)

# residue of n modulo 23 -> class (M, r)
CLASS_OF_RESIDUE = {
    2: (8970, 8581),
    3: (690, 601),
    5: (115, 51),
    7: (690, 421),
    8: (345, 31),
    9: (115, 101),
    10: (690, 631),
    11: (690, 241),
    13: (2415, 841),
    14: (115, 106),
    15: (115, 61),
    16: (690, 361),
    17: (115, 86),
    18: (115, 41),
    19: (115, 111),
    20: (115, 66),
    21: (690, 481),
    22: (115, 91),
}

# the number m in {5, 15, 30, 105, 390} named in Step 1 for each residue
M_OF_RESIDUE = {2: 390, 3: 30, 5: 5, 7: 30, 8: 15, 9: 5, 10: 30, 11: 30, 13: 105, 14: 5, 15: 5, 16: 30,
                17: 5, 18: 5, 19: 5, 20: 5, 21: 30, 22: 5}

# class (M, r) -> t -> (a, x, d1, d2), with n = M t + r
DATA = {
    (8970, 8581): lambda t: (299, 1794 * t + 1776, 299 * t + 296, 3),
    (690, 601): lambda t: (69, 138 * t + 134, 2, 69 * t + 67),
    (115, 51): lambda t: (294, 23 * (t + 3), t + 3, 23 * (115 * t + 51)),
    (690, 421): lambda t: (269, 138 * (t + 1), t + 1, 23 * (690 * t + 421)),
    (345, 31): lambda t: (69, 69 * t + 20, 1, (345 * t + 31) * (69 * t + 20)),
    (115, 101): lambda t: (14, 23 * (t + 1), t + 1, 23 * (115 * t + 101)),
    (690, 631): lambda t: (59, 138 * (t + 1), t + 1, 23 * (690 * t + 631)),
    (690, 241): lambda t: (69, 138 * t + 62, 1, 2 * (690 * t + 241)),
    (2415, 841): lambda t: (69, 483 * t + 182, 7, (2415 * t + 841) * (69 * t + 26)),
    (115, 106): lambda t: (9, 23 * (t + 1), t + 1, 23 * (115 * t + 106)),
    (115, 61): lambda t: (54, 23 * (t + 1), t + 1, 23 * (115 * t + 61)),
    (690, 361): lambda t: (69, 138 * t + 86, 2, (690 * t + 361) * (69 * t + 43)),
    (115, 86): lambda t: (29, 23 * (t + 1), t + 1, 115 * t + 86),
    (115, 41): lambda t: (189, 23 * (t + 2), t + 2, 23 * (115 * t + 41)),
    (115, 111): lambda t: (4, 23 * (t + 1), 1, 23),
    (115, 66): lambda t: (49, 23 * (t + 1), t + 1, 23 * (115 * t + 66)),
    (690, 481): lambda t: (69, 138 * t + 110, 2, 690 * t + 481),
    (115, 91): lambda t: (24, 23 * (t + 1), 1, 23),
}


# class (M, r) -> (t, n) -> (s, x, y, z) as written in the proof, with n = M t + r
def _triples():
    out = {}

    def reg(M, r, f):
        out[(M, r)] = f

    reg(8970, 8581, lambda t, n: (t + 1, 1794 * t + 1776, 6 * n * (t + 1), 2 * n * (299 * t + 296) * (t + 1)))
    reg(690, 601, lambda t, n: (t + 1, 138 * t + 134, n * (69 * t + 67) * (t + 1), 2 * n * (t + 1)))
    reg(115, 51, lambda t, n: (9 * t + 4, 23 * (t + 3), 23 * n * (9 * t + 4), (t + 3) * (9 * t + 4)))
    reg(690, 421, lambda t, n: (59 * t + 36, 138 * (t + 1), 138 * n * (59 * t + 36), 6 * (t + 1) * (59 * t + 36)))
    reg(345, 31, lambda t, n: (345 * t * t + 131 * t + 9, 69 * t + 20,
                               n * (69 * t + 20) * (345 * t * t + 131 * t + 9), 345 * t * t + 131 * t + 9))
    reg(115, 101, lambda t, n: (189 * t + 166, 23 * (t + 1), 23 * n * (189 * t + 166), (t + 1) * (189 * t + 166)))
    reg(690, 631, lambda t, n: (269 * t + 246, 138 * (t + 1), 138 * n * (269 * t + 246),
                                6 * (t + 1) * (269 * t + 246)))
    reg(690, 241, lambda t, n: (20 * t + 7, 138 * t + 62, n * (138 * t + 62) * (20 * t + 7),
                                (69 * t + 31) * (20 * t + 7)))
    reg(2415, 841, lambda t, n: (2415 * t * t + 1751 * t + 317, 483 * t + 182,
                                 n * (69 * t + 26) * (2415 * t * t + 1751 * t + 317),
                                 7 * (2415 * t * t + 1751 * t + 317)))
    reg(115, 106, lambda t, n: (294 * t + 271, 23 * (t + 1), 23 * n * (294 * t + 271), (t + 1) * (294 * t + 271)))
    reg(115, 61, lambda t, n: (49 * t + 26, 23 * (t + 1), 23 * n * (49 * t + 26), (t + 1) * (49 * t + 26)))
    reg(690, 361, lambda t, n: (690 * t * t + 791 * t + 225, 138 * t + 86,
                                n * (69 * t + 43) * (690 * t * t + 791 * t + 225),
                                2 * (690 * t * t + 791 * t + 225)))
    reg(115, 86, lambda t, n: (4 * t + 3, 23 * (t + 1), 23 * n * (4 * t + 3), 23 * (t + 1) * (4 * t + 3)))
    reg(115, 41, lambda t, n: (14 * t + 5, 23 * (t + 2), 23 * n * (14 * t + 5), (t + 2) * (14 * t + 5)))
    reg(115, 111, lambda t, n: (6, 23 * (t + 1), 138 * n * (t + 1), 6 * n * (t + 1)))
    reg(115, 66, lambda t, n: (54 * t + 31, 23 * (t + 1), 23 * n * (54 * t + 31), (t + 1) * (54 * t + 31)))
    reg(690, 481, lambda t, n: (10 * t + 7, 138 * t + 110, n * (69 * t + 55) * (10 * t + 7),
                                (138 * t + 110) * (10 * t + 7)))
    reg(115, 91, lambda t, n: (1, 23 * (t + 1), 23 * n * (t + 1), n * (t + 1)))
    return out


TRIPLES = _triples()


def in_statement(n):
    return n >= 2 and n % 2730 == 1 and n % 23 not in EXCLUDED


def check_coverage(limit):
    bad = []
    for n in range(2, limit):
        if in_statement(n):
            k = n % 23
            if k == 0:
                continue                      # the class 0 mod 23
            M, r = CLASS_OF_RESIDUE[k]
            if n % M != r:
                bad.append(n)
    return bad


def check_step1_table():
    for k, (M, r) in CLASS_OF_RESIDUE.items():
        m = M_OF_RESIDUE[k]
        assert M == 23 * m and 2730 % m == 0 and m % 23 != 0, k
        assert r % 23 == k and r % m == 1 and 0 < r < M, k
        print(f"  k = {k:2d}: m = {m:3d}, r = {r:4d} = {r // 23} * 23 + {r % 23} = {r // m} * {m} + {r % m}, "
              f"class {r} mod {M}")


def check_multiples_of_23():
    assert 5 * 5 * 58 * 6670 == 23 * (58 * 6670 + 5 * 6670 + 5 * 58)
    for k in range(1, T + 1):
        n = 23 * k
        x, y, z = 5 * k, 58 * k, 6670 * k
        assert 5 * x * y * z == n * (y * z + x * z + x * y), k
        assert Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z), k


def check_triples():
    for (M, r), f in TRIPLES.items():
        for t in range(T):
            n = M * t + r
            a, x, d1, d2 = DATA[(M, r)](t)
            assert a > 0 and 5 * x == n + a, (M, r, t)
            assert d1 > 0 and d2 > 0 and (n * x) % d1 == 0 and (n * x) % d2 == 0, (M, r, t)
            assert (d1 + d2) % a == 0, (M, r, t)
            s = (d1 + d2) // a
            s1, x1, y, z = f(t, n)
            assert s1 == s, (M, r, t)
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


def peval(p, v):
    return sum(c * v ** i for i, c in enumerate(p))


def prod(*ps):
    out = [1]
    for p in ps:
        out = pmul(out, p)
    return out


# The triples of the Lean proofs: (class (M, r), n, x, y, z as polynomials in t, coefficients low to high).
S31 = [9, 131, 345]
S841 = [317, 1751, 2415]
S361 = [225, 791, 690]
POLY = [
    ((8970, 8581), [8581, 8970], [1776, 1794], prod([6], [8581, 8970], [1, 1]),
     prod([2], [8581, 8970], [296, 299], [1, 1])),
    ((690, 601), [601, 690], [134, 138], prod([601, 690], [67, 69], [1, 1]), prod([2], [601, 690], [1, 1])),
    ((115, 51), [51, 115], [69, 23], prod([23], [51, 115], [4, 9]), prod([3, 1], [4, 9])),
    ((690, 421), [421, 690], [138, 138], prod([138], [421, 690], [36, 59]), prod([6], [1, 1], [36, 59])),
    ((345, 31), [31, 345], [20, 69], prod([31, 345], [20, 69], S31), S31),
    ((115, 101), [101, 115], [23, 23], prod([23], [101, 115], [166, 189]), prod([1, 1], [166, 189])),
    ((690, 631), [631, 690], [138, 138], prod([138], [631, 690], [246, 269]), prod([6], [1, 1], [246, 269])),
    ((690, 241), [241, 690], [62, 138], prod([241, 690], [62, 138], [7, 20]), prod([31, 69], [7, 20])),
    ((2415, 841), [841, 2415], [182, 483], prod([841, 2415], [26, 69], S841), prod([7], S841)),
    ((115, 106), [106, 115], [23, 23], prod([23], [106, 115], [271, 294]), prod([1, 1], [271, 294])),
    ((115, 61), [61, 115], [23, 23], prod([23], [61, 115], [26, 49]), prod([1, 1], [26, 49])),
    ((690, 361), [361, 690], [86, 138], prod([361, 690], [43, 69], S361), prod([2], S361)),
    ((115, 86), [86, 115], [23, 23], prod([23], [86, 115], [3, 4]), prod([23], [1, 1], [3, 4])),
    ((115, 41), [41, 115], [46, 23], prod([23], [41, 115], [5, 14]), prod([2, 1], [5, 14])),
    ((115, 111), [111, 115], [23, 23], prod([138], [111, 115], [1, 1]), prod([6], [111, 115], [1, 1])),
    ((115, 66), [66, 115], [23, 23], prod([23], [66, 115], [31, 54]), prod([1, 1], [31, 54])),
    ((690, 481), [481, 690], [110, 138], prod([481, 690], [55, 69], [7, 10]), prod([110, 138], [7, 10])),
    ((115, 91), [91, 115], [23, 23], prod([23], [91, 115], [1, 1]), prod([91, 115], [1, 1])),
]


def check_polynomial_identities():
    seen = set()
    for name, n, x, y, z in POLY:
        lhs = pmul([5], pmul(x, pmul(y, z)))
        rhs = pmul(n, padd(padd(pmul(y, z), pmul(x, z)), pmul(x, y)))
        assert pstrip(lhs) == pstrip(rhs), (name, lhs, rhs)
        M, r = name
        assert n == [r, M], name
        seen.add(name)
        for t in range(300):
            nn = M * t + r
            assert peval(n, t) == nn, (name, t)
            assert (peval(x, t), peval(y, t), peval(z, t)) == TRIPLES[name](t, nn)[1:], (name, t)
            assert peval(x, t) > 0 and peval(y, t) > 0 and peval(z, t) > 0
        assert all(c >= 0 for c in x + y + z) and x[0] > 0 and y[0] > 0 and z[0] > 0, name
    assert seen == set(TRIPLES), set(TRIPLES) - seen


def check_residual():
    L0 = 278460
    L = L0 * 23
    assert L == 6404580 and L0 % 2730 == 0 and L0 // 2730 == 102
    left = []
    for j in range(23):
        r = 1 + L0 * j
        k = r % 23
        if k == 0:
            continue
        if k in CLASS_OF_RESIDUE:
            M, rr = CLASS_OF_RESIDUE[k]
            assert L % M == 0 and r % M == rr, (r, M, rr)
        else:
            left.append((r, k))
    return left


if __name__ == "__main__":
    period = 2730 * 23
    limit = period * 50
    bad = check_coverage(limit)
    count = sum(1 for n in range(2, limit) if in_statement(n))
    print(f"coverage: {count} integers n < {limit} satisfy the hypotheses; not in their class: {bad}")
    assert not bad
    per = [r for r in range(period) if r % 2730 == 1 and r % 23 not in EXCLUDED]
    print(f"residues modulo {period} in the statement: {len(per)}")
    assert sorted(r % 23 for r in per) == sorted([0] + list(CLASS_OF_RESIDUE))
    assert sorted(CLASS_OF_RESIDUE) == [k for k in range(2, 23) if k not in EXCLUDED]
    for r in per:
        if r % 23 == 0:
            continue
        M, rr = CLASS_OF_RESIDUE[r % 23]
        assert period % M == 0 and r % M == rr, r
    print("Step 1 table:")
    check_step1_table()
    check_multiples_of_23()
    print(f"multiples of 23: (5k, 58k, 6670k) solves n = 23k for k <= {T}")
    check_triples()
    print(f"divisor-pair data and triples: all conditions, 5xyz = n(yz+xz+xy) and 5/n = 1/x+1/y+1/z "
          f"hold for t < {T} in all {len(TRIPLES)} classes")
    check_polynomial_identities()
    print(f"polynomial identities: all {len(POLY)} hold coefficientwise")
    left = check_residual()
    print(f"classes 1 mod 278460 modulo 6404580, prime to 23, not covered: {left}")
    assert sorted(k for _, k in left) == sorted(EXCLUDED)
    for (M, r), f in TRIPLES.items():
        print(f"  n = {r} (class {r} mod {M}): (x, y, z) = {f(0, r)[1:]}")
