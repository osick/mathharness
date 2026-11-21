"""The identities proposed in the plans of layer-36, layer-7, layer-13 and layer-17, checked
numerically (exploration: a test on the first T members of each class, not a proof).

Each row: (M, r, a, d1, d2) - for n = r + M t put x = (n + a)/5; d1 and d2 must divide n x and a must
divide d1 + d2 (the hypotheses of the divisor-pair lemma).  d1, d2 are functions of (n, x) returning
a Fraction, so that a non-integer value is noticed.

Usage: python3 code/identity_table.py [T]
"""
import sys
from fractions import Fraction as F

TABLE = {
    "layer-36": [
        (15, 11, 4, lambda n, x: F(1), lambda n, x: F(3)),
        (20, 11, 4, lambda n, x: F(1), lambda n, x: F(x)),
        (45, 31, 9, lambda n, x: F(1), lambda n, x: F(x)),
        (45, 16, 9, lambda n, x: F(1), lambda n, x: F(n * x)),
    ],
    "layer-7": [
        (35, 16, 14, lambda n, x: F(n), lambda n, x: F(n * x)),
        (35, 31, 4, lambda n, x: F(1), lambda n, x: F(7)),
        (70, 11, 14, lambda n, x: F(1), lambda n, x: F(n * x)),
        (35, 26, 9, lambda n, x: F(x, 7), lambda n, x: F(n)),
        (35, 6, 14, lambda n, x: F(x), lambda n, x: F(n * x)),
    ],
    "layer-13": [
        (130, 41, 89, lambda n, x: F(x, 26), lambda n, x: F(13 * n)),
        (130, 81, 49, lambda n, x: F(x, 26), lambda n, x: F(26 * n)),
        (65, 56, 9, lambda n, x: F(x, 13), lambda n, x: F(13 * n)),
        (455, 421, 34, lambda n, x: F(x, 91), lambda n, x: F(13 * n)),
        (390, 331, 39, lambda n, x: F(1), lambda n, x: F(2 * n)),
        (130, 111, 19, lambda n, x: F(x, 26), lambda n, x: F(13 * n)),
        (195, 151, 39, lambda n, x: F(1), lambda n, x: F(x)),
        (130, 61, 69, lambda n, x: F(x, 26), lambda n, x: F(26 * n)),
        (65, 36, 94, lambda n, x: F(x, 13), lambda n, x: F(13 * n)),
        (390, 271, 39, lambda n, x: F(n), lambda n, x: F(2)),
        (65, 51, 14, lambda n, x: F(1), lambda n, x: F(13)),
    ],
    "layer-17": [
        (170, 121, 49, lambda n, x: F(x, 34), lambda n, x: F(17 * n)),
        (255, 241, 14, lambda n, x: F(x, 51), lambda n, x: F(51 * n)),
        (1190, 701, 34, lambda n, x: F(1), lambda n, x: F(n * x, 7)),
        (510, 481, 29, lambda n, x: F(x, 102), lambda n, x: F(17 * n)),
        (255, 91, 929, lambda n, x: F(x, 51), lambda n, x: F(51 * n)),
        (510, 211, 299, lambda n, x: F(x, 102), lambda n, x: F(17 * n)),
        (85, 76, 9, lambda n, x: F(1), lambda n, x: F(17)),
        (170, 111, 59, lambda n, x: F(x, 34), lambda n, x: F(17 * n)),
        (595, 316, 34, lambda n, x: F(n * x, 7), lambda n, x: F(x)),
        (3570, 2731, 119, lambda n, x: F(n), lambda n, x: F(6)),
        (85, 46, 34, lambda n, x: F(n), lambda n, x: F(n * x)),
        (1190, 421, 34, lambda n, x: F(1), lambda n, x: F(n * x, 7)),
        (1190, 1051, 119, lambda n, x: F(x, 2), lambda n, x: F(2)),
        (170, 151, 19, lambda n, x: F(x, 34), lambda n, x: F(n)),
        (85, 16, 34, lambda n, x: F(x), lambda n, x: F(n * x)),
    ],
}

# the hypothesis of each layer, as a predicate on n
HYP = {
    "layer-36": lambda n: n % 5 == 1 and n % 2 == 1 and n % 3 != 0 and n % 36 != 1,
    "layer-7": lambda n: n % 10 == 1 and n % 7 not in (0, 1),
    "layer-13": lambda n: n % 210 == 1 and n % 13 not in (0, 1),
    "layer-17": lambda n: n % 210 == 1 and n % 17 not in (0, 1),
}


def check_row(M, r, a, d1f, d2f, T):
    for t in range(T):
        n = r + M * t
        if n < 2:
            continue
        assert (n + a) % 5 == 0, (M, r, a)
        x = (n + a) // 5
        d1, d2 = d1f(n, x), d2f(n, x)
        assert d1.denominator == 1 and d2.denominator == 1, (M, r, t)
        d1, d2 = int(d1), int(d2)
        m = n * x
        assert d1 > 0 and d2 > 0 and m % d1 == 0 and m % d2 == 0, (M, r, t)
        assert (d1 + d2) % a == 0, (M, r, t)
        s = (d1 + d2) // a
        y, z = (m // d1) * s, (m // d2) * s
        assert 5 * x * y * z == n * (y * z + x * z + x * y)


def main():
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    for layer, rows in TABLE.items():
        for (M, r, a, d1f, d2f) in rows:
            check_row(M, r, a, d1f, d2f, T)
        # the classes of the layer cover its hypothesis (one full period of all moduli involved)
        period = 278460
        missing = [n for n in range(2, period + 2) if HYP[layer](n)
                   and not any(n % M == r for (M, r, *_rest) in rows)]
        print(f"{layer}: {len(rows)} identities hold for t < {T}; "
              f"n in [2, {period + 1}] with the hypothesis and in no class: {len(missing)}")


if __name__ == "__main__":
    main()
