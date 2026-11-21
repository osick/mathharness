"""Session 6: project the open classes of STATE.json to the level of the primes <= PMAX.

usage: python3 lowlevel.py STATE.json PMAX OUT.json
OUT.json has L = product of the full prime powers of L(STATE) for the primes <= PMAX,
todo = sorted set of the residues (r mod that level) of the open classes r of STATE,
found = the rows of STATE (so that step.py / step16.py skip the theorems that exist already).
A family class modulo a divisor of the level hits an open class of STATE if and only if it
contains one of these residues; step.py with a huge BOUND then scans ALL divisors of the level.
"""
import json
import sys

st = json.load(open(sys.argv[1]))
parts = [int(s) for s in sys.argv[2].split("+")]     # "23" or "23+37+41": primes <= 23 and 37, 41
pmax, extra = parts[0], parts[1:]
L = st["L"]
lev = 1
for p in list(range(2, pmax + 1)) + extra:
    if all(p % d for d in range(2, p)) and L % p == 0:
        q = p
        while L % (q * p) == 0:
            q *= p
        lev *= q
img = {}
for r in st["todo"]:
    img[r % lev] = img.get(r % lev, 0) + 1
todo = sorted(img)
print("level", lev, "open classes of the state", len(st["todo"]), "images", len(todo))
json.dump(dict(L=lev, chain=st.get("chain", []) + ["level%s" % sys.argv[2]], amax=st.get("amax"), todo=todo,
               found=st["found"], mult=[img[r] for r in todo]), open(sys.argv[3], "w"))
