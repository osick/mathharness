import sys, pickle
L = 121687020
TARGETS = [12809161, 19213741, 37035181, 56805841, 83259541, 95233321, 102473281]
PR = [2, 3, 5, 7, 11, 29, 31, 37, 41, 43]
d = pickle.load(open(sys.argv[1], "rb")); QQ = d["Q"]
NEWP = [11, 29, 31, 37, 41, 43]
for ti in range(7):
    n0 = TARGETS[ti]
    db = {}
    for (t, m1, j0), val in d["best"].items():
        if t == ti: db.setdefault(m1, {})[j0] = val
    mods = sorted(db)
    def leaf(Mj, j):
        n = n0 + L * j
        for p in NEWP:
            if Mj % p == 0 and n % p == 0: return 1
        for m1 in mods:
            if Mj % m1 == 0 and (j % m1) in db[m1]: return 1
        return 0
    def show(Mj, j):
        res = []
        for p in PR:
            if QQ % (Mj * p): continue
            unc = [j + Mj * i for i in range(p) if not leaf(Mj * p, j + Mj * i)]
            pe = p * (p if (L * Mj) % p == 0 else 1)
            res.append((p, sorted((n0 + L * c) % p for c in unc) if (L * Mj) % p else len(unc)))
        print(n0, "Mj", Mj, "j", j, "uncovered n mod p:", res, flush=True)
    Mj, j = 1, 0
    show(Mj, j)
    for p in [5, 5, 3, 11, 2]:
        unc = [j + Mj * i for i in range(p) if not leaf(Mj * p, j + Mj * i)]
        if not unc: print("DONE"); break
        Mj, j = Mj * p, unc[0]
        if p in (3, 2): show(Mj, j)
