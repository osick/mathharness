"""Referee scratch for `classes`: a search for a counterexample that does not use the proof's table.

For every n in [2, N] lying in one of the 44 classes, decide by exhaustive search whether
5/n = 1/x + 1/y + 1/z has a solution in positive integers (x <= y <= z).  Exhaustive: x ranges over
n/5 < x <= 3n/5, and for the rest p/q = 5/n - 1/x the equation 1/y + 1/z = p/q is equivalent to
(p y - q)(p z - q) = q^2, so all divisors u <= q of q^2 with u = -q (mod p) are tried.
Prints every n in the classes for which no solution exists (a counterexample), and, as a control,
the n <= N outside the classes for which none exists.
"""
import sys
from math import gcd

PAIRS = [(2, 0), (3, 0), (5, 0), (7, 0), (13, 0), (17, 0), (4, 3), (5, 2), (5, 3), (5, 4), (9, 4), (9, 7),
         (14, 9), (14, 11), (14, 13), (15, 11), (34, 27), (34, 29), (34, 33), (35, 26), (35, 31), (39, 19),
         (39, 31), (39, 34), (39, 37), (65, 36), (65, 51), (65, 56), (85, 66), (85, 76), (119, 99),
         (119, 113), (130, 41), (130, 61), (130, 81), (130, 111), (170, 111), (170, 121), (255, 91),
         (255, 241), (510, 211), (510, 481), (1190, 421), (1190, 701)]


def factor(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def divisors_of_square(q):
    divs = [1]
    for p, e in factor(q).items():
        divs = [d * p ** i for d in divs for i in range(2 * e + 1)]
    return divs


def solve(n):
    """Return (x, y, z) with 5/n = 1/x + 1/y + 1/z, x <= y <= z, or None.  Exhaustive."""
    for x in range(n // 5 + 1, 3 * n // 5 + 1):
        p, q = 5 * x - n, n * x          # 5/n - 1/x = p/q, p > 0
        g = gcd(p, q)
        p, q = p // g, q // g
        for u in divisors_of_square(q):
            if u <= q and (u + q) % p == 0 and (q * q // u + q) % p == 0:
                y, z = (u + q) // p, (q * q // u + q) // p
                assert 5 * x * y * z == n * (y * z + x * z + x * y)
                return x, y, z
    return None


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    in_classes = out_classes = 0
    bad_in, bad_out = [], []
    hit = {pr: 0 for pr in PAIRS}
    for n in range(2, N + 1):
        cls = [(M, r) for (M, r) in PAIRS if n % M == r]
        s = solve(n)
        if cls:
            in_classes += 1
            for pr in cls:
                hit[pr] += 1
            if s is None:
                bad_in.append(n)
        else:
            out_classes += 1
            if s is None:
                bad_out.append(n)
    print(f"n in [2, {N}]: {in_classes} in the classes, {out_classes} outside")
    print("classes with no n tested:", [pr for pr, c in hit.items() if c == 0])
    print("fewest n tested in a class:", min(hit.values()))
    print("COUNTEREXAMPLES in the classes:", bad_in)
    print("n outside the classes:", [n for n in range(2, N + 1) if not any(n % M == r for M, r in PAIRS)][:20])
    print("unsolvable n outside the classes:", bad_out)


if __name__ == "__main__":
    main()
