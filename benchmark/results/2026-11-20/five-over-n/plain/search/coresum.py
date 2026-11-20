"""summary of core.py pickles: covered share of the fibre c + qZ_q (levels <= 4).
usage: coresum.py q c1,c2,... B1 B2 ..."""
import sys, pickle
q = int(sys.argv[1]); CS = [int(x) for x in sys.argv[2].split(",")]
for B in sys.argv[3:]:
    f = pickle.load(open("../search/tmp/core_%d_%s.pkl" % (q, B), "rb"))
    for c in CS:
        lv = {k: set(rk for (cc, kk, rk) in f if cc == c and kk == k) for k in (1, 2, 3, 4)}
        cov = 0
        for y in range(c, q ** 4, q):
            if lv[1] or y % q ** 2 in lv[2] or y % q ** 3 in lv[3] or y in lv[4]: cov += 1
        print("B", B, "c", c, "balls at levels 1-4:", [len(lv[k]) for k in (1, 2, 3, 4)],
              "level 2:", sorted(lv[2]), "covered share of the fibre %.4f" % (cov / q ** 3))
        if B == sys.argv[-1]:
            for (cc, k, rk), v in sorted(f.items()):
                if cc == c and k == 2: print("      ", v[:4])
