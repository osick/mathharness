"""How do the open classes mod L split when a prime q is put into the modulus?  Exhaustive (exhaust.py).

Usage: python3 exhaust_q.py L q r1,r2,... out.json
Targets: all n0 = r + L j (j < q) prime to L q, n0 > 1.  Prints how many of them have no family with
modulus dividing L q, and writes for each covered target one family to out.json.
"""
import sys, json
from math import gcd
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from exhaust import search

L = int(sys.argv[1])
q = int(sys.argv[2])
rs = [int(x) for x in sys.argv[3].split(",")]
M = L * q
targets = [r + L * j for r in rs for j in range(q) if gcd(r + L * j, M) == 1 and r + L * j > 1]
found, ncand, npairs = search(M, targets)
unc = [n0 for n0 in targets if not found[n0]]
ncop = sum(1 for r in rs for j in range(q) if gcd(r + L * j, M) == 1)
print("L", L, "q", q, "M", M, "pairs", npairs, "targets", len(targets), "classes prime to M inside the open classes", ncop,
      "of these uncovered (incl. the class of 1 if it is among them)", len(unc) + (1 if 1 in rs else 0), flush=True)
print("uncovered:", unc)
json.dump({str(k): v[:3] for k, v in found.items()}, open(sys.argv[4], "w"))
