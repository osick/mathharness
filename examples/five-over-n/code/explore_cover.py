"""Exploration: which residue classes mod L = 278460 do the two linear families cover?

Family II(a, e1, e2, variant): x = (n + a)/5, e1 | x, e2 | x and
    variant 'ee':  a | e1 + e2
    variant 'en':  a | e1 + n*e2
Family I(w, e1, e2): x = n*w, e1 | w, e2 | w, (5w - 1) | e1 + n*e2.

A family "covers the class r mod L" when its conditions hold for every n = r (mod L).
Exact integer arithmetic only.  Not part of the checked record.
"""
import sys
from math import gcd

L = int(sys.argv[1]) if len(sys.argv) > 1 else 278460


def divisors(m):
    ds = [d for d in range(1, int(m ** 0.5) + 1) if m % d == 0]
    return sorted(set(ds + [m // d for d in ds]))


def lcm(a, b):
    return a * b // gcd(a, b)


def families(L, amax=400, wmax=400):
    """All families whose modulus divides L, as (modulus, residues-set, description)."""
    out = []
    divL5 = [e for e in divisors(L // 5)]
    # Family II
    for a in range(1, amax + 1):
        if a % 5 == 0:
            continue
        for e1 in divL5:
            for e2 in divL5:
                if gcd(e1, e2) != 1:
                    continue
                l = lcm(e1, e2)
                # x = (n+a)/5 divisible by l  <=>  n = -a mod 5l
                m0 = 5 * l
                if L % m0:
                    continue
                if e1 <= e2 and (e1 + e2) % a == 0:
                    out.append((m0, {(-a) % m0}, ("II-ee", a, e1, e2)))
                # variant en: a | e1 + n e2  -> n*e2 = -e1 mod a
                g = gcd(a, e2)
                if e1 % g:
                    continue
                a1 = a // g
                if gcd(a1, e2 // g) != 1:
                    continue
                m = lcm(m0, a1)
                if L % m:
                    continue
                res = {r for r in range(m) if (r + a) % m0 == 0 and (e1 + r * e2) % a == 0}
                if res:
                    out.append((m, res, ("II-en", a, e1, e2)))
    # Family I
    for w in range(1, wmax + 1):
        q = 5 * w - 1
        for e1 in divisors(w):
            for e2 in divisors(w):
                if gcd(e1, e2) != 1:
                    continue
                g = gcd(q, e2)  # = 1 since gcd(5w-1, w) = 1
                if L % q:
                    continue
                res = {r for r in range(q) if (e1 + r * e2) % q == 0}
                if res:
                    out.append((q, res, ("I", w, e1, e2)))
    return out


def main():
    fams = families(L)
    fams.sort(key=lambda f: (f[0], f[2]))
    covered = bytearray(L)
    used = []
    for m, res, desc in fams:
        new = 0
        for r in res:
            for n in range(r, L, m):
                if not covered[n]:
                    covered[n] = 1
                    new += 1
        if new:
            used.append((m, sorted(res), desc, new))
    unc = [r for r in range(L) if not covered[r]]
    unc_coprime = [r for r in unc if gcd(r, L) == 1]
    print("L =", L, "families tried:", len(fams), "families used:", len(used))
    print("uncovered classes:", len(unc), "of", L)
    print("uncovered coprime classes:", len(unc_coprime), unc_coprime[:60])
    print("uncovered non-coprime (first 40):", [r for r in unc if gcd(r, L) != 1][:40])
    if "-v" in sys.argv:
        for u in used:
            print(u)


main()
