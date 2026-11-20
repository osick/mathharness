"""Exploration (unchecked): for every residue mod L*j over the bases mod L, coprime to L*j, the classes of
the seven kinds (code/cutlib.py) with modulus dividing L*j that contain it, smallest modulus first.

usage: python3 code/explore_hits.py L base1,base2,... j [how many hits to show]
"""
import sys
from math import gcd
from cutlib import kinds

L = int(sys.argv[1])
bases = [int(x) for x in sys.argv[2].split(",")]
j = int(sys.argv[3])
show = int(sys.argv[4]) if len(sys.argv) > 4 else 5
LL = L * j
fams = kinds(LL)
fams.sort(key=lambda f: (f[0], str(f[2])))
left = []
for base in bases:
    for i in range(j):
        n = base + L * i
        if gcd(n, LL) != 1:
            continue
        hits = [f for f in fams if n % f[0] == f[1]]
        print(f"{n} (base {base}, mod {j}: {n % j}): {len(hits)} hits", hits[:show])
        if not hits:
            left.append(n)
print("left:", left)
