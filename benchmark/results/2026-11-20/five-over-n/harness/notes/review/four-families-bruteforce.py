"""Referee scratch: try to refute the four families by exhaustive search over small parameters.

For every tuple of naturals (zero included wherever the statement does not ask for positivity)
that satisfies the hypotheses of a family, check with exact rational arithmetic that the named
triple is positive and that 5/n = 1/x + 1/y + 1/z, and also the cleared form of `Solvable`.
"""
from fractions import Fraction
from itertools import product


def check(tag, n, triple, params):
    x, y, z = triple
    assert x > 0 and y > 0 and z > 0, (tag, "nonpositive denominator", n, triple, params)
    assert 5 * x * y * z == n * (y * z + x * z + x * y), (tag, "cleared form fails", n, triple, params)
    assert Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z), (tag, "fraction fails", n, params)


def family_a(N, P):
    hits = 0
    for n in range(1, N):
        for a, b, c, d in product(range(1, P), repeat=4):
            # k is a natural number, zero allowed by the statement
            for k in range(0, 5 * a * b * d + 1):
                if a + b == c * k and n + k == 5 * a * b * d:
                    check("A", n, (a * b * d, a * c * d * n, b * c * d * n), (a, b, c, d, k))
                    hits += 1
    return hits


def family_c(N, P):
    hits = 0
    for n in range(1, N):
        for a, b, c, d in product(range(1, P), repeat=4):
            for k in range(0, a + b + 1):
                if a + b == c * k and n * k + 1 == 5 * a * b * d:
                    check("C", n, (a * b * d * n, a * c * d, b * c * d), (a, b, c, d, k))
                    hits += 1
    return hits


def family_b(N, P):
    hits = 0
    for n in range(1, N):
        for w, s in product(range(1, P), repeat=2):
            # e1, f1, e2, f2 are naturals, zero allowed by the statement
            for e1, f1, e2, f2 in product(range(0, w + 1), repeat=4):
                if w == e1 * f1 == e2 * f2 and e1 + n * e2 + s == 5 * w * s:
                    check("B", n, (n * w, s * n * f1, s * f2), (w, s, e1, f1, e2, f2))
                    hits += 1
    return hits


def family_d(N, P):
    hits = 0
    for n in range(1, N):
        for x, s in product(range(1, P), repeat=2):
            m = 5 * x - n  # 5x = n + m with m a natural number (m = 0 allowed)
            if m < 0:
                continue
            for e1, f1, e2, f2 in product(range(0, x + 1), repeat=4):
                if x == e1 * f1 == e2 * f2 and e1 + n * e2 == m * s:
                    check("D", n, (x, s * n * f1, s * f2), (x, m, s, e1, f1, e2, f2))
                    hits += 1
    return hits


if __name__ == "__main__":
    print("A instances checked:", family_a(60, 7))
    print("C instances checked:", family_c(60, 7))
    print("B instances checked:", family_b(60, 13))
    print("D instances checked:", family_d(60, 13))
    print("no counterexample")
