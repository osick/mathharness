"""Exploration (not a checked computation): which residue classes of n are covered by
polynomial identities for 5/n = 1/x + 1/y + 1/z of the divisor-pair form?

Divisor-pair form: pick a >= 1 with 5 | n + a, put x = (n + a)/5.  Then 5/n = 1/x + a/(n x), and
a/(n x) = 1/y + 1/z as soon as d1, d2 are positive divisors of n*x with a | d1 + d2:
    y = (n x / d1) * (d1 + d2)/a,   z = (n x / d2) * (d1 + d2)/a.

For n = r + L t (t >= 0) the divisors of n*x that exist for every t are
    c * n^i * (x/G)^j   with  G = gcd(x0, L/5) the forced divisor of x,  c | G,  i, j in {0, 1}.
We look, for each class r mod L, for a and (d1, d2) of this shape whose sum is divisible by a
for every t (checked on a full period t = 0..a-1).

Usage: python3 code/explore_identities.py L AMAX [verbose]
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


def find_identity(r, L, amax):
    """Return (a, description) of an identity valid for all n = r + L t, or None."""
    a0 = (-r) % 5
    if a0 == 0:
        return (0, "n = 5k: 1/(2k) + 1/(3k) + 1/(6k)")
    assert L % 5 == 0
    a = a0
    while a <= amax:
        x0 = (r + a) // 5
        G = gcd(x0, L // 5)            # every divisor of G divides x for all t
        # period of everything mod a in t: a / gcd(a, L/(5G)) at most a
        ts = range(a)
        cands = {}
        for c in divisors(G):
            for i in (0, 1):
                for j in (0, 1):
                    vec = []
                    for t in ts:
                        n = r + L * t
                        x = x0 + (L // 5) * t
                        v = c * (n if i else 1) * ((x // G) if j else 1)
                        vec.append(v % a)
                    key = tuple(vec)
                    desc = f"{c}" + ("*n" if i else "") + (f"*x/{G}" if j else "")
                    if key not in cands:
                        cands[key] = desc
        for key, s1 in cands.items():
            neg = tuple((-v) % a for v in key)
            if neg in cands:
                return (a, f"a={a}, x=(n+{a})/5, d1={s1}, d2={cands[neg]}")
        a += 5
    return None


def main():
    L = int(sys.argv[1])
    amax = int(sys.argv[2])
    verbose = len(sys.argv) > 3
    uncovered = []
    used = {}
    for r in range(L):
        if gcd(r, L) != 1:
            continue
        res = find_identity(r, L, amax)
        if res is None:
            uncovered.append(r)
        else:
            used[res[0]] = used.get(res[0], 0) + 1
            if verbose:
                print(r, res[1])
    phi = sum(1 for r in range(L) if gcd(r, L) == 1)
    print(f"L = {L}, phi(L) = {phi}, amax = {amax}")
    print(f"coprime classes without an identity: {len(uncovered)}")
    print(f"values of a used (first hit): {sorted(used.items())}")
    if len(uncovered) <= 200:
        print("uncovered:", uncovered)


if __name__ == "__main__":
    main()
