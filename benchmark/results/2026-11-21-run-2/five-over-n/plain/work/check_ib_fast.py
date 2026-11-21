"""Session 5.  Independent check of ib_fast.py (Statement 14 (b)) at level 5^v: enumerate the {5}-anchored Ib
classes through residues = 1 mod 5 straight from the definition, for all cofactors m <= mmax:
    w*X = 5^(v-1)*m,  d | 1 + 5wX^2,  d = -1 mod 5m   (then k = -1 mod 5m too),
and compare with the classes of ib_fast with cofactor <= mmax.

usage: python3 check_ib_fast.py v mmax
"""
import sys
from math import isqrt
from multiprocessing import Pool
import ib_fast

v, mmax = int(sys.argv[1]), int(sys.argv[2])
P = 5 ** v
direct = set()
for m in range(1, mmax + 1):
    if m % 5 == 0:
        continue
    n = (P // 5) * m
    for w in range(1, n + 1):
        if n % w:
            continue
        X = n // w
        N1 = 1 + 5 * w * X * X
        d = 5 * m - 1
        while d * d <= N1:
            if N1 % d == 0:
                k = N1 // d
                assert (k + 1) % (5 * m) == 0
                direct.add(((-d) % P, m, w, X, d))
                direct.add(((-k) % P, m, w, X, k))
            d += 5 * m
with Pool(16) as pool:
    fast = {row for row in ib_fast.level(v, pool) if row[1] <= mmax}
print('level %d, cofactors <= %d: direct %d classes, ib_fast %d classes, equal: %s'
      % (P, mmax, len(direct), len(fast), direct == fast))
print('only direct:', sorted(direct - fast)[:5], ' only fast:', sorted(fast - direct)[:5])
