"""Look at the structure of the uncovered classes of a cover.

Usage: python3 residual.py cover.json M p1,p2,...
Prints each uncovered coprime residue with its residues and Legendre symbols mod the given primes.
"""
import sys, json
from math import gcd

cover = json.load(open(sys.argv[1]))
M = int(sys.argv[2])
ps = [int(p) for p in sys.argv[3].split(",")]
cov = bytearray(M)
for c in cover:
    cov[c["r"]::c["m"]] = b"\x01" * len(range(c["r"], M, c["m"]))
unc = [i for i in range(M) if not cov[i] and gcd(i, M) == 1]
print(len(unc), "uncovered coprime classes mod", M)
for u in unc:
    leg = ["+" if pow(u, (p - 1) // 2, p) == 1 else "-" for p in ps]
    print(u, [u % p for p in ps], "".join(leg), "mod1260=%d" % (u % 1260))
