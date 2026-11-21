"""Session 6: how many open classes (uncovered_all.txt) lie in given classes rho mod m.

usage: python3 hits.py M RHO1 [RHO2 ...]
"""
import sys

m = int(sys.argv[1])
rhos = [int(x) for x in sys.argv[2:]]
U = [int(line) for line in open("uncovered_all.txt") if line.strip() and not line.startswith("#")]
tot = 0
for rho in rhos:
    c = sum(1 for r in U if r % m == rho)
    tot += c
    print("class", rho, "mod", m, "contains", c, "of the", len(U), "open classes")
print("together", tot)
