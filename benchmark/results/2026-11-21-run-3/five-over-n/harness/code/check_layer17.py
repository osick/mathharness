"""Exploration for the statement "The class 1 modulo 210, outside 0 and 1 modulo 17" (layer-17).

Not a checked computation of the blueprint: the proof is the algebra in blueprint/layer-17.md and the
Lean theorems mod_170_121, mod_255_241, mod_1190_701, mod_510_481, mod_255_91, mod_510_211, mod_85_76,
mod_170_111, mod_595_316, mod_3570_2731, mod_85_46, mod_1190_421, mod_1190_1051, mod_170_151, mod_85_16.
This script only tries to break them.

1. Coverage: every n in one period (and beyond) with n = 1 mod 210 and n != 0, 1 mod 17 lies in the class
   that the proof assigns to its residue modulo 17.
2. The divisor-pair data: for t = 0 .. T-1 and each class, 5x = n + a, d1 | nx, d2 | nx, a | d1 + d2,
   and the triple (x, y, z) built from them equals the triple written in the proof, consists of positive
   integers, and satisfies 5xyz = n(yz + xz + xy) and 5/n = 1/x + 1/y + 1/z as exact fractions.
3. The triples of the Lean proofs as polynomial identities (exact integer coefficients, compared
   coefficientwise), in t, or in u for the three classes that are split by the parity of t; and that these
   polynomials are the triples of 2.
4. Each class also holds for the n in it that are NOT 1 mod 210 (the Lean theorems have no such
   hypothesis): this is part of 2, because t runs over all t >= 0.
"""
from fractions import Fraction

T = 20000

# residue of n modulo 17 -> class (M, r)
CLASS_OF_RESIDUE = {
    2: (170, 121),
    3: (255, 241),
    4: (1190, 701),
    5: (510, 481),
    6: (255, 91),
    7: (510, 211),
    8: (85, 76),
    9: (170, 111),
    10: (595, 316),
    11: (3570, 2731),
    12: (85, 46),
    13: (1190, 421),
    14: (1190, 1051),
    15: (170, 151),
    16: (85, 16),
}

# the number m in {5, 10, 15, 30, 35, 70, 210} named in Step 1 for each residue
M_OF_RESIDUE = {2: 10, 3: 15, 4: 70, 5: 30, 6: 15, 7: 30, 8: 5, 9: 10, 10: 35, 11: 210, 12: 5, 13: 70,
                14: 70, 15: 10, 16: 5}

# class (M, r) -> t -> (a, x, d1, d2), with n = M t + r
DATA = {
    (170, 121): lambda t: (49, 34 * (t + 1), t + 1, 17 * (170 * t + 121)),
    (255, 241): lambda t: (14, 51 * (t + 1), t + 1, 51 * (255 * t + 241)),
    (1190, 701): lambda t: (34, 238 * t + 147, 1, (1190 * t + 701) * (34 * t + 21)),
    (510, 481): lambda t: (29, 102 * (t + 1), t + 1, 17 * (510 * t + 481)),
    (255, 91): lambda t: (929, 51 * (t + 4), t + 4, 51 * (255 * t + 91)),
    (510, 211): lambda t: (299, 102 * (t + 1), t + 1, 17 * (510 * t + 211)),
    (85, 76): lambda t: (9, 17 * (t + 1), 1, 17),
    (170, 111): lambda t: (59, 34 * (t + 1), t + 1, 17 * (170 * t + 111)),
    (595, 316): lambda t: (34, 119 * t + 70, (595 * t + 316) * (17 * t + 10), 119 * t + 70),
    (3570, 2731): lambda t: (119, 714 * t + 570, 3570 * t + 2731, 6),
    (85, 46): lambda t: (34, 17 * t + 16, 85 * t + 46, (85 * t + 46) * (17 * t + 16)),
    (1190, 421): lambda t: (34, 238 * t + 91, 1, (1190 * t + 421) * (34 * t + 13)),
    (1190, 1051): lambda t: (119, 238 * t + 234, 119 * t + 117, 2),
    (170, 151): lambda t: (19, 34 * (t + 1), t + 1, 170 * t + 151),
    (85, 16): lambda t: (34, 17 * t + 10, 17 * t + 10, (85 * t + 16) * (17 * t + 10)),
}


def half(v):
    assert v % 2 == 0, v
    return v // 2


# class (M, r) -> t -> (s, x, y, z) as written in the proof, with n = M t + r
def _triples():
    out = {}

    def reg(M, r, f):
        out[(M, r)] = f

    reg(170, 121, lambda t, n: (59 * t + 42, 34 * (t + 1), 34 * n * (59 * t + 42), 2 * (t + 1) * (59 * t + 42)))
    reg(255, 241, lambda t, n: (929 * t + 878, 51 * (t + 1), 51 * n * (929 * t + 878), (t + 1) * (929 * t + 878)))
    reg(1190, 701, lambda t, n: (1190 * t * t + 1436 * t + 433, 238 * t + 147,
                                  n * (238 * t + 147) * (1190 * t * t + 1436 * t + 433),
                                  7 * (1190 * t * t + 1436 * t + 433)))
    reg(510, 481, lambda t, n: (299 * t + 282, 102 * (t + 1), 102 * n * (299 * t + 282), 6 * (t + 1) * (299 * t + 282)))
    reg(255, 91, lambda t, n: (14 * t + 5, 51 * (t + 4), 51 * n * (14 * t + 5), (t + 4) * (14 * t + 5)))
    reg(510, 211, lambda t, n: (29 * t + 12, 102 * (t + 1), 102 * n * (29 * t + 12), 6 * (t + 1) * (29 * t + 12)))
    reg(85, 76, lambda t, n: (2, 17 * (t + 1), 34 * n * (t + 1), 2 * n * (t + 1)))
    reg(170, 111, lambda t, n: (49 * t + 32, 34 * (t + 1), 34 * n * (49 * t + 32), 2 * (t + 1) * (49 * t + 32)))
    reg(595, 316, lambda t, n: (half((17 * t + 10) * (35 * t + 19)), 119 * t + 70,
                                 7 * half((17 * t + 10) * (35 * t + 19)),
                                 n * half((17 * t + 10) * (35 * t + 19))))
    reg(3570, 2731, lambda t, n: (30 * t + 23, 714 * t + 570, (714 * t + 570) * (30 * t + 23),
                                   n * (119 * t + 95) * (30 * t + 23)))
    reg(85, 46, lambda t, n: (half(n * (t + 1)), 17 * t + 16, (17 * t + 16) * half(n * (t + 1)),
                               half(n * (t + 1))))
    reg(1190, 421, lambda t, n: (1190 * t * t + 876 * t + 161, 238 * t + 91,
                                  n * (238 * t + 91) * (1190 * t * t + 876 * t + 161),
                                  7 * (1190 * t * t + 876 * t + 161)))
    reg(1190, 1051, lambda t, n: (t + 1, 238 * t + 234, 2 * n * (t + 1), n * (119 * t + 117) * (t + 1)))
    reg(170, 151, lambda t, n: (9 * t + 8, 34 * (t + 1), 34 * n * (9 * t + 8), 34 * (t + 1) * (9 * t + 8)))
    reg(85, 16, lambda t, n: (half((17 * t + 10) * (5 * t + 1)), 17 * t + 10,
                               n * half((17 * t + 10) * (5 * t + 1)), half((17 * t + 10) * (5 * t + 1))))
    return out


TRIPLES = _triples()


def in_statement(n):
    return n >= 2 and n % 210 == 1 and n % 17 not in (0, 1)


def check_coverage(limit):
    bad = []
    for n in range(2, limit):
        if in_statement(n):
            M, r = CLASS_OF_RESIDUE[n % 17]
            if n % M != r:
                bad.append(n)
    return bad


def check_step1_table():
    for k, (M, r) in CLASS_OF_RESIDUE.items():
        m = M_OF_RESIDUE[k]
        assert M == 17 * m and 210 % m == 0 and m % 17 != 0, k
        assert r % 17 == k and r % m == 1 and 0 < r < M, k
        print(f"  k = {k:2d}: m = {m:3d}, r = {r:4d} = {r // 17} * 17 + {r % 17} = {r // m} * {m} + {r % m}, "
              f"class {r} mod {M}")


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


# The triples of the Lean proofs: (class (M, r), substitution t = c*v + e, n, x, y, z as polynomials in v).
# v = t (c = 1, e = 0) for twelve classes; v = u with t = 2u or t = 2u + 1 for the three classes with a
# division by 2.
S701 = [433, 1436, 1190]
S421 = [161, 876, 1190]
POLY = [
    ((170, 121), 1, 0, [121, 170], [34, 34], prod([34], [121, 170], [42, 59]), prod([2], [1, 1], [42, 59])),
    ((255, 241), 1, 0, [241, 255], [51, 51], prod([51], [241, 255], [878, 929]), prod([1, 1], [878, 929])),
    ((1190, 701), 1, 0, [701, 1190], [147, 238], prod([701, 1190], [147, 238], S701), prod([7], S701)),
    ((510, 481), 1, 0, [481, 510], [102, 102], prod([102], [481, 510], [282, 299]), prod([6], [1, 1], [282, 299])),
    ((255, 91), 1, 0, [91, 255], [204, 51], prod([51], [91, 255], [5, 14]), prod([4, 1], [5, 14])),
    ((510, 211), 1, 0, [211, 510], [102, 102], prod([102], [211, 510], [12, 29]), prod([6], [1, 1], [12, 29])),
    ((85, 76), 1, 0, [76, 85], [17, 17], prod([34], [76, 85], [1, 1]), prod([2], [76, 85], [1, 1])),
    ((170, 111), 1, 0, [111, 170], [34, 34], prod([34], [111, 170], [32, 49]), prod([2], [1, 1], [32, 49])),
    ((595, 316), 2, 0, [316, 1190], [70, 238], prod([7], [5, 17], [19, 70]), prod([316, 1190], [5, 17], [19, 70])),
    ((595, 316), 2, 1, [911, 1190], [189, 238], prod([7], [27, 34], [27, 35]), prod([911, 1190], [27, 34], [27, 35])),
    ((3570, 2731), 1, 0, [2731, 3570], [570, 714], prod([570, 714], [23, 30]),
     prod([2731, 3570], [95, 119], [23, 30])),
    ((85, 46), 2, 0, [46, 170], [16, 34], prod([16, 34], [23, 85], [1, 2]), prod([23, 85], [1, 2])),
    ((85, 46), 2, 1, [131, 170], [33, 34], prod([33, 34], [131, 170], [1, 1]), prod([131, 170], [1, 1])),
    ((1190, 421), 1, 0, [421, 1190], [91, 238], prod([421, 1190], [91, 238], S421), prod([7], S421)),
    ((1190, 1051), 1, 0, [1051, 1190], [234, 238], prod([2], [1051, 1190], [1, 1]),
     prod([1051, 1190], [117, 119], [1, 1])),
    ((170, 151), 1, 0, [151, 170], [34, 34], prod([34], [151, 170], [8, 9]), prod([34], [1, 1], [8, 9])),
    ((85, 16), 2, 0, [16, 170], [10, 34], prod([16, 170], [5, 17], [1, 10]), prod([5, 17], [1, 10])),
    ((85, 16), 2, 1, [101, 170], [27, 34], prod([101, 170], [27, 34], [3, 5]), prod([27, 34], [3, 5])),
]


def check_polynomial_identities():
    seen = {}
    for name, c, e, n, x, y, z in POLY:
        lhs = pmul([5], pmul(x, pmul(y, z)))
        rhs = pmul(n, padd(padd(pmul(y, z), pmul(x, z)), pmul(x, y)))
        assert pstrip(lhs) == pstrip(rhs), (name, c, e, lhs, rhs)
        M, r = name
        seen.setdefault(name, set()).add((c, e))
        # the polynomials are the triples of the proof, at t = c*v + e
        for v in range(300):
            t = c * v + e
            nn = M * t + r
            assert peval(n, v) == nn, (name, c, e, v)
            assert (peval(x, v), peval(y, v), peval(z, v)) == TRIPLES[name](t, nn)[1:], (name, c, e, v)
            assert peval(x, v) > 0 and peval(y, v) > 0 and peval(z, v) > 0
    # every class is there, either in t or in both parities of t
    assert set(seen) == set(TRIPLES), set(TRIPLES) - set(seen)
    for name, subs in seen.items():
        assert subs in ({(1, 0)}, {(2, 0), (2, 1)}), (name, subs)


if __name__ == "__main__":
    period = 210 * 17
    limit = period * 200
    bad = check_coverage(limit)
    count = sum(1 for n in range(2, limit) if in_statement(n))
    print(f"coverage: {count} integers n < {limit} satisfy the hypotheses; not in their class: {bad}")
    assert not bad
    per = [r for r in range(period) if r % 210 == 1 and r % 17 not in (0, 1)]
    print(f"residues modulo {period} in the statement: {len(per)} -> {per}")
    assert sorted(r % 17 for r in per) == list(range(2, 17))
    for r in per:
        M, rr = CLASS_OF_RESIDUE[r % 17]
        assert period % M == 0 and r % M == rr, r
    print("Step 1 table:")
    check_step1_table()
    check_triples()
    print(f"divisor-pair data and triples: all conditions, 5xyz = n(yz+xz+xy) and 5/n = 1/x+1/y+1/z "
          f"hold for t < {T} in all {len(TRIPLES)} classes")
    check_polynomial_identities()
    print(f"polynomial identities: all {len(POLY)} hold coefficientwise")
    for (M, r), f in TRIPLES.items():
        print(f"  n = {r} (class {r} mod {M}): (x, y, z) = {f(0, r)[1:]}")
