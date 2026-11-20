"""coverage of the core fibre by the core classes of core2.py.
usage: coregrid.py core2.pkl p1 a1 c1 p2 a2 c2
grid = {(x mod p1^a1, y mod p2^a2): x = c1 mod p1, y = c2 mod p2}; a cell is covered if a core class
(tp, r) with tp | p1^a1 p2^a2 contains it.  Prints the uncovered cells (as x, y) and which classes cover."""
import sys, pickle
found = pickle.load(open(sys.argv[1], "rb"))
p1, a1, c1, p2, a2, c2 = [int(x) for x in sys.argv[2:8]]
M1, M2 = p1 ** a1, p2 ** a2
cls = [(tp, r, v) for (tp, r), v in found.items() if (M1 * M2) % tp == 0]
unc = []; used = {}
for x in range(c1 % p1, M1, p1):
    for y in range(c2 % p2, M2, p2):
        hit = None
        for tp, r, v in cls:
            g1 = 1
            while tp % (g1 * p1) == 0: g1 *= p1
            g2 = tp // g1
            if (x - r) % g1 == 0 and (y - r) % g2 == 0:
                if hit is None or v[2] < hit[2][2]: hit = (tp, r, v)
        if hit is None: unc.append((x, y))
        else: used[(hit[0], hit[1])] = hit[2]
tot = (M1 // p1) * (M2 // p2)
print("grid", M1, "x", M2, "fibre", (c1, c2), ": uncovered", len(unc), "of", tot)
xs = sorted(set(x for x, y in unc)); ys = sorted(set(y for x, y in unc))
print(" uncovered x mod", M1, ":", xs if len(xs) <= 60 else len(xs))
print(" uncovered y mod", M2, ":", ys if len(ys) <= 60 else len(ys))
print(" product?", len(xs) * len(ys) == len(unc))
if len(unc) <= 40: print(" uncovered cells", unc)
print(" classes used:", len(used))
for (tp, r), v in sorted(used.items(), key=lambda kv: kv[1][2])[:25]:
    print("   ", v[0], v[1], "class", v[3], "mod", v[2], " T-part", tp)
