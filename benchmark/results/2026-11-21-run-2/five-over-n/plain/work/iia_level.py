"""Session 3.  COMPLETE list of the classes of families IIa and Ia that are {5}-anchored of level P = 5^v.

IIa: Y, Z, h, k >= 1, Y + Z = h*k, class -k mod 5YZ.     Ia: the same data, class -1/k mod 5YZ (gcd(k, 5YZ) = 1).
Anchored of level P: 5YZ = P*M', 5 does not divide M', k = a*M' - 1 (both families: k = -1 mod M').
Proof of Statement 9 (b), which does not need 5 not dividing P up to this point: with Y <= Z,
    M' * (5*Y*h*a - P) = 5*Y*(Y + h),   and  a*M' >= 2  gives  k >= a*M'/2,  hence  Y*h*a <= 4P/5.
So the search over (Y, h, a) with P/5 < Y*h*a <= 4P/5 is exhaustive (the class is symmetric in Y, Z).
The loop below runs to Y*h*a <= P and does not assume Y <= Z.

usage: python3 iia_level.py v          (P = 5^v)
"""
import sys
from math import gcd

if __name__ == '__main__':
    v = int(sys.argv[1])
    P = 5 ** v
    found = {}
    for Y in range(1, P + 1):
        for h in range(1, P // Y + 1):
            for a in range(1, P // (Y * h) + 1):
                D = 5 * Y * h * a - P
                if D < 1 or (5 * Y * (Y + h)) % D:
                    continue
                Mp = 5 * Y * (Y + h) // D
                if Mp % 5 == 0:
                    continue
                k = a * Mp - 1
                Z = h * k - Y
                if k < 1 or Z < 1:
                    continue
                assert 5 * Y * Z == P * Mp and Y + Z == h * k
                M = P * Mp
                c = (-k) % M
                assert (c - 1) % Mp == 0
                if c != 1:
                    found.setdefault(c % P, set()).add(('IIa', Mp, min(Y, Z), max(Y, Z), h, k))
                if gcd(k, M) == 1:
                    c = (-pow(k, -1, M)) % M
                    assert (c - 1) % Mp == 0
                    if c != 1:
                        found.setdefault(c % P, set()).add(('Ia', Mp, min(Y, Z), max(Y, Z), h, k))
    ones = sorted(c for c in found if c % 5 == 1)
    print('families IIa, Ia, level P = %d (complete): %d classes, %d residues mod P reached; of the %d residues '
          '= 1 mod 5: %d reached'
          % (P, sum(len(s) for s in found.values()), len(found), P // 5, len(ones)))
    for c in ones:
        rs = sorted(found[c], key=lambda r: r[1])
        print('  c = %d mod %d (= %d mod 25): %d classes, e.g. (family, M\', Y, Z, h, k) = %s'
              % (c, P, c % 25, len(rs), rs[:2]))
