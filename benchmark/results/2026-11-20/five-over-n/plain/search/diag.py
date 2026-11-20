import sys, pickle
L = 121687020
TARGETS = [12809161, 19213741, 37035181, 56805841, 83259541, 95233321, 102473281]
PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
d = pickle.load(open(sys.argv[1], "rb")); QQ = d["Q"]
ti = int(sys.argv[2]); n0 = TARGETS[ti]
db = {}
for (t, m1, j0), val in d["best"].items():
    if t == ti: db.setdefault(m1, {})[j0] = val
mods = sorted(db)
NEWP = [p for p in PR if L % p]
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
        res.append((p, len(unc)))
    print("node Mj", Mj, "j", j, "uncovered per prime:", res, flush=True)
    return res
# follow the thread through 2,3,5,5,11,7
Mj, j = 1, 0
show(Mj, j)
for p in [5, 5, 3, 11, 2, 7]:
    unc = [j + Mj * i for i in range(p) if not leaf(Mj * p, j + Mj * i)]
    print("split", p, "uncovered", unc)
    if not unc: break
    Mj, j = Mj * p, unc[0]
    show(Mj, j)
