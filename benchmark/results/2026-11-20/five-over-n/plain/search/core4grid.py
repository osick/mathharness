"""second-level coverage of four-prime core fibres.
usage: core4grid.py core2.pkl p1 c1 p2 c2 p3 p4 u1:v1,u2:v2,...
cells (x mod p1^2, y mod p2^2, z mod p3^2, w mod p4^2), x = c1 mod p1, y = c2 mod p2, z = u mod p3,
w = v mod p4; covered if a core class (tp, r) with tp | (p1 p2 p3 p4)^2 contains the cell."""
import sys, pickle
found = pickle.load(open(sys.argv[1], "rb"))
p1, c1, p2, c2, p3, p4 = [int(x) for x in sys.argv[2:8]]
PAIRS = [tuple(int(t) for t in s.split(":")) for s in sys.argv[8].split(",")]
P = (p1, p2, p3, p4)
M = (p1 * p2 * p3 * p4) ** 2
cls = []
for (tp, r), val in found.items():
    if M % tp: continue
    g = []
    for p in P:
        gp = 1
        while tp % (gp * p) == 0: gp *= p
        g.append(gp)
    cls.append((g, r, val))
for (u, v) in PAIRS:
    c0 = [(g, r) for g, r, val in cls if (g[0] == 1 or r % p1 == c1) and (g[1] == 1 or r % p2 == c2)
          and (g[2] == 1 or r % p3 == u) and (g[3] == 1 or r % p4 == v)]
    unc = 0; tot = 0
    for x in range(c1, p1 * p1, p1):
        cx = [(g, r) for g, r in c0 if (x - r) % g[0] == 0]
        for y in range(c2, p2 * p2, p2):
            cy = [(g, r) for g, r in cx if (y - r) % g[1] == 0]
            for z in range(u, p3 * p3, p3):
                cz = [(g[3], r) for g, r in cy if (z - r) % g[2] == 0]
                if any(g3 == 1 for g3, r in cz):
                    tot += p4; continue
                res = set(r % (p4 * p4) for g3, r in cz if g3 == p4 * p4)
                if any(g3 == p4 for g3, r in cz):
                    tot += p4; continue
                tot += p4
                unc += p4 - len(set(t for t in res if t % p4 == v))
    print("pair", (u, v), "relevant classes", len(c0), "uncovered", unc, "of", tot, "= %.1f %%" % (100.0 * unc / tot), flush=True)
