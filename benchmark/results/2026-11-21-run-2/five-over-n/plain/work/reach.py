"""Session 2.  "1-reachable" residues at a prime p.

A family class (c mod M) of result.md Statement 4 is called 1-anchored at p if p | M and
c = 1 mod M', where M = p^v * M', p not dividing M'.  Such classes are the only ones that can cover
integers n with n = 1 mod (everything prime to p).  This script enumerates ALL family classes with
modulus M <= Mmax (M not restricted to divisors of some L) and lists the 1-anchored ones.

usage: python3 reach.py p Mmax
"""
import sys
from math import gcd, isqrt


def small_divisors(n):
    ds = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            ds.append(d)
            if d * d != n:
                ds.append(n // d)
    return ds


def main(p, Mmax):
    N = Mmax // 5
    found = {}   # (v, residue mod p^v) -> list of (M', family, params)

    def rec(c, M, fam, params):
        if M % p:
            return
        P = 1
        m = M
        while m % p == 0:
            m //= p
            P *= p
        c %= M
        if (c - 1) % m:
            return
        assert c % P != 1 % P, ('class contains 1', fam, params)
        v = 0
        t = P
        while t > 1:
            t //= p
            v += 1
        found.setdefault((v, c % P), []).append((m, fam, params))

    # IIa: Y + Z = h k, M = 5YZ, c = -k
    for Y in range(1, isqrt(N) + 1):
        for Z in range(Y, N // Y + 1):
            if (Y * Z) % p:
                continue
            M = 5 * Y * Z
            for k in small_divisors(Y + Z):
                rec(-k, M, 'IIa', (Y, Z, (Y + Z) // k, k))
    # IIb: M = 5wYk, c = -k - 5wY^2 ; IIc: M = 5wYh - 1, c = -5wY^2
    for w in range(1, N + 1):
        for Y in range(1, N // w + 1):
            for k in range(1, N // (w * Y) + 1):
                M = 5 * w * Y * k
                if M % p == 0:
                    rec(-k - 5 * w * Y * Y, M, 'IIb', (w, Y, k))
                if (M - 1) % p == 0:
                    rec(-5 * w * Y * Y, M - 1, 'IIc', (w, Y, k))
    # Ia: X + Y = h k, gcd(k, 5XY) = 1, M = 5XY, c = -1/k
    for X in range(1, isqrt(N) + 1):
        for Y in range(X, N // X + 1):
            if (X * Y) % p:
                continue
            M = 5 * X * Y
            for k in small_divisors(X + Y):
                if gcd(k, M) == 1:
                    rec(-pow(k, -1, M), M, 'Ia', (X, Y, (X + Y) // k, k))
    # Ib: d k = 1 + 5wX^2, M = 5wX, c = -d.  1-anchored forces d = k = -1 mod M'.
    for w in range(1, N + 1):
        for X in range(1, N // w + 1):
            M = 5 * w * X
            if M % p:
                continue
            m = M
            while m % p == 0:
                m //= p
            N1 = 1 + 5 * w * X * X
            a = 1
            while (a * m - 1) ** 2 <= N1:
                d = a * m - 1
                if d > 0 and N1 % d == 0:
                    rec(-d, M, 'Ib', (w, X, d))
                    if d * d != N1:
                        rec(-(N1 // d), M, 'Ib', (w, X, N1 // d))
                a += 1
            if m == 1 or m == 2:   # d = -1 mod m is no restriction worth the shortcut
                for d in small_divisors(N1):
                    rec(-d, M, 'Ib', (w, X, d))
    # Ic: c0 | 1 + 5 w X0^2, M = 5 w h c0, c = 5 w h X0 - c0
    for w in range(1, N + 1):
        for c0 in range(1, N // w + 1):
            hs = [h for h in range(1, N // (w * c0) + 1) if (w * c0 * h) % p == 0]
            if not hs:
                continue
            for X0 in range(1, c0 + 1):
                if (1 + 5 * w * X0 * X0) % c0 == 0:
                    for h in hs:
                        rec(5 * w * h * X0 - c0, 5 * w * h * c0, 'Ic', (w, h, c0, X0))
    # Id: c0 | 1 + 5 w0 X^2, M = 5 X h c0, c = 5 w0 X h - c0
    for X in range(1, N + 1):
        for c0 in range(1, N // X + 1):
            if gcd(5 * X * X, c0) != 1:
                continue
            w0 = (-pow(5 * X * X, -1, c0)) % c0 if c0 > 1 else 1
            if w0 == 0:
                w0 = c0
            for h in range(1, N // (X * c0) + 1):
                if (X * c0 * h) % p == 0:
                    rec(5 * w0 * X * h - c0, 5 * X * h * c0, 'Id', (X, h, c0, w0))
    return found


if __name__ == '__main__':
    p, Mmax = int(sys.argv[1]), int(sys.argv[2])
    found = main(p, Mmax)
    for v in sorted({v for v, _ in found}):
        res = sorted(r for vv, r in found if vv == v)
        print('p^v = %d^%d: %d anchored residues of %d: %s' % (p, v, len(res), p ** v, res if v == 1 else res[:40]))
        if v == 1:
            print('   NOT anchored (besides 0, 1):', [r for r in range(2, p) if r not in res])
    print('--- details for v = 1 (residue: list of M\' with family)')
    for (v, r) in sorted(found):
        if v != 1:
            continue
        items = sorted(set((m, f) for m, f, _ in found[(v, r)]))
        print(r, 'max M\' =', max(m for m, _ in items), items[:14], '...' if len(items) > 14 else '')
    mx = max((m, f, par, r) for (v, r), lst in found.items() if v == 1 for m, f, par in lst)
    print('largest M\' at v = 1:', mx)
