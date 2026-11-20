"""Test: is the set of family classes closed under r -> 1/r (mod m)?

Usage: python3 duality.py cands.pkl
For every candidate class (m, r) it looks for a candidate class (m', r') with m' | m and
r' = r^(-1) mod m'.  Prints, per family, how many classes have such a dual and some that have none.
"""
import sys, pickle
from collections import Counter, defaultdict

c = pickle.load(open(sys.argv[1], "rb"))
bym = defaultdict(set)
for (m, r) in c:
    bym[m].add(r)
mods = sorted(bym)
ok = Counter()
bad = Counter()
ex = defaultdict(list)
dualfam = Counter()
for (m, r), fam in c.items():
    ri = pow(r, -1, m)
    found = None
    for m2 in mods:
        if m2 > m:
            break
        if m % m2 == 0 and (ri % m2) in bym[m2]:
            found = (m2, ri % m2)
            break
    if found:
        ok[fam[0]] += 1
        dualfam[(fam[0], c[found][0], found[0] == m)] += 1
    else:
        bad[fam[0]] += 1
        if len(ex[fam[0]]) < 6:
            ex[fam[0]].append(((m, r), fam))
print("with dual:", dict(ok))
print("without dual:", dict(bad))
print("(family, family of dual, same modulus):", sorted(dualfam.items()))
for k, v in ex.items():
    print(k, v)
