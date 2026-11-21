"""Exploration (unchecked): try to close a class a mod 23 (over 1 mod 278460) by case distinctions,
allowing powers of the primes that are already in the modulus (5 -> 25 -> 125 ..., 23 -> 529, ...).

Usage: python3 code/explore_close.py a depth [--path p,p,...] p1 p2 ...

A node is a class x mod M.  It is split by one of the given primes p (the same prime may be used again
and again): its subclasses modulo M * p that are coprime to p and lie in no valid family class
(code/famlib.py) with modulus dividing M * p are left, and the search goes on below them, to the given depth.
At each node the prime that leaves the fewest subclasses is taken.  With --path the first splits are forced
(in this order) before the choice becomes free.

A class all of whose subclasses are reached is closed: it would be a theorem with its own modulus.
"""
import sys
import time
from math import gcd

from famlib import family_table

M0 = 278460
L0 = M0 * 23
RES = {1: 1, 4: 5569201, 6: 5012281}

NODES = [0]


def split(x, M, p):
    """The subclasses of x mod M modulo M * p, coprime to p, outside every family class with modulus | M * p."""
    keep = lambda W, rho: (rho - x) % gcd(W, M) == 0
    table = family_table(M * p, keep=keep, base=M0)
    by_mod = {}
    for (W, rho) in table:
        by_mod.setdefault(W, set()).add(rho)
    left = []
    for j in range(p):
        y = x + M * j
        if y % p == 0:
            continue
        if not any((y % W) in rhos for W, rhos in by_mod.items()):
            left.append(y)
    return left


def describe(x, M):
    out = []
    m = M // L0
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61):
        if m % p == 0:
            pk = 1
            mm = M
            while mm % p == 0:
                mm //= p
                pk *= p
            out.append("%d mod %d" % (x % pk, pk))
    return ", ".join(out)


def tree(x, M, primes, depth, path, indent=""):
    """Returns the number of open leaves below x mod M (0 means closed)."""
    NODES[0] += 1
    if path:
        cands, rest = [path[0]], path[1:]
    else:
        cands, rest = primes, []
    best = None
    for p in cands:
        t0 = time.time()
        left = split(x, M, p)
        print("%s  try %d: left %d of %d  [%.1fs]" % (indent, p, len(left), p, time.time() - t0), flush=True)
        if best is None or len(left) < len(best[1]):
            best = (p, left)
        if not left:
            break
    p, left = best
    print("%s[%s] split by %d leaves %d: %s" % (indent, describe(x, M), p, len(left),
                                               [describe(y, M * p) for y in left]), flush=True)
    if not left:
        return 0
    if depth <= 1:
        return len(left)
    total = 0
    for y in left:
        total += tree(y, M * p, primes, depth - 1, rest, indent + "    ")
    return total


if __name__ == "__main__":
    args = sys.argv[1:]
    a, depth = int(args[0]), int(args[1])
    args = args[2:]
    path = []
    if args and args[0] == "--path":
        path = [int(v) for v in args[1].split(",")]
        args = args[2:]
    primes = [int(v) for v in args]
    t0 = time.time()
    n = tree(RES[a], L0, primes, depth, path)
    print("open leaves: %d   nodes: %d   [%.0fs]" % (n, NODES[0], time.time() - t0))
