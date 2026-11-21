"""Session 2.  Classes anchored at a SET S of primes, compatible with a target class a mod N.

For a family class (c mod M) write M = M_S * M' with M_S the S-part.  The class is S-anchored if
c = 1 mod M'.  Only S-anchored classes can meet the set
    { n : n = a mod N, n = 1 mod every prime power coprime to S }      (N has only primes of S ... or more;
                                                                       only the S-part of N is used)
This script lists all S-anchored family classes with M <= Mmax and c = a mod gcd(M_S, N).

usage: python3 reach2.py Mmax a N p1 p2 ...     (S = {p1, p2, ...})
"""
import sys
from math import gcd, isqrt
from reach import small_divisors


def enum_classes(Mmax, want, rec, cof):
    """call rec(c, M, fam, params) for every family class with modulus M <= Mmax and want(M).
    cof(M) = the cofactor M' (used only to shortcut Ib)."""
    N = Mmax // 5
    for Y in range(1, isqrt(N) + 1):
        for Z in range(Y, N // Y + 1):
            M = 5 * Y * Z
            if not want(M):
                continue
            for k in small_divisors(Y + Z):
                rec(-k, M, 'IIa', (Y, Z, (Y + Z) // k, k))
                if gcd(k, M) == 1:
                    rec(-pow(k, -1, M), M, 'Ia', (Y, Z, (Y + Z) // k, k))
    for w in range(1, N + 1):
        for Y in range(1, N // w + 1):
            for k in range(1, N // (w * Y) + 1):
                M = 5 * w * Y * k
                if want(M):
                    rec(-k - 5 * w * Y * Y, M, 'IIb', (w, Y, k))
                if want(M - 1):
                    rec(-5 * w * Y * Y, M - 1, 'IIc', (w, Y, k))
    for w in range(1, N + 1):
        for X in range(1, N // w + 1):
            M = 5 * w * X
            if not want(M):
                continue
            m = cof(M)
            N1 = 1 + 5 * w * X * X
            if m <= 2:
                for d in small_divisors(N1):
                    rec(-d, M, 'Ib', (w, X, d))
                continue
            a = 1
            while (a * m - 1) ** 2 <= N1:
                d = a * m - 1
                if d > 0 and N1 % d == 0:
                    rec(-d, M, 'Ib', (w, X, d))
                    if d * d != N1:
                        rec(-(N1 // d), M, 'Ib', (w, X, N1 // d))
                a += 1
    for w in range(1, N + 1):
        for c0 in range(1, N // w + 1):
            hs = [h for h in range(1, N // (w * c0) + 1) if want(5 * w * c0 * h)]
            if not hs:
                continue
            for X0 in range(1, c0 + 1):
                if (1 + 5 * w * X0 * X0) % c0 == 0:
                    for h in hs:
                        rec(5 * w * h * X0 - c0, 5 * w * h * c0, 'Ic', (w, h, c0, X0))
    for X in range(1, N + 1):
        for c0 in range(1, N // X + 1):
            if gcd(5 * X * X, c0) != 1:
                continue
            w0 = (-pow(5 * X * X, -1, c0)) % c0 if c0 > 1 else 1
            if w0 == 0:
                w0 = c0
            for h in range(1, N // (X * c0) + 1):
                if want(5 * X * c0 * h):
                    rec(5 * w0 * X * h - c0, 5 * X * h * c0, 'Id', (X, h, c0, w0))


if __name__ == '__main__':
    Mmax, a, N = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    S = [int(x) for x in sys.argv[4:]]

    def spart(M):
        s = 1
        for p in S:
            while M % p == 0:
                M //= p
                s *= p
        return s

    NS = spart(N)
    # a class with M_S | N_S... must still not contain the point "1": it needs M_S not dividing the part of
    # N_S on which a = 1.  We simply test compatibility with a.
    def want(M):
        s = spart(M)
        return s > 1 and (s == 5) is False

    def cof(M):
        return M // spart(M)

    res = []

    def rec(c, M, fam, params):
        s = spart(M)
        m = M // s
        c %= M
        if (c - 1) % m:
            return
        if (c - a) % gcd(s, NS):
            return
        res.append((s // gcd(s, NS), M, c, s, m, fam, params))

    enum_classes(Mmax, want, rec, cof)
    res.sort()
    full = [r for r in res if r[0] == 1]
    print('target %d mod %d, S = %s, S-part of N = %d, moduli <= %d' % (a, N, S, NS, Mmax))
    print('%d S-anchored compatible classes; %d of them with M_S | N_S (these cover the whole all-ones branch):'
          % (len(res), len(full)))
    for r in full[:40]:
        print('   M = %d = %d * %d, c = %d, family %s %s' % (r[1], r[3], r[4], r[2], r[5], r[6]))
    print('others (index = extra S-power needed, M, c, M_S, cofactor, family):')
    for r in res[len(full):len(full) + 40]:
        print('  ', r[:6])
