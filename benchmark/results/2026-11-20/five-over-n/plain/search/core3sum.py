"""which residues v mod p3 have a T-core class at level 1, T = (p1, p2, p3), fibre (c1, c2, v)?
usage: core3sum.py core2.pkl p1 c1 p2 c2 p3
A class (tp, r) counts for v if tp | p1 p2 p3, p3 | tp, r = v mod p3, and r = c_i mod p_i when p_i | tp."""
import sys, pickle
found = pickle.load(open(sys.argv[1], "rb"))
p1, c1, p2, c2, p3 = [int(x) for x in sys.argv[2:7]]
have = {}
for (tp, r), v in found.items():
    if (p1 * p2 * p3) % tp or tp % p3: continue
    if tp % p1 == 0 and r % p1 != c1: continue
    if tp % p2 == 0 and r % p2 != c2: continue
    u = r % p3
    if u not in have or v[2] < have[u][2]: have[u] = v
miss = [u for u in range(2, p3) if u not in have]
print("residues v mod", p3, "with a level-1 core class:", len([u for u in have if u > 1]), "of", p3 - 2)
print("missing:", miss)
for u in sorted(have)[:12]: print("  v =", u, have[u][:4])
