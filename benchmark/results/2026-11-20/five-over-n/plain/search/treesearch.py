"""Covering-tree search against the class database written by cover.py (session 3).

Usage: python3 treesearch.py maxdepth K outprefix db1.pkl [db2.pkl ...]
For each target n0 (index in cover.TARGETS) looks for a tree: node = class j mod Mj (n = n0 + L j);
leaf if n is a multiple of a prime p | Mj, p not dividing L, or if the class lies in a database class;
otherwise split by a prime p (Mj p | Q).  Writes outprefix_<n0>.json for every tree found.
"""
import sys, json, pickle, time
sys.setrecursionlimit(10000)

L = 121687020
TARGETS = [12809161, 19213741, 37035181, 56805841, 83259541, 95233321, 102473281]
PR = [p for p in range(2, 200) if all(p % d for d in range(2, p))]
import os
if os.environ.get("PRIMES"):            # restrict the splitting primes, e.g. PRIMES=2,3,5,7,11,29,43
    PR = [int(x) for x in os.environ["PRIMES"].split(",")]
START = int(os.environ.get("START", "0"))   # first depth of the iterative deepening
maxdepth = int(sys.argv[1])
K = int(sys.argv[2])
prefix = sys.argv[3]
DB = [dict() for _ in TARGETS]
QQ = 1
for fn in sys.argv[4:]:
    d = pickle.load(open(fn, "rb"))
    from math import gcd
    QQ = QQ * d["Q"] // gcd(QQ, d["Q"])
    for (ti, m1, j0), val in d["best"].items():
        DB[ti].setdefault(m1, {}).setdefault(j0, val)
print("database loaded, Q =", QQ, [sum(len(v) for v in db.values()) for db in DB], flush=True)
NEWP = [p for p in PR if L % p and QQ % p == 0]


def run(ti):
    n0 = TARGETS[ti]
    db = DB[ti]
    mods = sorted(db)
    modcache = {}
    T0 = time.time()

    def leaf(Mj, j):
        n = n0 + L * j
        for p in NEWP:
            if Mj % p == 0 and n % p == 0:
                return ["mult", p]
        ml = modcache.get(Mj)
        if ml is None:
            ml = modcache[Mj] = [m for m in mods if Mj % m == 0]
        for m1 in ml:
            v = db[m1].get(j % m1)
            if v is not None:
                return ["fam", list(v[0]), v[1], v[2]]
        return None

    fail = {}
    nodes = [0]

    def search(Mj, j, depth):
        if fail.get((Mj, j), -1) >= depth:
            return None
        nodes[0] += 1
        opts = []
        for p in PR:
            if QQ % (Mj * p):
                continue
            kids = {}
            unc = []
            for i in range(p):
                c = j + Mj * i
                lf = leaf(Mj * p, c)
                if lf is None:
                    unc.append(c)
                else:
                    kids[c] = lf
            opts.append((len(unc) / p, len(unc), p, unc, kids))
            if not unc:
                break
        opts.sort(key=lambda o: (o[1], o[2]))
        if opts and opts[0][1] == 0:
            _, _, p, unc, kids = opts[0]
            return dict(Mj=Mj, j=j, q=p, kids={str(c): v for c, v in kids.items()})
        if depth > 0:
            for (_, nu, p, unc, kids) in opts[:K]:
                ok = True
                sub = {}
                for c in unc:
                    t = search(Mj * p, c, depth - 1)
                    if t is None:
                        ok = False
                        break
                    sub[c] = ["tree", t]
                if ok:
                    kids = dict(kids)
                    kids.update(sub)
                    return dict(Mj=Mj, j=j, q=p, kids={str(c): v for c, v in kids.items()})
        fail[(Mj, j)] = depth
        return None

    for depth in range(START, maxdepth + 1):
        t = search(1, 0, depth)
        print(n0, "depth", depth, "nodes", nodes[0], "time %.1f" % (time.time() - T0),
              "FOUND" if t else "no tree", flush=True)
        if t:
            json.dump(dict(n0=n0, tree=t), open("%s_%d.json" % (prefix, n0), "w"))
            return n0, True
    return n0, False


if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(7) as pool:
        print(pool.map(run, range(len(TARGETS))))
