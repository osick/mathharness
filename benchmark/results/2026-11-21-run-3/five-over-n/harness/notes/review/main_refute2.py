"""Referee scratch for `main`, second attempt: the primes of the class 1 mod 278460, and n = 2.

The primes are where a counterexample would have to show first (a multiple of a solvable number is
solvable).  Uses the complete search of main_refute.py.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main_refute import solve, factor  # noqa: E402

M = 278460


def is_prime(m):
    f = factor(m)
    return len(f) == 1 and list(f.values()) == [1]


# n = 2 with DISTINCT denominators: impossible (1 + 1/2 + 1/3 = 11/6 < 5/2); with repetition: (1, 1, 2) only.
sols2 = [(x, y, z) for x in range(1, 7) for y in range(x, 40) for z in range(y, 2000)
         if 5 * x * y * z == 2 * (y * z + x * z + x * y)]
print("all solutions for n = 2 with x <= y <= z (x <= 6 forced by 5/2 <= 3/x):", sols2)

K = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
primes = [1 + M * k for k in range(1, K + 1) if is_prime(1 + M * k)]
bad = [p for p in primes if solve(p) is None]
print(f"primes n = 1 + {M}k, 1 <= k <= {K}: {len(primes)} primes, first {primes[:4]}, "
      f"largest {primes[-1]}, unsolvable: {bad}")

# how far from n/5 does the first x lie?  (a = 5x - n)
worst = max(((5 * solve(p)[0] - p), p) for p in primes)
print("largest a = 5x - n needed for the smallest x, over these primes:", worst)
