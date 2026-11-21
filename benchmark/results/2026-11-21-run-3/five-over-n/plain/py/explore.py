"""For a base chain, report for each candidate next factor q how many lifts stay uncovered.

usage: explore.py CHAIN AMAX QMAX
"""
import sys
from math import gcd
from search import find_identity


def run_chain(chain, amax):
    L = 5
    todo = [1, 2, 3, 4]
    for step in chain:
        newL = L * step
        nxt = []
        for r0 in todo:
            for j in range(step):
                r = r0 + j * L
                if gcd(r, newL) == 1 and find_identity(r, newL, amax) is None:
                    nxt.append(r)
        L, todo = newL, nxt
    return L, todo


def main():
    chain = [int(s) for s in sys.argv[1].split(",")]
    amax = int(sys.argv[2])
    qmax = int(sys.argv[3])
    L, todo = run_chain(chain, amax)
    print("base L=%d uncovered=%d" % (L, len(todo)))
    for q in range(2, qmax):
        if any(q % p == 0 for p in range(2, q)):
            continue
        newL = L * q
        lifts = 0
        unc = 0
        for r0 in todo:
            for j in range(q):
                r = r0 + j * L
                if gcd(r, newL) != 1:
                    continue
                lifts += 1
                if find_identity(r, newL, amax) is None:
                    unc += 1
        print("q=%3d lifts=%4d uncovered=%4d ratio=%.4f" % (q, lifts, unc, unc * len(todo) / lifts), flush=True)


if __name__ == "__main__":
    main()
