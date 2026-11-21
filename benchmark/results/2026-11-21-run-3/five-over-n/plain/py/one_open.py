#!/usr/bin/env python3
"""Session 5: for which multiples L' = 278460*k (k | L/278460) do the theorems mod_M_r with M | L'
leave only FEW residue classes open?  (Exactly one open class = the class of 1 = a Stewart-type
theorem "every n >= 2 with n !== 1 (mod L') is solvable" with a bigger modulus.)

usage: python3 one_open.py ../lean [KMAX] [WORKMAX]
Reads only the theorem names.  For every k | L/278460 with k <= KMAX: sieve from the single open
class 1 mod 278460 through the primes of k (ascending); prints k, L', number of open classes.
"""
import sys
import os
from math import gcd
from itertools import combinations

from score2 import factor, read_theorems

lean = os.path.abspath(sys.argv[1])
KMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
WORKMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 3 * 10 ** 7
thms = read_theorems(lean)
L = 1
by_mod = {}
for _, M, r in thms:
    L = L * M // gcd(L, M)
    by_mod.setdefault(M, set()).add(r)
BASE = 278460
rest = factor(L // BASE)
print("L/278460 =", rest)
ks = {1}
for p in rest:
    ks |= {k * p for k in ks if k * p <= KMAX}
memo = {(): [1]}


def open_set(primes):
    """open residues mod 278460*prod(primes) (primes ascending, with multiplicity)"""
    if primes in memo:
        return memo[primes]
    prev = open_set(primes[:-1])
    if prev is None:
        memo[primes] = None
        return None
    p = primes[-1]
    cur = BASE
    for q in primes[:-1]:
        cur *= q
    new = cur * p
    mods = [(M, by_mod[M]) for M in by_mod if new % M == 0 and cur % M != 0]
    if len(prev) * p * max(1, len(mods)) > WORKMAX:
        memo[primes] = None
        return None
    out = []
    for r0 in prev:
        for j in range(p):
            r = r0 + j * cur
            for M, s in mods:
                if r % M in s:
                    break
            else:
                out.append(r)
    memo[primes] = out
    return out


res = []
for k in sorted(ks):
    pr = tuple(factor(k)) if k > 1 else ()
    o = open_set(pr)
    Lp = BASE * k
    phi = Lp
    for q in set(factor(Lp)):
        phi = phi // q * (q - 1)
    res.append((k, Lp, None if o is None else len(o), phi))
for k, Lp, c, phi in res:
    if c is None:
        print("k=%-8d L'=%-18d open: (skipped, too much work)" % (k, Lp))
    else:
        print("k=%-8d L'=%-18d open %-7d coprime share open %.3e   %s"
              % (k, Lp, c, c / phi, "*".join(map(str, factor(k))) if k > 1 else ""))
best = sorted((c / phi, c, Lp, k) for k, Lp, c, phi in res if c is not None)[:15]
print("smallest open shares:")
for sh, c, Lp, k in best:
    print("   share %.3e  open %d  L' = %d  k = %d" % (sh, c, Lp, k))
few = sorted((c, Lp, k) for k, Lp, c, phi in res if c is not None and c <= 3)
print("at most 3 open classes:", few)
