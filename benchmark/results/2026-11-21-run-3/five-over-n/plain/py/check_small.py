"""Two sanity checks on the current theorem list.

1. Using only theorems whose modulus divides 278460: which residues mod 278460 are uncovered?
2. For the smallest uncovered residues r > 1 (from uncovered.txt written by score2.py): is n = r
   itself solvable?  (direct search over a = 5x - n and divisor pairs of n*x)

usage: check_small.py LEAN_DIR
"""
import os
import sys
from math import gcd
from score2 import read_theorems
from search import divisors


def solve(n, amax=3000):
    for a in range((-n) % 5 or 5, amax, 5):
        x = (n + a) // 5
        ds = divisors(n * x) if n * x < 10**13 else sorted(set(d * e for d in divisors(x) for e in (1, n)))
        res = {}
        for d in ds:
            res.setdefault(d % a, d)
        for d in ds:
            d2 = res.get((-d) % a)
            if d2 is not None:
                s = (d + d2) // a
                y, z = n * x * s // d, n * x * s // d2
                assert 5 * x * y * z == n * (y * z + x * z + x * y)
                return x, y, z
    return None


def main():
    lean = os.path.abspath(sys.argv[1])
    thms = read_theorems(lean)
    L0 = 278460
    cov = bytearray(L0)
    used = 0
    for _, M, r in thms:
        if L0 % M == 0:
            used += 1
            cov[r::M] = b"\x01" * len(range(r, L0, M))
    print("theorems with modulus | 278460: %d; uncovered residues mod 278460: %s"
          % (used, [r for r in range(L0) if not cov[r]]))
    if os.path.exists("uncovered.txt"):
        rs = [int(x) for x in open("uncovered.txt").read().split("\n")[1:] if x.strip()]
        for r in sorted(rs)[1:9]:
            print(r, "solution:", solve(r))


if __name__ == "__main__":
    main()
