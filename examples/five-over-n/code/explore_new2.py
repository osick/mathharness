"""Exploration (unchecked): can the classes 98281 and 114661 mod 278460 be split by a further factor j
so that every sub-class mod 278460*j is covered by a family class (six linearisations) or a prime of j?

usage: python3 code/explore_new2.py j1 j2 ...
"""
import sys
from math import gcd
from families import classes, divisors

L = 278460


def new_classes(L):
    L5 = L // 5
    out = []
    ds = divisors(L5)
    for b in ds:
        for d in ds:
            if L5 % (b * d):
                continue
            for m in divisors(5 * b * b * d + 1):
                out.append((5 * b * d, (-m) % (5 * b * d), ("C2", b, d, m)))
            for k in divisors(L5 // (b * d)):
                if gcd(k, 5 * b * d) != 1:
                    continue
                M = 5 * b * d * k
                out.append((M, (-k - 5 * b * b * d) % M, ("A2", b, d, k)))
    return out


for arg in sys.argv[1:]:
    j = int(arg)
    LL = L * j
    fams = classes(LL) + new_classes(LL)
    for r in (1, 98281, 114661):
        bad = []
        for i in range(j):
            n = r + L * i
            if gcd(n, j) != 1:
                continue
            hit = None
            for M, c, fam in fams:
                if n % M == c:
                    hit = fam
                    break
            if hit is None:
                bad.append(n % j)
        print(f"j = {j}, r = {r}: residues mod {j} left: {bad}")
