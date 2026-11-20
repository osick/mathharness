"""Exploration (unchecked): which classes of the seven kinds, with modulus dividing L * q, cover the
residues mod q inside a class that the seven kinds with modulus dividing L leave.  Prints the residues
mod q that stay uncovered and, with -v, for each covered residue the hits of smallest modulus and a
greedy cover.

usage: python3 code/explore_23.py [-v] [q [L base1 base2 ...]]
       default: q = 23, L = 278460, base = 1 (the class 1 mod 278460 cut by 23)
       python3 code/explore_23.py 19 6404580 1 5012281 5569201     the three classes left mod 6404580, cut by 19
"""
import sys
from families import classes, divisors
from math import gcd

VERBOSE = "-v" in sys.argv
ARGS = [int(x) for x in sys.argv[1:] if x != "-v"]
q = ARGS[0] if ARGS else 23
L = ARGS[1] if len(ARGS) > 1 else 278460
BASES = ARGS[2:] if len(ARGS) > 2 else [1]
assert L % q != 0
LL = L * q


def prime_powers(m):
    out, p = [], 2
    while p * p <= m:
        if m % p == 0:
            e = 1
            while m % p == 0:
                m //= p
                e *= p
            out.append(e)
        p += 1
    if m > 1:
        out.append(m)
    return out


def sqrt_roots(m, d):
    roots, mod = [0], 1
    for pe in prime_powers(m):
        rs = [x for x in range(pe) if (5 * d * x * x + 1) % pe == 0]
        if not rs:
            return []
        inv = pow(mod, -1, pe)
        roots = [(r0 + mod * ((x - r0) * inv % pe)) % (mod * pe) for r0 in roots for x in rs]
        mod *= pe
    return roots


def six(LL):
    L5, out = LL // 5, []
    ds = divisors(L5)
    for b in ds:
        for d in ds:
            if L5 % (b * d):
                continue
            for m in divisors(5 * b * b * d + 1):
                out.append((5 * b * d, (-m) % (5 * b * d), ("C2", b, d, m)))
            for k in divisors(L5 // (b * d)):
                if gcd(k, 5 * b * d) == 1:
                    M = 5 * b * d * k
                    out.append((M, (-k - 5 * b * b * d) % M, ("A2", b, d, k)))
    return out


def seven(LL):
    L5, out = LL // 5, []
    ds = divisors(L5)
    for m in ds:
        if m == 1:
            continue
        for d in divisors(L5 // m):
            if gcd(m, 5 * d) != 1:
                continue
            roots = sqrt_roots(m, d)
            if not roots:
                continue
            for c in divisors(L5 // (m * d)):
                M = 5 * c * d * m
                for b0 in roots:
                    out.append((M, (5 * c * d * b0 - m) % M, ("C3", c, d, m, b0)))
    return out


fams = classes(LL) + six(LL) + seven(LL)
fams = [f for f in fams if f[0] % q == 0]          # only classes that see q can split a class mod L
fams.sort(key=lambda f: (f[0], f[1], str(f[2])))
for base in BASES:
    assert all(base % f[0] != f[1] for f in classes(L) + six(L) + seven(L)), base
    res = {}
    for i in range(q):
        n = base + L * i
        if n % q == 0:
            continue
        res[n % q] = [f for f in fams if n % f[0] == f[1]]
    left = sorted(r for r in res if not res[r])
    print(f"q = {q}, inside {base} mod {L}: residues mod {q} left: {left} ({len(left)} of {q - 1})")
    if not VERBOSE:
        continue
    for r in sorted(res):
        if res[r]:
            print(r, len(res[r]), res[r][:6])
    # greedy cover: repeatedly take the class that covers the most uncovered residues, smallest modulus first
    todo = {r for r in res if res[r]}
    chosen = []
    while todo:
        best = None
        for f in fams:
            cov = {r for r in todo if f in res[r]}
            if cov and (best is None or len(cov) > len(best[1])):
                best = (f, cov)
        chosen.append(best)
        todo -= best[1]
    print("greedy cover:")
    for f, cov in chosen:
        print("  ", f, sorted(cov))
