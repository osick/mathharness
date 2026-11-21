"""Parallel continuation of search2: add further factors to an earlier result.

usage: search3.py STEPS AMAX OUT.json PREV.json [NPROC]
   e.g. search3.py 47 400 found_big3.json found_big2.json 8
Same algorithm as search2.run, the open classes are distributed over NPROC processes.
"""
import json
import sys
from math import gcd
from multiprocessing import Pool

from search import find_identity, minimize
from search2 import family_table, lookup

G = {}


def work(chunk):
    L, step, amax = G["L"], G["step"], G["amax"]
    table, mods = G["table"], G["mods"]
    newL = L * step
    nxt = []
    found = {}
    for r0 in chunk:
        for j in range(step):
            r = r0 + j * L
            if gcd(r, newL) != 1:
                continue
            hit = lookup(table, mods, r)
            if hit is not None:
                found.setdefault((hit[0], hit[1]), hit[2])
                continue
            ident = find_identity(r, newL, amax)
            if ident is None:
                nxt.append(r)
            else:
                r2, M2 = minimize(r, newL, ident)
                a, (k1, e1), (k2, e2) = ident
                found.setdefault((M2, r2), ["K", a, k1, e1, k2, e2])
    return nxt, found


def main():
    steps = [int(s) for s in sys.argv[1].split(",")]
    amax = int(sys.argv[2])
    out = sys.argv[3]
    prev = json.load(open(sys.argv[4]))
    nproc = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    L, todo = prev["L"], prev["todo"]
    found = {(row[0], row[1]): row[2:] for row in prev["found"]}
    for step in steps:
        table = family_table(L * step)
        G.update(L=L, step=step, amax=amax, table=table, mods=sorted(table))
        size = max(1, len(todo) // (nproc * 8))
        chunks = [todo[i:i + size] for i in range(0, len(todo), size)]
        with Pool(nproc) as pool:
            results = pool.map(work, chunks)
        nxt = []
        for part, fnd in results:
            nxt.extend(part)
            for k, v in fnd.items():
                found.setdefault(k, v)
        L, todo = L * step, nxt
        print("L=%d: uncovered coprime classes %d; theorems so far %d" % (L, len(todo), len(found)), flush=True)
    data = dict(L=L, chain=prev.get("chain", []) + steps, amax=amax, todo=todo,
                found=[[M, r] + tag for (M, r), tag in sorted(found.items())])
    with open(out, "w") as f:
        json.dump(data, f)


if __name__ == "__main__":
    main()
