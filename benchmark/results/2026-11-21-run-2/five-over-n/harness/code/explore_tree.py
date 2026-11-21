"""Exploration (unchecked): what is left of the three residual classes when further moduli come in?

Usage: python3 code/explore_tree.py f [f ...]             one further modulus f at a time
       python3 code/explore_tree.py --tree a depth p ...   a tree of case distinctions below a mod 23

The residual classes are n = 1 mod 278460 with n = 1, 4 or 6 mod 23 (three classes modulo L0 = 6404580).

First form: for each f (coprime to L0) the script takes the valid family classes (code/famlib.py) with
modulus dividing L0 * f and lists, for each of the three classes, the subclasses modulo L0 * f that lie in
none of them.

Second form: below the class a mod 23 it splits a class x mod M by the residue modulo one of the given
primes p (the one that leaves the fewest subclasses outside every family class with modulus dividing M * p),
and goes on with the subclasses that are left, to the given depth.  A class all of whose subclasses are
reached is *closed*: it would be a theorem with modulus M.

Classes that share a factor with a new prime are counted as reached (a multiple of a solvable number is
solvable; that needs one explicit solution per prime, not looked at here).
"""
import sys
import time
from math import gcd

from famlib import family_table, divisors

M0 = 278460
L0 = M0 * 23
RES = {1: 1, 4: 5569201, 6: 5012281}     # residue mod 23 -> the class modulo L0


def explore(f, verbose=True):
    M = L0 * f
    t0 = time.time()
    table = family_table(M, base=M0)
    by_mod = {}
    for (W, rho) in table:
        by_mod.setdefault(W, set()).add(rho)
    mods = sorted(by_mod)
    new_primes = [p for p in divisors(f) if p > 1 and all(p % d for d in range(2, p))]
    out = {}
    for a, x0 in RES.items():
        assert x0 % M0 == 1 and x0 % 23 == a
        left = []
        hits = {}
        for j in range(f):
            x = x0 + L0 * j
            if any(x % p == 0 for p in new_primes):
                continue
            for W in mods:
                if (x % W) in by_mod[W]:
                    hits[x] = (W, x % W, table[(W, x % W)][3])
                    break
            else:
                left.append(x)
        out[a] = (left, hits)
    print("f = %d: %d family classes; left over 1, 4, 6 mod 23: %s  [%.1fs]" % (
        f, len(table), [len(out[a][0]) for a in (1, 4, 6)], time.time() - t0), flush=True)
    if verbose:
        for a in (1, 4, 6):
            left, hits = out[a]
            print("  %d mod 23: left %s" % (a, [tuple(x % p for p in new_primes) for x in left]
                                           if len(new_primes) > 1 else [x % f for x in left]))
    return out


def split(x, M, p):
    """The subclasses of x mod M modulo M * p (coprime to p) outside every family class with modulus | M * p."""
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


def tree(x, M, primes, depth, used=(), indent=""):
    """Returns True if the class x mod M is closed within the given depth."""
    best = None
    for p in primes:
        if p in used:
            continue
        t0 = time.time()
        left = split(x, M, p)
        print("%s  try %d: left %d %s [%.1fs]" % (indent, p, len(left), [y % p for y in left], time.time() - t0),
              flush=True)
        if best is None or len(left) < len(best[1]):
            best = (p, left)
        if not left:
            break
    if best is None:
        return False
    p, left = best
    print("%sclass %d mod %d (new primes %s): split by %d leaves %d: %s" % (
        indent, x, M, list(used), p, len(left), [y % p for y in left]), flush=True)
    if not left:
        return True
    if depth <= 1:
        return False
    closed = True
    for y in left:
        if not tree(y, M * p, primes, depth - 1, used + (p,), indent + "    "):
            closed = False
    return closed


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--tree":
        a, depth = int(args[1]), int(args[2])
        print("closed:", tree(RES[a], L0, [int(v) for v in args[3:]], depth))
    else:
        for v in args:
            explore(int(v))
