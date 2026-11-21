"""Session 3.  Numerical check of Statement 11 (specialisation of an anchored class at n = 1).

For every family class c mod M with M <= Mmax whose S-part P is > 1 and which is S-anchored
(c = 1 modulo M' = M / P), evaluate the parameters of the identity at n = 1 (rational numbers) and check
  * all parameters and x, y, z are positive,
  * 1/x + 1/y + 1/z = 5,
  * the denominators: P*x, P*y, P*z integers for IIa, Ia, IIc (and y an integer for IIc);
    P^2 for IIb, Ib, Id;  P^3 for Ic,
  * the determinations used in the finiteness proof (k = 5x - 1 resp. 5z - 1, c0 = 5x - 1, the
    divisibilities 5YZ | P(1+k) etc.).
Also counts how many distinct triples (x, y, z) occur and the largest number of classes with the same
(family, triple).

usage: python3 spec1.py Mmax p1 p2 ...
"""
import sys
from fractions import Fraction as F
from collections import Counter
from reach2 import enum_classes


def triple(fam, pr):
    """parameters at n = 1; returns (x, y, z, list of all parameters, checks)"""
    if fam == 'IIa':
        Y, Z, h, k = pr
        w = F(1 + k, 5 * Y * Z)
        ok = (Y + Z == h * k) and (1 + k == 5 * w * Y * Z)
        return w * Y * Z, w * h * Y, w * h * Z, [w], ok, k
    if fam == 'IIb':
        w, Y, k = pr
        h = F(1 + k + 5 * w * Y * Y, 5 * w * Y * k)
        Z = h * k - Y
        ok = (1 + k == 5 * w * Y * Z)
        return w * Y * Z, w * h * Y, w * h * Z, [h, Z], ok, k
    if fam == 'IIc':
        w, Y, h = pr
        M = 5 * w * Y * h - 1
        k = F(1 + 5 * w * Y * Y, M)
        Z = h * k - Y
        ok = (1 + k == 5 * w * Y * Z)
        return w * Y * Z, w * h * Y, w * h * Z, [k, Z], ok, k
    if fam == 'Ia':
        X, Y, h, k = pr
        w = F(k + 1, 5 * X * Y)
        ok = (X + Y == h * k) and (k + 1 == 5 * w * X * Y)
        return w * h * X, w * h * Y, w * X * Y, [w], ok, k
    if fam == 'Ib':
        w, X, d = pr
        k = F(1 + 5 * w * X * X, d)
        h = F(1 + d, 5 * w * X)
        Y = h * k - X
        ok = (k + 1 == 5 * w * X * Y) and k.denominator == 1
        return w * h * X, w * h * Y, w * X * Y, [h, Y], ok, k
    if fam == 'Ic':
        w, h, c0, X0 = pr
        X = F(1 + c0, 5 * w * h)
        k = (1 + 5 * w * X * X) / c0
        Y = h * k - X
        ok = (k + 1 == 5 * w * X * Y)
        return w * h * X, w * h * Y, w * X * Y, [X, k, Y], ok, k
    if fam == 'Id':
        X, h, c0, w0 = pr
        w = F(1 + c0, 5 * X * h)
        k = (1 + 5 * w * X * X) / c0
        Y = h * k - X
        ok = (k + 1 == 5 * w * X * Y)
        return w * h * X, w * h * Y, w * X * Y, [w, k, Y], ok, k
    raise ValueError(fam)


POW = {'IIa': 1, 'Ia': 1, 'IIc': 1, 'IIb': 2, 'Ib': 2, 'Id': 2, 'Ic': 3}

if __name__ == '__main__':
    Mmax = int(sys.argv[1])
    S = [int(x) for x in sys.argv[2:]]

    def spart(M):
        s = 1
        for p in S:
            while M % p == 0:
                M //= p
                s *= p
        return s

    stats = Counter()
    bad = []
    seen = Counter()
    maxpow = Counter()

    def rec(c, M, fam, pr):
        P = spart(M)
        m = M // P
        c %= M
        if (c - 1) % m:
            return
        if c == 1:
            bad.append(('class contains 1', fam, pr, M))
            return
        x, y, z, others, ok, k = triple(fam, pr)
        stats[fam] += 1
        if not ok:
            bad.append(('equations', fam, pr, M))
        if min([x, y, z] + others) <= 0:
            bad.append(('positivity', fam, pr, M))
        x, y, z = F(x), F(y), F(z)
        if 1 / x + 1 / y + 1 / z != 5:
            bad.append(('sum', fam, pr, M))
        T = P ** POW[fam]
        if any((T * v).denominator != 1 for v in (x, y, z)):
            bad.append(('denominator', fam, pr, M, x, y, z))
        if fam == 'IIc' and y.denominator != 1:
            bad.append(('IIc y', fam, pr, M))
        # the determinations used in the finiteness proof
        if fam in ('IIa', 'IIb', 'IIc') and k != 5 * x - 1:
            bad.append(('k = 5x-1', fam, pr, M))
        if fam in ('Ia', 'Ib', 'Ic', 'Id') and k != 5 * z - 1:
            bad.append(('k = 5z-1', fam, pr, M))
        if fam == 'IIa' and (P * (1 + pr[3])) % (5 * pr[0] * pr[1]):
            bad.append(('div', fam, pr, M))
        if fam == 'IIb' and (P * (1 + pr[2])) % (5 * pr[0] * pr[1]):
            bad.append(('div', fam, pr, M))
        if fam == 'Ia' and (P * (1 + pr[3])) % (5 * pr[0] * pr[1]):
            bad.append(('div', fam, pr, M))
        if fam == 'Ib' and (P * (1 + k)) % (5 * pr[0] * pr[1]):
            bad.append(('div', fam, pr, M))
        if fam in ('Ic', 'Id') and (pr[2] != 5 * x - 1 or (P * (1 + pr[2])) % (5 * pr[0] * pr[1])):
            bad.append(('c0', fam, pr, M))
        # smallest power of P clearing the denominators
        e = 0
        while any((P ** e * v).denominator != 1 for v in (x, y, z)):
            e += 1
        maxpow[fam] = max(maxpow[fam], e)
        seen[(fam, P, tuple(sorted((x, y, z))))] += 1

    enum_classes(Mmax, lambda M: spart(M) > 1, rec, lambda M: M // spart(M))
    print('S = %s, moduli <= %d' % (S, Mmax))
    print('anchored classes per family:', dict(stats), 'total', sum(stats.values()))
    print('largest power of P needed in the denominators, per family:', dict(maxpow))
    print('distinct (family, P, triple):', len(seen), ' largest multiplicity:', max(seen.values()) if seen else 0)
    print('VIOLATIONS: %d' % len(bad))
    for b in bad[:20]:
        print('  ', b)
