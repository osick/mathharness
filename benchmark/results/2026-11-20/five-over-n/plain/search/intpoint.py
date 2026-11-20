"""Which integer points x (x at 19, 1 at every other prime) are missed by all 19-core classes of a
core.py database?   python3 search/intpoint.py search/tmp/core_19_100000.pkl
"""
import pickle, sys

db = pickle.load(open(sys.argv[1], "rb"))
q = 19
print(len(db), "entries; sample:", list(db.items())[:2])
for c in (2, 7, 10, 11):
    keys = sorted((k, r) for (cc, k, r) in db if cc == c)
    print("c =", c, "levels:", {k: sum(1 for kk, _ in keys if kk == k) for k in sorted({k for k, _ in keys})})
    for k, r in keys:
        if r % q != c:
            print("  BAD key", k, r)
    # small positive / negative integers in the fibre
    unc = []
    for x in list(range(c, 19 ** 3, 19)):
        cov = [(k, r) for (k, r) in keys if (x - r) % q ** k == 0]
        if not cov:
            unc.append(x)
    print("  positive x < 6859 in the fibre: uncovered", len(unc), "of 361; first:", unc[:12])
    cov = [(k, r, db[(c, k, r)][:2]) for (k, r) in keys if (c - r) % q ** k == 0]
    print("  classes containing the point x = c:", cov)
    for x in (c - 19, c - 38):
        cov = [(k, r, db[(c, k, r)][:2]) for (k, r) in keys if (x - r) % q ** k == 0]
        print("  classes containing x =", x, ":", cov[:4])
