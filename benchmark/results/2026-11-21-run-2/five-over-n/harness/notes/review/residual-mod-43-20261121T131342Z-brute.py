"""Referee refutation attempt for residual-mod-43, independent of the table of the proof.

For the smallest members n = 1 + 278460 j (j = 1..J) of the class whose residue modulo 43 is allowed,
search directly for positive x <= y <= z with 5/n = 1/x + 1/y + 1/z:

  for x = floor(n/5)+1, ... : 5/n - 1/x = p/q in lowest terms; 1/y + 1/z = p/q  iff
  (p y - q)(p z - q) = q^2, i.e. iff q^2 has a divisor d <= q with d = -q (mod p) and q^2/d = -q (mod p).

An n for which the bounded search finds nothing is reported; it is a candidate counterexample only, not
a counterexample (the search over x is cut off).
"""
import sys
from fractions import Fraction
from math import gcd, isqrt

M = 278460
P = 43
EXCLUDED = {1, 2, 5, 10, 13, 20, 22, 26, 28}


def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors_of_square(f):
    divs = [1]
    for p, e in f.items():
        divs = [d * p ** i for d in divs for i in range(2 * e + 1)]
    return divs


def solve(n, span):
    fn = factor(n)
    x0 = n // 5 + 1
    for x in range(x0, min(x0 + span, 3 * n // 5 + 1)):
        p, q = 5 * x - n, n * x
        g = gcd(p, q)
        p //= g
        q //= g
        fq = dict(fn)
        for pr, e in factor(x).items():
            fq[pr] = fq.get(pr, 0) + e
        for pr, e in factor(g).items():
            fq[pr] -= e
            if fq[pr] == 0:
                del fq[pr]
        prod = 1
        for pr, e in fq.items():
            prod *= pr ** e
        assert prod == q
        q2 = q * q
        for d in divisors_of_square(fq):
            if d > q:
                continue
            if (d + q) % p == 0 and (q2 // d + q) % p == 0:
                y, z = (d + q) // p, (q2 // d + q) // p
                return x, y, z
    return None


def main():
    J = int(sys.argv[1]) if len(sys.argv) > 1 else 90
    span = int(sys.argv[2]) if len(sys.argv) > 2 else 400
    found = notfound = skipped = 0
    seen = set()
    for j in range(1, J + 1):
        n = 1 + M * j
        a = n % P
        if a in EXCLUDED:
            skipped += 1
            continue
        sol = solve(n, span)
        if sol is None:
            notfound += 1
            print('NOTHING FOUND within the cut-off for n = %d (residue %d mod 43)' % (n, a))
            continue
        x, y, z = sol
        assert min(x, y, z) > 0
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
        assert Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
        found += 1
        seen.add(a)
        if j <= 43:
            print('n = %d (a = %d): x = %d, y = %d, z = %d' % (n, a, x, y, z))
    print('members with a solution found by direct search:', found)
    print('members with nothing found within the cut-off:', notfound)
    print('excluded members skipped:', skipped)
    print('allowed residues seen:', len(seen), 'of', 43 - len(EXCLUDED))


if __name__ == '__main__':
    main()
