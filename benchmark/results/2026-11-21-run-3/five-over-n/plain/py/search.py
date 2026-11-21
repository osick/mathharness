"""Search for identities proving 5/n = 1/x+1/y+1/z on residue classes.

Construction (Lean lemma `key`): a = 5x - n > 0, d1, d2 | n*x, a | d1+d2.
For a class n = M t + r:  x(t) = (M t + r + a)/5, G = gcd(x(0), M/5).
Candidate divisors of n*x that are polynomial in t:
   kind 0: e          kind 1: e*n        kind 2: x/e        kind 3: (x/e)*n      (e | G)
a | d1(t)+d2(t) for all t  <=>  true at t=0,1,2 (degree <= 2).

usage: search.py CHAIN AMAX OUT     e.g.  search.py 1,4,3,3,7,13,17 200 found.json
"""
import sys
import json
from math import gcd


def divisors(m):
    ds = [1]
    p = 2
    mm = m
    while p * p <= mm:
        if mm % p == 0:
            k = 0
            while mm % p == 0:
                mm //= p
                k += 1
            ds = [d * p**i for d in ds for i in range(k + 1)]
        p += 1
    if mm > 1:
        ds = [d * q for d in ds for q in (1, mm)]
    return sorted(ds)


def prime_factors(m):
    out = []
    p = 2
    while p * p <= m:
        while m % p == 0:
            out.append(p)
            m //= p
        p += 1
    if m > 1:
        out.append(m)
    return out


def cand_val(kind, e, n, x):
    if kind == 0:
        return e
    if kind == 1:
        return e * n
    if kind == 2:
        return x // e
    return (x // e) * n


def coeffs(vals):
    """Coefficients (c0, c1, c2) of the integer polynomial of degree <= 2 with p(j) = vals[j]."""
    p0, p1, p2 = vals
    c2 = (p2 - 2 * p1 + p0) // 2
    return (p0, p1 - p0 - c2, c2)


def cand_key(kind, e, ns, xs, a):
    """Coefficients mod a of the candidate divisor as a polynomial in t."""
    return tuple(c % a for c in coeffs([cand_val(kind, e, n, x) for n, x in zip(ns, xs)]))


def find_identity(r, M, amax=200):
    """Return (a, (k1,e1), (k2,e2)) valid for all n = r mod M, or None.

    Validity is required coefficientwise: a divides every coefficient of d1(t)+d2(t).
    """
    assert M % 5 == 0
    a0 = (-r) % 5
    if a0 == 0:
        a0 = 5
    ns = [r + j * M for j in range(3)]
    for a in range(a0, amax, 5):
        xs = [(n + a) // 5 for n in ns]
        G = gcd(xs[0], M // 5)
        table = {}
        cands = []
        for e in divisors(G):
            for kind in range(4):
                k = cand_key(kind, e, ns, xs, a)
                cands.append((kind, e, k))
                table.setdefault(k, (kind, e))
        for kind, e, k in cands:
            neg = tuple((-v) % a for v in k)
            if neg in table:
                return (a, (kind, e), table[neg])
    return None


def check(r, M, ident):
    a, (k1, e1), (k2, e2) = ident
    if M % 5 or (r + a) % 5:
        return False
    if (M // 5) % e1 or (M // 5) % e2:
        return False
    ns = [r + j * M for j in range(3)]
    xs = [(n + a) // 5 for n in ns]
    if any(x % e1 or x % e2 for x in xs):
        return False
    k1v = cand_key(k1, e1, ns, xs, a)
    k2v = cand_key(k2, e2, ns, xs, a)
    return all((u + v) % a == 0 for u, v in zip(k1v, k2v))


def minimize(r, M, ident):
    """Shrink the modulus M (keeping 5 | M) while the same identity stays valid."""
    changed = True
    while changed:
        changed = False
        for p in sorted(set(prime_factors(M)), reverse=True):
            M2 = M // p
            if check(r % M2, M2, ident):
                M = M2
                r = r % M2
                changed = True
                break
    return r, M


def main():
    chain = [int(s) for s in sys.argv[1].split(",")]
    amax = int(sys.argv[2])
    out = sys.argv[3]
    L = 5
    todo = [1, 2, 3, 4]
    found = {}
    for step in chain:
        newL = L * step
        nxt = []
        for r0 in todo:
            for j in range(step):
                r = r0 + j * L
                if gcd(r, newL) != 1:
                    continue
                hit = None
                for (M2, r2) in ():
                    pass
                ident = find_identity(r, newL, amax)
                if ident is None:
                    nxt.append(r)
                else:
                    r2, M2 = minimize(r, newL, ident)
                    found.setdefault((M2, r2), ident)
        L = newL
        todo = nxt
        print("L=%d: uncovered coprime classes %d; theorems so far %d; first: %s"
              % (L, len(todo), len(found), todo[:12]), flush=True)
    data = dict(L=L, todo=todo,
                found=[[M, r, a, k1, e1, k2, e2]
                       for (M, r), (a, (k1, e1), (k2, e2)) in sorted(found.items())])
    with open(out, "w") as f:
        json.dump(data, f)


if __name__ == "__main__":
    main()
