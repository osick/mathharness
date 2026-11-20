"""Exploration (unchecked): close a leftover class r mod L completely, with auxiliary multipliers.

For a multiplier j = p1 * ... * pk (primes, repetition allowed) let S(r, j) be the set of residues x mod L*j
over r that lie in no class of the seven kinds (code/cutlib.py) with modulus dividing L*j and are not a
multiple of a prime p | j with p not dividing L.  If S(r, j) is empty, every n = r mod L is solvable.

S(r, j) is computed level by level: x is a candidate if x mod L*j/p is in S(r, j/p) for every prime p | j,
and a candidate survives if no class with modulus M | L*j, M divisible by the full p-part of L*j for every
p | j, contains it (the other moduli divide some L*j/p and were tested there).

usage: python3 code/explore_tree.py L base1,base2,... maxlevel [maxcand] [workers] [p1,p2,...]
writes notes/tree-<L>.json (the hits found, for the generator)
"""
import json
import sys
from itertools import combinations_with_replacement
from math import gcd
from multiprocessing import Pool

from cutlib import divisors, factor, sqrt_roots

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
RANK = {"A": 0, "C": 0, "B": 0, "C2": 1, "A2": 1, "D": 2, "C3": 3}


def coprime_part(n, a):
    """n with every prime of a removed"""
    g = gcd(n, a)
    while g > 1:
        n //= g
        g = gcd(n, a)
    return n


def table(LL, Q):
    """dict M -> dict r -> family: the classes of the seven kinds with M | LL and Q | M."""
    assert LL % 5 == 0 and LL % Q == 0
    L5 = LL // 5
    ds = divisors(L5)
    out = {}

    def add(M, r, fam):
        assert LL % M == 0 and M % Q == 0
        slot = out.setdefault(M, {})
        r %= M
        if r not in slot or (RANK[fam[0]], str(fam)) < (RANK[slot[r][0]], str(slot[r])):
            slot[r] = fam

    # A, C (a, b, k): k | a + b, gcd(a, b) = 1, a <= b
    for a in ds:
        for b in divisors(coprime_part(L5, a)):
            if b < a:
                continue
            M = 5 * a * b
            if M % Q:
                continue
            for k in divisors(a + b):
                add(M, -k, ("A", a, b, k))
                if gcd(k, M) == 1:
                    add(M, -pow(k, -1, M), ("C", a, b, k))
    # B (w, e1, e2) and D (m, e1, e2)
    for q in divisors(LL):
        if q % 5 != 4:
            continue
        w = (q + 1) // 5
        if q % Q == 0:
            for e1 in divisors(w):
                for e2 in divisors(w):
                    if gcd(e1, e2) == 1:
                        add(q, -e1 * pow(e2, -1, q), ("B", w, e1, e2))
        if L5 % q:
            continue
        rest = coprime_part(L5 // q, q)
        for e1 in divisors(rest):
            for e2 in divisors(coprime_part(rest, e1)):
                m0 = 5 * e1 * e2
                M = m0 * q
                if M % Q:
                    continue
                c1, c2 = (-q) % m0, (-e1 * pow(e2, -1, q)) % q
                add(M, c1 + m0 * ((c2 - c1) * pow(m0, -1, q) % q), ("D", q, e1, e2))
    # C2 (b, d, m), A2 (b, d, k)
    for b in ds:
        for d in divisors(L5 // b):
            M = 5 * b * d
            if M % Q == 0:
                for m in divisors(5 * b * b * d + 1):
                    add(M, -m, ("C2", b, d, m))
            for k in divisors(coprime_part(L5 // (b * d), 5 * b * d)):
                if (M * k) % Q == 0:
                    add(M * k, -k - 5 * b * b * d, ("A2", b, d, k))
    # C3 (c, d, m, b0)
    for m in ds:
        if m == 1 or m % 5 == 0:
            continue
        for d in divisors(coprime_part(L5 // m, m)):
            cs = [c for c in divisors(L5 // (m * d)) if (5 * c * d * m) % Q == 0]
            if not cs:
                continue
            roots = sqrt_roots(m, d)
            for c in cs:
                for b0 in roots:
                    add(5 * c * d * m, 5 * c * d * b0 - m, ("C3", c, d, m, b0))
    return out


def work(task):
    LL, Q, targets = task
    tab = sorted(table(LL, Q).items())
    hits = {}
    for x in targets:
        best = None
        for M, slot in tab:
            fam = slot.get(x % M)
            if fam is not None and (best is None or (RANK[fam[0]], M) < (RANK[best[2][0]], best[0])):
                best = (M, x % M, fam)
        if best:
            hits[x] = best
    return LL, hits


def main():
    L = int(sys.argv[1])
    bases = [int(x) for x in sys.argv[2].split(",")]
    maxlevel = int(sys.argv[3])
    maxcand = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    workers = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    primes = [int(x) for x in sys.argv[6].split(",")] if len(sys.argv) > 6 else PRIMES
    S = {(): {b: [b] for b in bases}}          # tuple of primes -> base -> survivors mod L*j
    found = {}                                 # str(x mod L*j) -> (L*j, M, r, fam) or multiples
    closed = {}
    for level in range(1, maxlevel + 1):
        tasks, cands = [], {}
        for T in combinations_with_replacement(primes, level):
            j = 1
            for p in T:
                j *= p
            LL = L * j
            Q = 1
            for p in set(T):
                q = p
                while LL % (q * p) == 0:
                    q *= p
                Q *= q
            subs = [tuple(x for i, x in enumerate(T) if i != i0) for i0 in range(level)]
            subs = sorted(set(subs))
            if any(s not in S for s in subs):
                continue
            cand = {}
            for b in bases:
                if b in closed or any(b not in S[s] for s in subs):
                    continue
                s0 = subs[0]
                p0 = j
                for p in s0:
                    p0 //= p
                xs = [x + (LL // p0) * v for x in S[s0][b] for v in range(p0)]
                for s in subs[1:]:
                    ps = j
                    for p in s:
                        ps //= p
                    ok = set(S[s][b])
                    xs = [x for x in xs if x % (LL // ps) in ok]
                # multiples of a new prime
                xs2 = []
                for x in xs:
                    mult = [p for p in set(T) if L % p and x % p == 0]
                    if mult:
                        found[f"{LL}:{x}"] = (LL, mult[0], 0, ("mult", mult[0]))
                    else:
                        xs2.append(x)
                if len(xs2) <= maxcand:
                    cand[b] = xs2
            if cand:
                cands[T] = (LL, cand)
                tasks.append((LL, Q, sorted(set(x for xs in cand.values() for x in xs))))
        print(f"level {level}: {len(tasks)} multipliers", flush=True)
        with Pool(workers) as pool:
            results = dict(pool.imap_unordered(work, tasks))
        for T, (LL, cand) in sorted(cands.items()):
            hits = results[LL]
            S[T] = {}
            line = []
            for b, xs in cand.items():
                left = [x for x in xs if x not in hits]
                for x in xs:
                    if x in hits:
                        found[f"{LL}:{x}"] = (LL,) + hits[x]
                S[T][b] = left
                if not left and b not in closed:
                    closed[b] = T
                line.append(f"{b}:{len(left)}/{len(xs)}")
            print(f"  {T}: " + "  ".join(line), flush=True)
        print(f"closed after level {level}: {closed}", flush=True)
        with open(f"notes/tree-{L}.json", "w") as f:
            json.dump({"L": L, "closed": {str(b): list(T) for b, T in closed.items()},
                       "S": {",".join(map(str, T)): {str(b): xs for b, xs in v.items()} for T, v in S.items()},
                       "found": found}, f)


if __name__ == "__main__":
    main()
