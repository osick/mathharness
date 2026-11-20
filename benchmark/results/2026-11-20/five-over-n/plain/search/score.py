"""Simulate the scoring: read theorem names mod_M_r from the Lean results file, compute L and the
two shares, list uncovered coprime classes, and write a Lean file that re-states every theorem
(exact statement form) and prints its axioms.

Usage: python3 score.py ../lean/FiveOverN/Results.lean /path/to/AxiomCheck.lean
Then:  (cd ../lean && lake env lean /path/to/AxiomCheck.lean | sort | uniq -c)
"""
import sys, re
from math import gcd

src = open(sys.argv[1]).read()
names = re.findall(r"^theorem mod_(\d+)_(\d+) ", src, re.M)
classes = [(int(m), int(r)) for m, r in names]
assert len(set(classes)) == len(classes)
L = 1
for m, _ in classes:
    L = L * m // gcd(L, m)
cov = bytearray(L)
for m, r in classes:
    assert 0 <= r < m
    cov[r::m] = b"\x01" * len(range(r, L, m))
tot = sum(cov)
cop = [i for i in range(L) if gcd(i, L) == 1]
unc = [i for i in cop if not cov[i]]
print("theorems", len(classes), "L", L)
print("share of all classes covered: %d/%d = %.8f" % (tot, L, tot / L))
print("share of coprime classes covered: %d/%d = %.8f" % (len(cop) - len(unc), len(cop), 1 - len(unc) / len(cop)))
print("uncovered coprime classes:", unc)
if len(sys.argv) > 2:
    with open(sys.argv[2], "w") as f:
        f.write("import FiveOverN\nopen FiveOverN\n")
        for m, r in classes:
            f.write(f"example (n : Nat) (hn : 2 ≤ n) (h : n % {m} = {r}) : Solvable n := mod_{m}_{r} n hn h\n")
            f.write(f"#print axioms mod_{m}_{r}\n")
