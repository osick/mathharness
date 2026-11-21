"""Enumerate congruence families for 5/n = 1/x+1/y+1/z and report coverage of residues mod L.

Family A(c,a,b): 5x = n+c, a|x, b|x, c | a+b      -> y = n(x/a)e, z = n(x/b)e, e=(a+b)/c
Family B(c,a,b): 5x = n+c, a|x, b|x, c | n*a+b    -> y = (x/a)e,  z = n(x/b)e, e=(na+b)/c

usage: python3 search.py L cmax
"""
import sys
from math import gcd


def lcm(a, b):
    return a * b // gcd(a, b)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def families(L, cmax=None):
    """list of (kind,c,a,b,M,r) with M | L.  Complete for moduli dividing L (cmax ignored)."""
    D = divisors(L // 5)
    DL = [c for c in divisors(L) if c % 5]
    out = []
    for a in D:
        for b in D:
            l = lcm(a, b)
            if L % (5 * l):
                continue
            if a <= b:
                s = a + b
                cs = set()
                i = 1
                while i * i <= s:
                    if s % i == 0:
                        cs.add(i)
                        cs.add(s // i)
                    i += 1
                for c in cs:
                    if c % 5:
                        out.append(('A', c, a, b, 5 * l, (-c) % (5 * l)))
            for c in DL:
                M = lcm(5 * l, c)
                if L % M:
                    continue
                for r in range((-c) % (5 * l), M, 5 * l):
                    if (r * a + b) % c == 0:
                        out.append(('B', c, a, b, M, r))
    return out


def cover(L, fams):
    cov = bytearray(L)
    for f in fams:
        M, r = f[4], f[5]
        cov[r::M] = b'\x01' * len(range(r, L, M))
    return cov


if __name__ == '__main__':
    L = int(sys.argv[1])
    fams = families(L)
    print(len(fams), 'families')
    cov = cover(L, fams)
    cop = [i for i in range(L) if gcd(i, L) == 1]
    unc = [i for i in cop if not cov[i]]
    print('coprime classes', len(cop), 'uncovered', len(unc), unc[:50])
