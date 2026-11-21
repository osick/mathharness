"""Exploration (not a checked computation): a faster and wider search for divisor-pair identities on a
residue class n = r (mod L), for use inside the residual class n = 1 (mod 278460).

Same family as code/explore_identities.py: a >= 1 with 5 | r + a, x = (n + a)/5, G = gcd(x0, L/5),
divisors d = c * n^i * (x/G)^j of n*x with c | G and i, j in {0, 1}; an identity is a pair d1, d2 with
a | d1 + d2 for every t in n = r + L t.

Two changes.
  (1) d1 + d2 is a polynomial of degree <= 2 in t, so a | d1(t) + d2(t) for all t  iff  it holds for
      t = 0, 1, 2 (Newton's forward differences).  Three evaluations instead of a of them: a can be large.
  (2) all_identities returns every a <= AMAX with an identity (not only the first), with the smallest
      modulus M | L on which the same a, d1, d2 work, so that a table can prefer small M.

Usage: python3 code/explore_identities2.py AMAX L r1 r2 ...     (all identities for these classes mod L)
"""
import sys
from math import gcd


def divisors(m):
    ds = []
    i = 1
    while i * i <= m:
        if m % i == 0:
            ds.append(i)
            if i != m // i:
                ds.append(m // i)
        i += 1
    return sorted(ds)


def identities_for_a(r, L, a):
    """All pairs (desc1, desc2) for this a on the class r mod L. desc = (c, i, j, G)."""
    assert (r + a) % 5 == 0 and L % 5 == 0
    x0 = (r + a) // 5
    step = L // 5
    G = gcd(x0, step)
    cands = {}
    for c in divisors(G):
        for i in (0, 1):
            for j in (0, 1):
                key = []
                for t in (0, 1, 2):
                    n = r + L * t
                    x = x0 + step * t
                    key.append((c * (n if i else 1) * ((x // G) if j else 1)) % a)
                key = tuple(key)
                cands.setdefault(key, []).append((c, i, j, G))
    out = []
    seen = set()
    for key, lst in cands.items():
        neg = tuple((-v) % a for v in key)
        if neg in cands and (neg, key) not in seen:
            seen.add((key, neg))
            out.append((lst[0], cands[neg][0]))
    return out


def describe(d):
    c, i, j, G = d
    s = f"{c}"
    if i:
        s += "*n"
    if j:
        s += f"*x/{G}"
    return s


def find_identity(r, L, amax):
    a = (-r) % 5
    if a == 0:
        return None
    while a <= amax:
        res = identities_for_a(r, L, a)
        if res:
            d1, d2 = res[0]
            return (a, d1, d2)
        a += 5
    return None


def all_identities(r, L, amax):
    out = []
    a = (-r) % 5
    if a == 0:
        return out
    while a <= amax:
        for d1, d2 in identities_for_a(r, L, a):
            out.append((a, d1, d2))
        a += 5
    return out


def smallest_modulus(r, L, a, d1, d2):
    """Smallest M | L (multiple of 5) such that the identity with the same a and the same polynomial
    divisors holds on the whole class r mod M.  The divisors are re-expressed for the class r mod M:
    d = c * n^i * (x/G)^j = (c/G^j) * n^i * x^j, so with G_M = gcd(x0, M/5) we need (c/G^j) * G_M^j to be
    an integer dividing G_M (then d divides n*x for every t)."""
    best = None
    for M in divisors(L):
        if M % 5:
            continue
        rM = r % M
        x0 = (rM + a) // 5
        if (rM + a) % 5:
            continue
        step = M // 5
        GM = gcd(x0, step)
        ok = True
        ds = []
        for (c, i, j, G) in (d1, d2):
            # coefficient of n^i x^j is c / G^j
            num = c * (GM if j else 1)
            den = G if j else 1
            if num % den:
                ok = False
                break
            cM = num // den
            if GM % cM:
                ok = False
                break
            ds.append((cM, i, j, GM))
        if not ok:
            continue
        good = True
        for t in (0, 1, 2):
            n = rM + M * t
            x = x0 + step * t
            tot = 0
            for (cM, i, j, GG) in ds:
                tot += cM * (n if i else 1) * ((x // GG) if j else 1)
            if tot % a:
                good = False
                break
        if good:
            best = (M, rM, ds)
            break
    return best


def main():
    amax = int(sys.argv[1])
    L = int(sys.argv[2])
    for rs in sys.argv[3:]:
        r = int(rs)
        ids = all_identities(r, L, amax)
        print(f"class {r} mod {L}: {len(ids)} identities with a <= {amax}")
        rows = []
        for a, d1, d2 in ids:
            sm = smallest_modulus(r, L, a, d1, d2)
            rows.append((sm[0], a, describe(d1), describe(d2), sm[1]))
        rows.sort()
        for M, a, s1, s2, rM in rows[:12]:
            print(f"    M = {M}, r = {rM}, a = {a}: d1 = {s1}, d2 = {s2}")


if __name__ == "__main__":
    main()
