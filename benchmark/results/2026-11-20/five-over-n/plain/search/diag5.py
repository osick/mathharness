"""uncovered nodes after a fixed sequence of splittings; prints, per prime of the sequence, the set of
residues n mod p^k of the uncovered n (k = full power of p in L*Mj), and whether the set is a product.
usage: diag5.py db.pkl p1,p2,..."""
import sys, pickle
L = 121687020
TARGETS = [12809161, 19213741, 37035181, 56805841, 83259541, 95233321, 102473281]
d = pickle.load(open(sys.argv[1], "rb")); QQ = d["Q"]
SEQ = [int(x) for x in sys.argv[2].split(",")]
NEWP = [p for p in (11, 29, 31, 37, 41, 43, 59, 79, 89) if QQ % p == 0]
DBS = [dict() for _ in TARGETS]
for (t, m1, j0), val in d["best"].items():
    DBS[t].setdefault(m1, {})[j0] = val
for ti in range(7):
    n0 = TARGETS[ti]; db = DBS[ti]; mods = sorted(db)
    R = [0]; Mj = 1; counts = []
    for p in SEQ:
        Mp = Mj * p
        assert QQ % Mp == 0
        ml = [m for m in mods if Mp % m == 0]
        newp = [q for q in NEWP if Mp % q == 0]
        R2 = []
        for j in R:
            for i in range(p):
                c = j + Mj * i
                n = n0 + L * c
                if any(n % q == 0 for q in newp): continue
                if any((c % m1) in db[m1] for m1 in ml): continue
                R2.append(c)
        R, Mj = R2, Mp
        counts.append(len(R))
        if len(R) > 200000 or not R: break
    print(n0, (n0 % 19, n0 % 23), "uncovered after each split", list(zip(SEQ, counts)), flush=True)
    M = L * Mj; prod = 1
    for p in sorted(set(SEQ)):
        pk = 1
        while M % (pk * p) == 0: pk *= p
        S = sorted(set((n0 + L * j) % pk for j in R))
        prod *= len(S)
        print("   n mod", pk, ":", S if len(S) <= 40 else len(S))
    print("   product of sizes", prod, "actual", len(R))
