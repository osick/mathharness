"""Covering tree for ONE residue class n0 mod M: try to prove 'every n = n0 mod M is solvable' by splitting
the class into the q classes mod M q (q a small prime), each of which is either
  - a class of multiples of q (when q does not divide M), or
  - contained in the class of one family (exhaust.py, modulus dividing M q), or
  - split again (recursion, depth-limited).
If a finite tree exists, the theorem mod_M_n0 can be proved in Lean by case distinction WITHOUT any new
modulus appearing in a theorem named mod_*_* (the leaves become auxiliary lemmas), so L does not grow.

Usage: python3 tree.py M n0 depth out.json [q1,q2,...]
"""
import sys, json, time
from math import gcd
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from exhaust import search

T0 = time.time()


def log(*a):
    print("[%6.1fs]" % (time.time() - T0), *a, flush=True)


def coverable(M, n0, depth, QS, path):
    info = []
    for q in QS:
        Mq = M * q
        kids = [n0 + M * j for j in range(q)]
        cop = [c for c in kids if gcd(c, Mq) == 1]
        found, _, _ = search(Mq, cop)
        unc = [c for c in cop if not found[c]]
        log(path, "M", M, "n0", n0, "q", q, "uncovered kids", len(unc), "of", len(cop))
        node = dict(M=M, n0=n0, q=q, kids={})
        for c in kids:
            if gcd(c, Mq) != 1:
                node["kids"][str(c)] = ["mult", q]
            elif found[c]:
                node["kids"][str(c)] = ["fam", list(found[c][0])]
        if not unc:
            return node
        info.append((len(unc), q, unc, node))
    if depth == 0:
        return None
    for (nu, q, unc, node) in sorted(info, key=lambda x: (x[0], x[1])):
        ok = True
        for c in unc:
            t = coverable(M * q, c, depth - 1, QS, path + [q])
            if t is None:
                ok = False
                break
            node["kids"][str(c)] = ["tree", t]
        if ok:
            return node
    return None


if __name__ == "__main__":
    M = int(sys.argv[1])
    n0 = int(sys.argv[2])
    depth = int(sys.argv[3])
    QS = [int(x) for x in sys.argv[5].split(",")] if len(sys.argv) > 5 else [2, 3, 5, 7]
    t = coverable(M, n0, depth, QS, [])
    log("RESULT", n0, "tree found" if t else "no tree within depth")
    if t:
        json.dump(t, open(sys.argv[4], "w"))
