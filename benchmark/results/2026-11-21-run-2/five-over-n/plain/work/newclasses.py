"""Session 4: for L = 278460 * k list the classes = 1 mod 278460, and for each the families
(modulus dividing L) of smallest modulus that contain it.

usage: python3 newclasses.py k [nshow]
"""
import sys
from math import gcd

import gen

L0 = 278460
k = int(sys.argv[1])
nshow = int(sys.argv[2]) if len(sys.argv) > 2 else 2
L = L0 * k
fams = gen.families(L)
best = {}
for f in fams:
    best.setdefault((f[1], f[2]), f)
print(len(fams), 'families,', len(best), 'distinct classes, L =', L)
kk = k // 23 if k % 23 == 0 else k
for i in range(1, L, L0):
    if gcd(i, L) != 1:
        continue
    hit = sorted((M, r) for (M, r) in best if i % M == r)
    print(f'{i}: mod 23 = {i % 23}, mod 25 = {i % 25}, mod 125 = {i % 125}, mod 19 = {i % 19}, mod 29 = {i % 29}:',
          'OPEN' if not hit else '')
    for M, r in hit[:nshow]:
        print('    ', best[(M, r)])
