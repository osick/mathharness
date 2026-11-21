"""For a base chain, report for each candidate next factor q how many lifts stay uncovered
(using all families of search2).

usage: explore2.py CHAIN AMAX QMAX
"""
import sys
from math import gcd
from search import find_identity
from search2 import run, family_table, lookup


def main():
    chain = [int(s) for s in sys.argv[1].split(",")]
    amax = int(sys.argv[2])
    qmax = int(sys.argv[3])
    L, todo, found = run(chain, amax, verbose=False)
    print("base L=%d uncovered=%d theorems=%d" % (L, len(todo), len(found)))
    for q in range(2, qmax):
        if any(q % p == 0 for p in range(2, q)):
            continue
        newL = L * q
        table = family_table(newL)
        mods = sorted(table)
        lifts = 0
        unc = []
        for r0 in todo:
            for j in range(q):
                r = r0 + j * L
                if gcd(r, newL) != 1:
                    continue
                lifts += 1
                if lookup(table, mods, r) is None and find_identity(r, newL, amax) is None:
                    unc.append(r % q if L % q else r // L)
        print("q=%3d lifts=%4d uncovered=%4d ratio=%.4f  res mod q (or j): %s"
              % (q, lifts, len(unc), len(unc) * len(todo) / lifts, sorted(set(unc))[:30]), flush=True)


if __name__ == "__main__":
    main()
