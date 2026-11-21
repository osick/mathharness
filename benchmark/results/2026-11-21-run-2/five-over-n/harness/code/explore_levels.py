"""Exploration (unchecked): the open part of a class a mod 23 (over 1 mod 278460), prime by prime.

Usage: python3 code/explore_levels.py a p1 p2 ...

Level k has the modulus M_k = 278460 * 23 * p1 * ... * pk.  The open set O_k consists of the classes modulo
M_k that are a mod 23, 1 mod 278460, coprime to p1 ... pk, and lie in no valid family class (code/famlib.py)
with modulus dividing M_k.  The class a mod 23 is closed by these primes exactly if some O_k is empty.
The script prints the size of O_k and the residues of its members modulo p1, ..., pk.
"""
import sys
import time

from famlib import family_table

M0 = 278460
L0 = M0 * 23
RES = {1: 1, 4: 5569201, 6: 5012281}


def main():
    a = int(sys.argv[1])
    primes = [int(v) for v in sys.argv[2:]]
    opened = [RES[a]]
    M = L0
    used = []
    for p in primes:
        t0 = time.time()
        Mp = M * p
        keep = lambda W, rho: W % 23 != 0 or rho % 23 == a
        table = family_table(Mp, keep=keep, base=M0)
        by_mod = {}
        for (W, rho) in table:
            by_mod.setdefault(W, set()).add(rho)
        mods = sorted(by_mod.items())
        nxt = []
        for x in opened:
            for j in range(p):
                y = x + M * j
                if y % p == 0:
                    continue
                if not any((y % W) in rhos for W, rhos in mods):
                    nxt.append(y)
        used.append(p)
        M = Mp
        opened = nxt
        print("after %s: %d family classes, %d open  [%.1fs]" % (used, len(table), len(opened), time.time() - t0),
              flush=True)
        if len(opened) <= 400:
            print("   residues mod %s: %s" % (used, sorted(tuple(y % q for q in used) for y in opened)), flush=True)
        if not opened:
            print("CLOSED")
            return


if __name__ == "__main__":
    main()
