"""coverage of three-prime core fibres at the second level.
usage: core3grid.py core2.pkl p1 c1 p2 c2 p3 v1,v2,...
cells (x mod p1^2, y mod p2^2, z mod p3^2) with x = c1 mod p1, y = c2 mod p2, z = v mod p3; a cell is
covered if a core class (tp, r) with tp | (p1 p2 p3)^2 contains it."""
import sys, pickle
found = pickle.load(open(sys.argv[1], "rb"))
p1, c1, p2, c2, p3 = [int(x) for x in sys.argv[2:7]]
VS = [int(x) for x in sys.argv[7].split(",")]
M = (p1 * p2 * p3) ** 2
cls = []
for (tp, r), val in found.items():
    if M % tp: continue
    g = []
    for p in (p1, p2, p3):
        gp = 1
        while tp % (gp * p) == 0: gp *= p
        g.append(gp)
    cls.append((g, r))
for v in VS:
    unc = 0; tot = 0
    for x in range(c1, p1 * p1, p1):
        for y in range(c2, p2 * p2, p2):
            cl2 = [(g, r) for g, r in cls if (x - r) % g[0] == 0 and (y - r) % g[1] == 0]
            for z in range(v, p3 * p3, p3):
                tot += 1
                if not any((z - r) % g[2] == 0 for g, r in cl2): unc += 1
    print("fibre", (c1, c2, v), "uncovered", unc, "of", tot, "= %.1f %%" % (100.0 * unc / tot))
