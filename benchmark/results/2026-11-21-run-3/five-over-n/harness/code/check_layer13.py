"""Exploration for the statement "The class 1 modulo 210, outside 0 and 1 modulo 13" (layer-13).

Not a checked computation of the blueprint: the proof is the algebra in blueprint/layer-13.md and the
Lean theorems mod_130_41, mod_130_81, mod_65_56, mod_455_421, mod_390_331, mod_130_111, mod_195_151,
mod_130_61, mod_65_36, mod_390_271, mod_65_51. This script only tries to break them.

1. Coverage: every n in one period (and beyond) with n = 1 mod 210 and n != 0, 1 mod 13 lies in the class
   that the proof assigns to its residue modulo 13.
2. The divisor-pair data: for t = 0 .. T-1 and each class, 5x = n + a, d1 | nx, d2 | nx, a | d1 + d2,
   and the triple (x, y, z) built from them equals the triple written in the proof, consists of positive
   integers, and satisfies 5xyz = n(yz + xz + xy) and 5/n = 1/x + 1/y + 1/z as exact fractions.
3. The triples as polynomial identities in t (exact integer coefficients, compared coefficientwise), as in
   the Lean proofs.
4. Each class also holds for the n in it that are NOT 1 mod 210 (the Lean theorems have no such
   hypothesis): this is part of 2, because t runs over all t >= 0.
"""
from fractions import Fraction

T = 20000

# residue of n modulo 13 -> class (M, r)
CLASS_OF_RESIDUE = {
    2: (130, 41),
    3: (130, 81),
    4: (65, 56),
    5: (455, 421),
    6: (390, 331),
    7: (130, 111),
    8: (195, 151),
    9: (130, 61),
    10: (65, 36),
    11: (390, 271),
    12: (65, 51),
}

# class (M, r) -> t -> (a, x, d1, d2), with n = M t + r
DATA = {
    (130, 41): lambda t: (89, 26 * (t + 1), t + 1, 13 * (130 * t + 41)),
    (130, 81): lambda t: (49, 26 * (t + 1), t + 1, 26 * (130 * t + 81)),
    (65, 56): lambda t: (9, 13 * (t + 1), t + 1, 13 * (65 * t + 56)),
    (455, 421): lambda t: (34, 91 * (t + 1), t + 1, 13 * (455 * t + 421)),
    (390, 331): lambda t: (39, 78 * t + 74, 1, 2 * (390 * t + 331)),
    (130, 111): lambda t: (19, 26 * (t + 1), t + 1, 13 * (130 * t + 111)),
    (195, 151): lambda t: (39, 39 * t + 38, 1, 39 * t + 38),
    (130, 61): lambda t: (69, 26 * (t + 1), t + 1, 26 * (130 * t + 61)),
    (65, 36): lambda t: (94, 13 * (t + 2), t + 2, 13 * (65 * t + 36)),
    (390, 271): lambda t: (39, 78 * t + 62, 390 * t + 271, 2),
    (65, 51): lambda t: (14, 13 * (t + 1), 1, 13),
}

# class (M, r) -> t -> (s, x, y, z) as written in the proof, with n = M t + r
TRIPLES = {
    (130, 41): lambda t: (19 * t + 6, 26 * (t + 1),
                          26 * (130 * t + 41) * (19 * t + 6), 2 * (t + 1) * (19 * t + 6)),
    (130, 81): lambda t: (69 * t + 43, 26 * (t + 1),
                          26 * (130 * t + 81) * (69 * t + 43), (t + 1) * (69 * t + 43)),
    (65, 56): lambda t: (94 * t + 81, 13 * (t + 1),
                         13 * (65 * t + 56) * (94 * t + 81), (t + 1) * (94 * t + 81)),
    (455, 421): lambda t: (174 * t + 161, 91 * (t + 1),
                           91 * (455 * t + 421) * (174 * t + 161), 7 * (t + 1) * (174 * t + 161)),
    (390, 331): lambda t: (20 * t + 17, 78 * t + 74,
                           (390 * t + 331) * (78 * t + 74) * (20 * t + 17), (39 * t + 37) * (20 * t + 17)),
    (130, 111): lambda t: (89 * t + 76, 26 * (t + 1),
                           26 * (130 * t + 111) * (89 * t + 76), 2 * (t + 1) * (89 * t + 76)),
    (195, 151): lambda t: (t + 1, 39 * t + 38,
                           (195 * t + 151) * (39 * t + 38) * (t + 1), (195 * t + 151) * (t + 1)),
    (130, 61): lambda t: (49 * t + 23, 26 * (t + 1),
                          26 * (130 * t + 61) * (49 * t + 23), (t + 1) * (49 * t + 23)),
    (65, 36): lambda t: (9 * t + 5, 13 * (t + 2),
                         13 * (65 * t + 36) * (9 * t + 5), (t + 2) * (9 * t + 5)),
    (390, 271): lambda t: (10 * t + 7, 78 * t + 62,
                           (78 * t + 62) * (10 * t + 7), (390 * t + 271) * (39 * t + 31) * (10 * t + 7)),
    (65, 51): lambda t: (1, 13 * (t + 1), 13 * (65 * t + 51) * (t + 1), (65 * t + 51) * (t + 1)),
}


def in_statement(n):
    return n >= 2 and n % 210 == 1 and n % 13 not in (0, 1)


def check_coverage(limit):
    bad = []
    for n in range(2, limit):
        if in_statement(n):
            M, r = CLASS_OF_RESIDUE[n % 13]
            if n % M != r:
                bad.append(n)
    return bad


def check_triples():
    for (M, r), f in TRIPLES.items():
        for t in range(T):
            n = M * t + r
            a, x, d1, d2 = DATA[(M, r)](t)
            assert a > 0 and 5 * x == n + a, (M, r, t)
            assert d1 > 0 and d2 > 0 and (n * x) % d1 == 0 and (n * x) % d2 == 0, (M, r, t)
            assert (d1 + d2) % a == 0, (M, r, t)
            s = (d1 + d2) // a
            s1, x1, y, z = f(t)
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


# class -> (n, x, y, z) as polynomials in t; these are the triples of the Lean proofs
POLY = {
    (130, 41): ([41, 130], [26, 26], prod([26], [41, 130], [6, 19]), prod([2], [1, 1], [6, 19])),
    (130, 81): ([81, 130], [26, 26], prod([26], [81, 130], [43, 69]), prod([1, 1], [43, 69])),
    (65, 56): ([56, 65], [13, 13], prod([13], [56, 65], [81, 94]), prod([1, 1], [81, 94])),
    (455, 421): ([421, 455], [91, 91], prod([91], [421, 455], [161, 174]), prod([7], [1, 1], [161, 174])),
    (390, 331): ([331, 390], [74, 78], prod([331, 390], [74, 78], [17, 20]), prod([37, 39], [17, 20])),
    (130, 111): ([111, 130], [26, 26], prod([26], [111, 130], [76, 89]), prod([2], [1, 1], [76, 89])),
    (195, 151): ([151, 195], [38, 39], prod([151, 195], [38, 39], [1, 1]), prod([151, 195], [1, 1])),
    (130, 61): ([61, 130], [26, 26], prod([26], [61, 130], [23, 49]), prod([1, 1], [23, 49])),
    (65, 36): ([36, 65], [26, 13], prod([13], [36, 65], [5, 9]), prod([2, 1], [5, 9])),
    (390, 271): ([271, 390], [62, 78], prod([62, 78], [7, 10]), prod([271, 390], [31, 39], [7, 10])),
    (65, 51): ([51, 65], [13, 13], prod([13], [51, 65], [1, 1]), prod([51, 65], [1, 1])),
}


def check_polynomial_identities():
    for name, (n, x, y, z) in POLY.items():
        lhs = pmul([5], pmul(x, pmul(y, z)))
        rhs = pmul(n, padd(padd(pmul(y, z), pmul(x, z)), pmul(x, y)))
        assert pstrip(lhs) == pstrip(rhs), (name, lhs, rhs)
        # the polynomials are the triples of the proof
        M, r = name
        for t in range(200):
            assert peval(n, t) == M * t + r, (name, t)
            assert (peval(x, t), peval(y, t), peval(z, t)) == TRIPLES[name](t)[1:], (name, t)


if __name__ == "__main__":
    period = 210 * 13
    limit = period * 200
    bad = check_coverage(limit)
    count = sum(1 for n in range(2, limit) if in_statement(n))
    print(f"coverage: {count} integers n < {limit} satisfy the hypotheses; not in their class: {bad}")
    assert not bad
    per = [r for r in range(period) if r % 210 == 1 and r % 13 not in (0, 1)]
    print(f"residues modulo {period} in the statement: {len(per)} -> {per}")
    assert sorted(r % 13 for r in per) == list(range(2, 13))
    for r in per:
        M, rr = CLASS_OF_RESIDUE[r % 13]
        assert period % M == 0 and r % M == rr, r
    check_triples()
    print(f"divisor-pair data and triples: all conditions, 5xyz = n(yz+xz+xy) and 5/n = 1/x+1/y+1/z "
          f"hold for t < {T} in all {len(TRIPLES)} classes")
    check_polynomial_identities()
    print(f"polynomial identities: all {len(POLY)} hold coefficientwise")
    for (M, r), f in TRIPLES.items():
        print(f"  n = {r} (class {r} mod {M}): (x, y, z) = {f(0)[1:]}")
