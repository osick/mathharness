# Session 7: which residues mod 361 of the fibres 7 and 11 are in the session-4 database (level 2)?
import pickle, os
raw = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tmp", "core_19_100000.pkl"), "rb"))
for c in (2, 7, 10, 11):
    lv2 = sorted(set(r % 361 for (cc, k, r) in raw if k == 2 and r % 19 == c))
    inv = sorted(pow(r, -1, 361) for r in lv2)
    print(c, "level-2 residues in the database:", lv2, " their inverses:", inv)
print("7 in db:", any(k == 2 and r % 361 == 7 for (cc, k, r) in raw), " 258 in db:", any(k == 2 and r % 361 == 258 for (cc, k, r) in raw))
