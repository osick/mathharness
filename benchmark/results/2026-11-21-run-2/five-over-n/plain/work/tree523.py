"""Session 3.  The tree of {5,23}-adic balls above (n = 1 mod 5, n = s mod 23, n = 1 elsewhere).

A family class c mod M (M <= Mmax) is relevant if c = 1 modulo the part M' of M prime to 5*23, c = 1 mod 5
(when 5 | M) and c = s mod 23 (when 23 | M).  It then contains every n with
    n = c mod 5^a,  n = c mod 23^b,  n = 1 mod M'          (5^a 23^b = the {5,23}-part of M),
i.e. it covers the ball (5^a, c mod 5^a; 23^b, c mod 23^b) of the all-ones branch.  b = 0 is allowed (23 does not
divide M): such a class does not look at n mod 23 at all.

Output: the balls, and for each a <= amax the residues r mod 5^a (r = 1 mod 5) such that the set
{n = r mod 5^a, n = s mod 23} is not inside one ball of 23-level b <= 1; then, for these, how many of the 23
lifts modulo 23^2 are covered by balls of 23-level 2.

usage: python3 tree523.py Mmax s [amax]
"""
import sys
from reach2 import enum_classes


def parts(M):
    s5 = 1
    while M % 5 == 0:
        M //= 5
        s5 *= 5
    s23 = 1
    while M % 23 == 0:
        M //= 23
        s23 *= 23
    return s5, s23, M


if __name__ == '__main__':
    Mmax, s = int(sys.argv[1]), int(sys.argv[2])
    amax = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    res = []

    def rec(c, M, fam, params):
        s5, s23, m = parts(M)
        c %= M
        if (c - 1) % m:
            return
        if s5 > 1 and c % 5 != 1:
            return
        if s23 > 1 and c % 23 != s:
            return
        if s5 * s23 == 1 or c == 1:
            return
        res.append((s23, s5, c % s5, c % s23, m, M, fam, params))

    enum_classes(Mmax, lambda M: True, rec, lambda M: parts(M)[2])
    res.sort()
    print('s = %d, moduli <= %d: %d relevant classes' % (s, Mmax, len(res)))
    best = {}
    for r in res:
        key = r[:4]
        if key not in best or r[4] < best[key][4]:
            best[key] = r
    print('%d distinct balls (23-part, 5-part, c mod 5-part, c mod 23-part : smallest cofactor, M, family, params)'
          % len(best))
    for key in sorted(best):
        r = best[key]
        print('  ', key, ':', r[4], r[5], r[6], r[7])
    b0 = sorted(set((k[1], k[2]) for k in best if k[0] == 1))
    b1 = sorted(set((k[1], k[2]) for k in best if k[0] == 23))
    b2 = sorted(set((k[1], k[2], k[3]) for k in best if k[0] == 529))
    for a in range(1, amax + 1):
        q = 5 ** a
        unc = [x for x in range(1, q, 5)
               if not any(q % b == 0 and x % b == cb for b, cb in b0 + b1)]
        print('a = %d: %d of %d residues mod 5^%d uncovered by balls of 23-level <= 1: %s'
              % (a, len(unc), q // 5, a, unc[:80]))
        if a <= 3:
            for x in unc:
                lifts = sorted(set(c23 for b, cb, c23 in b2 if q % b == 0 and x % b == cb))
                print('      r = %d mod 5^%d: %d of 23 lifts mod 529 covered by balls of 23-level 2: %s'
                      % (x, a, len(lifts), lifts))
