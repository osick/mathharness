"""Exploration (unchecked by Lean): the numbers quoted in the notes of the open conjecture after the primes
11, 29, 43, and a test of its smallest members.

Usage: python3 code/check_open_product.py [members per run]

1. Recomputes 278460 * 437 * 25 * 11 * 29 * 43 and the count 35 * 6 * 10 * 9 of open classes.
2. For the first numbers n >= 2 that satisfy all four conditions of the open conjecture, looks for a solution
   of type one or two by trial of small parameters (exact integer arithmetic; each solution is checked as
   5xyz = n(yz + xz + xy)).  A number for which none is found is reported; this would not refute anything by
   itself, the search being bounded.
"""
import sys
from math import gcd

M0 = 278460
R35 = [1, 1151, 2396, 2876, 6651, 8951, 10926, 11021, 12076, 13801, 17576, 19876, 21851, 23001, 24151, 24726,
       27256, 28501, 28521, 30021, 31626, 32776, 33926, 35076, 35651, 37146, 42551, 43701, 44851, 46001, 46576,
       50256, 50351, 52651, 53476]
T = {11: (1, 3, 4, 5, 9, 10), 29: (1, 2, 5, 6, 8, 11, 15, 18, 21, 22), 43: (1, 2, 5, 10, 13, 20, 22, 26, 28)}


def solve(n, bound=3000):
    """A solution (x, y, z) of 5/n = 1/x + 1/y + 1/z, by the first unit fraction and a divisor search."""
    for x in range(n // 5 + 1, n // 5 + 1 + bound):
        num, den = 5 * x - n, n * x          # 1/y + 1/z = num/den
        g = gcd(num, den)
        num, den = num // g, den // g
        # (num*y - den)(num*z - den) = den^2: look for d | den^2 with d = -den mod num, by small factors
        for d in range(1, 2000):
            if (den * den) % d == 0 and (d + den) % num == 0:
                e = den * den // d
                if (e + den) % num == 0:
                    y, z = (d + den) // num, (e + den) // num
                    assert 5 * x * y * z == n * (y * z + x * z + x * y)
                    return x, y, z
    return None


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    L = M0 * 437 * 25 * 11 * 29 * 43
    print("278460 * 437 * 25 =", M0 * 437 * 25, "  times 11 * 29 * 43 = 13717:", L)
    print("open classes:", len(R35) * len(T[11]) * len(T[29]) * len(T[43]))
    assert 11 * 29 * 43 == 13717
    found = 0
    missing = []
    n = 1
    largest = 0
    while found < count:
        n += M0
        if n % 54625 in R35 and all(n % p in T[p] for p in T):
            found += 1
            largest = n
            if solve(n) is None:
                missing.append(n)
    print("members tested: %d (the smallest ones, up to %d); without a solution in the search: %s"
          % (found, largest, missing))


if __name__ == "__main__":
    main()
