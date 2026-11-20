"""Exploration (unchecked): a small set of classes of the seven kinds (code/cutlib.py), with modulus
dividing L*j, that contains every residue mod L*j over the bases which lies in some such class.

Greedy: repeatedly take the class that contains the most residues not yet covered; ties go to the kind
with the simpler certificate (linear before quadratic) and then to the smaller modulus.

usage: python3 code/explore_greedy.py L base1,base2,... j
"""
import sys
from math import gcd
from cutlib import kinds

RANK = {"A": 0, "C": 0, "B": 0, "C2": 1, "A2": 1, "D": 2, "C3": 3}

L = int(sys.argv[1])
bases = [int(x) for x in sys.argv[2].split(",")]
j = int(sys.argv[3])
LL = L * j
targets = [base + L * i for base in bases for i in range(j) if gcd(base + L * i, LL) == 1]
fams = {}
for M, r, fam in kinds(LL):
    key = (M, r)
    if key not in fams or (RANK[fam[0]], str(fam)) < (RANK[fams[key][0]], str(fams[key])):
        fams[key] = fam
cover = {key: {n for n in targets if n % key[0] == key[1]} for key in fams}
cover = {key: s for key, s in cover.items() if s}
todo = set().union(*cover.values()) if cover else set()
left = sorted(set(targets) - todo)
chosen = []
while todo:
    key = max(cover, key=lambda k: (len(cover[k] & todo), -RANK[fams[k][0]], -k[0]))
    got = cover[key] & todo
    chosen.append((key, fams[key], len(got)))
    todo -= got
by_kind = {}
for key, fam, cnt in chosen:
    by_kind[fam[0]] = by_kind.get(fam[0], 0) + 1
    print(key, fam, cnt)
print(f"{len(chosen)} classes, by kind {by_kind}; left {len(left)} of {len(targets)}: {left}")
