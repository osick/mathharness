"""Exploration (unchecked): which further modulus shrinks the 35 open classes modulo 54625 most?

Usage: python3 code/explore_next.py p1 p2 ...

The open classes are the 35 triples (n mod 23, n mod 19, n mod 125) of the theorem "An n that is 1 modulo
278460 is solvable unless it lies in one of 35 classes modulo 54625", as classes modulo
M = 278460 * 437 * 25.  For each p the script splits every one of them into its subclasses modulo M * p
(coprime to p) and counts those outside every valid family class (code/famlib.py) with modulus dividing
M * p, separately for n = 1, 4, 6 modulo 23.  A prime p that divides M means the next power of p.
"""
import sys
import time

from famlib import family_table

M0 = 278460
M = M0 * 437 * 25
OPEN = {(1, 1): (1, 6, 21, 26, 51, 76, 101), (1, 2): (1, 21, 26, 76), (1, 7): (1, 26, 51, 76, 101),
        (1, 10): (1, 6, 51, 101), (1, 11): (1, 26, 51, 76, 101), (4, 1): (1, 21, 26, 76, 101),
        (4, 2): (1, 21, 26, 76), (6, 1): (21,)}


def classes():
    out = []
    for (a, b), rs in OPEN.items():
        for r in rs:
            x = next(v for v in range(1, M, M0) if v % 23 == a and v % 19 == b and v % 125 == r)
            out.append((a, b, r, x))
    return out


def main():
    cls = classes()
    assert len(cls) == 35
    for p in [int(v) for v in sys.argv[1:]]:
        t0 = time.time()
        table = family_table(M * p, base=M0)
        by_mod = {}
        for (W, rho) in table:
            by_mod.setdefault(W, set()).add(rho)
        mods = sorted(by_mod.items())
        left = {1: 0, 4: 0, 6: 0}
        total = {1: 0, 4: 0, 6: 0}
        detail = []
        for a, b, r, x in cls:
            mine = []
            for j in range(p):
                y = x + M * j
                if y % p == 0:
                    continue
                total[a] += 1
                if not any((y % W) in rhos for W, rhos in mods):
                    mine.append(j)
            left[a] += len(mine)
            detail.append(((a, b, r), len(mine)))
        print("p = %d: open %d + %d + %d = %d of %d  (a = 1, 4, 6)  [%.0fs]" % (
            p, left[1], left[4], left[6], sum(left.values()), sum(total.values()), time.time() - t0), flush=True)
        print("   per class:", " ".join("%s:%d" % (str(k).replace(" ", ""), v) for k, v in detail), flush=True)


if __name__ == "__main__":
    main()
