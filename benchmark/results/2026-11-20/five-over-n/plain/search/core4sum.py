"""first-level coverage of the points (c1 at p1, c2 at p2, u at p3, v at p4, 1 elsewhere), u, v not 0, 1.
usage: core4sum.py core2.pkl p1 c1 p2 c2 p3 p4
A class (tp, r) with tp | p1 p2 p3 p4 covers (u, v) if r = c_i mod p_i for p_i | tp (i = 1, 2),
r = u mod p3 if p3 | tp, r = v mod p4 if p4 | tp."""
import sys, pickle
found = pickle.load(open(sys.argv[1], "rb"))
p1, c1, p2, c2, p3, p4 = [int(x) for x in sys.argv[2:8]]
cov = set(); nfree = 0
for (tp, r), val in found.items():
    if (p1 * p2 * p3 * p4) % tp: continue
    if tp % p1 == 0 and r % p1 != c1: continue
    if tp % p2 == 0 and r % p2 != c2: continue
    us = [r % p3] if tp % p3 == 0 else range(2, p3)
    vs = [r % p4] if tp % p4 == 0 else range(2, p4)
    if tp % p3 and tp % p4: nfree += 1
    for u in us:
        for v in vs:
            if u > 1 and v > 1: cov.add((u, v))
tot = (p3 - 2) * (p4 - 2)
print("pairs (u, v) covered at the first level:", len(cov), "of", tot, "; classes without", p3, "and", p4, ":", nfree)
badu = sorted(u for u in range(2, p3) if any((u, v) not in cov for v in range(2, p4)))
badv = sorted(v for v in range(2, p4) if any((u, v) not in cov for u in range(2, p3)))
print("u with an uncovered pair:", badu)
print("v with an uncovered pair:", badv)
unc = sorted((u, v) for u in range(2, p3) for v in range(2, p4) if (u, v) not in cov)
print("uncovered pairs:", unc if len(unc) <= 60 else len(unc))
