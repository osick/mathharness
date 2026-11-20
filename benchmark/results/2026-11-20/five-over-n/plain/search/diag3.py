"""uncovered sub-classes per splitting prime along the hard thread; usage: diag3.py db.pkl"""
import sys, pickle
L = 121687020
TARGETS = [12809161, 19213741, 37035181, 56805841, 83259541, 95233321, 102473281]
d = pickle.load(open(sys.argv[1], "rb")); QQ = d["Q"]
PR = [p for p in range(2, 200) if all(p % q for q in range(2, p)) and QQ % p == 0]
NEWP = [p for p in PR if L % p]
DBS = [dict() for _ in TARGETS]
for (t, m1, j0), val in d["best"].items():
    DBS[t].setdefault(m1, {})[j0] = val
for ti in range(7):
    n0 = TARGETS[ti]; db = DBS[ti]; mods = sorted(db); cache = {}
    def leaf(Mj, j):
        n = n0 + L * j
        for p in NEWP:
            if Mj % p == 0 and n % p == 0: return 1
        ml = cache.get(Mj)
        if ml is None: ml = cache[Mj] = [m for m in mods if Mj % m == 0]
        for m1 in ml:
            if (j % m1) in db[m1]: return 1
        return 0
    def show(Mj, j):
        res = []
        for p in PR:
            if QQ % (Mj * p): continue
            unc = [j + Mj * i for i in range(p) if not leaf(Mj * p, j + Mj * i)]
            one = "*" if (L * Mj) % p and any((n0 + L * c) % p == 1 for c in unc) else ""
            res.append("%d:%d%s" % (p, len(unc), one))
        print(n0, "Mj", Mj, "j", j, "uncovered per p (* = n=1 mod p uncovered):", " ".join(res), flush=True)
    Mj, j = 1, 0
    show(Mj, j)
    for p in [5, 5, 3, 11, 29]:
        if QQ % (Mj * p): continue
        unc = [j + Mj * i for i in range(p) if not leaf(Mj * p, j + Mj * i)]
        if not unc: print("DONE"); break
        Mj, j = Mj * p, unc[0]
        if p in (11, 29): show(Mj, j)
