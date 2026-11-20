"""Recompute the two shares from the theorem names in lean/FiveOverN/*.lean (naive enumeration),
and write lean/AxiomCheck.lean-style input to stdout if called with --axioms.
Usage: python3 score.py            -> shares
       python3 score.py --axioms   -> prints a Lean file that restates and re-proves every theorem
"""
import re, sys, glob, time
from math import gcd

names = []
for f in sorted(glob.glob("lean/FiveOverN/*.lean")):
    for m in re.finditer(r"^theorem mod_(\d+)_(\d+) \(n : Nat\) \(hn : 2 ≤ n\) \(h : n % (\d+) = (\d+)\) : Solvable n", open(f).read(), re.M):
        M, r, M2, r2 = map(int, m.groups())
        assert (M, r) == (M2, r2), m.group(0)
        names.append((M, r))
assert len(names) == len(set(names))

if "--axioms" in sys.argv:
    print("import FiveOverN\nnamespace FiveOverN")
    for M, r in names:
        print(f"example (n : Nat) (hn : 2 ≤ n) (h : n % {M} = {r}) : Solvable n := mod_{M}_{r} n hn h")
        print(f"#print axioms mod_{M}_{r}")
    print("end FiveOverN")
    sys.exit()

L = 1
for M, _ in names:
    L = L * M // gcd(L, M)
t0 = time.time()
byM = {}
for M, r in names:
    byM.setdefault(M, set()).add(r)
items = sorted(byM.items())
cov = tot_c = cov_c = 0
unc = []
for a in range(L):
    c = any(a % M in S for M, S in items)
    cov += c
    if gcd(a, L) == 1:
        tot_c += 1
        cov_c += c
        if not c:
            unc.append(a)
print(f"theorems {len(names)}, L = {L}")
print(f"share of all classes: {cov}/{L} = {cov/L:.6%}")
print(f"share of coprime classes: {cov_c}/{tot_c} = {cov_c/tot_c:.6%}")
print(f"uncovered coprime classes: {len(unc)}; all = 1 mod 1260: {all(a % 1260 == 1 for a in unc)}; time {time.time()-t0:.1f}s")
print("uncovered residues mod 11:", sorted(set(a % 11 for a in unc)), "mod 13:", sorted(set(a % 13 for a in unc)), "mod 17:", sorted(set(a % 17 for a in unc)))
open("uncovered.txt", "w").write(f"# coprime residues mod {L} not covered by a theorem\n" + "\n".join(map(str, unc)) + "\n")
