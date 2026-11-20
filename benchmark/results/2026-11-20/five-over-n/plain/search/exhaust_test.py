"""Test of exhaust.py: for every class (m, r) of a cover json pick n0 = r mod m prime to M and check that the
exhaustive search finds at least one family for n0 mod M, and that the family of the cover is among them
whenever it is valid on the whole class n0 mod M.

Usage: python3 exhaust_test.py M cover.json
"""
import sys, json, random
from math import gcd
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from exhaust import search, valid

M = int(sys.argv[1])
cover = json.load(open(sys.argv[2]))
random.seed(1)
targets = {}
for c in cover:
    m, r = c["m"], c["r"]
    while True:
        n0 = r + m * random.randrange(M // m)
        if gcd(n0, M) == 1 and n0 > 1:
            break
    targets[n0] = tuple(c["fam"])
found, ncand, npairs = search(M, list(targets))
bad = 0
for n0, fam in targets.items():
    fs = set(tuple(f) for f in found[n0])
    assert valid(fam, n0, M)
    if fam not in fs:
        bad += 1
        print("MISSING", n0, fam, "found", len(fs))
print("targets", len(targets), "missing cover families", bad, "min number of families found",
      min(len(v) for v in found.values()))
