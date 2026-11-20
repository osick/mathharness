"""Exploration: which residue classes n = r (mod M) does the two-divisor construction solve?

Construction.  Let 5 | n + a, x = (n + a)/5 = e*w.  If d1, d2 divide n*x and a | d1 + d2, then with
s = (d1 + d2)/a:   5/n = 1/x + 1/((n x/d1) s) + 1/((n x/d2) s).
We take d1 = u1*m1, d2 = u2*m2 with u1, u2 | e and (m1, m2) one of (1,1), (1,w), (1,n), (1,wn), (w,n).
For fixed (a, e, w mod a) the condition a | d1 + d2 depends only on w mod a, so it gives a class of
n = 5 e w - a modulo M = 5 e a.

Usage: python3 code/search.py L [amax]
Prints how many classes mod L are covered by classes whose modulus divides L, and the uncovered ones.
"""
import sys
from math import gcd

MONO = [(0, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (0, 0, 1, 1), (1, 0, 0, 1)]  # (al1, ep1, al2, ep2)


def divisors(m):
    return [d for d in range(1, m + 1) if m % d == 0]


def classes(L, amax):
    """Yield (M, r, a, e, u1, al1, ep1, u2, al2, ep2) with M | L."""
    if L % 5:
        return
    Q = L // 5
    for a in divisors(Q):
        if a > amax or a % 5 == 0:
            continue
        for e in divisors(Q // a):
            M = 5 * e * a
            de = divisors(e)
            pairs = [(u1, u2) for u1 in de for u2 in de if gcd(u1, u2) == 1]
            for w0 in range(a):
                n0 = (5 * e * w0 - a) % a  # n mod a
                for (u1, u2) in pairs:
                    for (al1, ep1, al2, ep2) in MONO:
                        d1 = u1 * (w0 if al1 else 1) * (n0 if ep1 else 1)
                        d2 = u2 * (w0 if al2 else 1) * (n0 if ep2 else 1)
                        if (d1 + d2) % a == 0:
                            yield (M, (5 * e * w0 - a) % M, a, e, u1, al1, ep1, u2, al2, ep2)


def main():
    L = int(sys.argv[1])
    amax = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9
    best = {}
    for c in classes(L, amax):
        key = (c[0], c[1])
        if key not in best:
            best[key] = c
    cov = bytearray(L)
    for (M, r) in sorted(best):
        for t in range(r, L, M):
            cov[t] = 1
    unc = [r for r in range(L) if not cov[r]]
    print("L =", L, " classes found:", len(best), " uncovered residues:", len(unc))
    print("uncovered coprime to L:", len([r for r in unc if gcd(r, L) == 1]))
    print("uncovered, not divisible by 5:", [r for r in unc if r % 5][:200])


if __name__ == "__main__":
    main()
