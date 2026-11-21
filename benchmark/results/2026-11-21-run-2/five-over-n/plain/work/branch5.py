"""Session 3.  The 5-adic / 23-adic tree above a residue s mod 23 (with n = 1 mod 5, n = 1 elsewhere).

Enumerates every family class with modulus M <= Mmax, 23 | M, that is {5,23}-anchored (c = 1 modulo the
part of M prime to 5*23), with c = s mod 23 and c = 1 mod 5.  Each such class covers the "ball"
    { n : n = c mod 5^a, n = c mod 23^b, n = 1 elsewhere },   5^a * 23^b = the {5,23}-part of M.
Prints, for 23-level b = 1, the residues mod 5^a (a = 1..amax) that are in no ball, and the balls found
at level b = 2.

usage: python3 branch5.py Mmax s [amax]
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
    amax = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    res = []

    def want(M):
        return M % 23 == 0

    def cof(M):
        return parts(M)[2]

    def rec(c, M, fam, params):
        s5, s23, m = parts(M)
        c %= M
        if (c - 1) % m or c % 23 != s:
            return
        if s5 > 1 and c % 5 != 1:
            return
        res.append((s23, s5, c % s5, c % s23, M, m, fam, params))

    enum_classes(Mmax, want, rec, cof)
    res.sort()
    print('residue %d mod 23, moduli <= %d: %d anchored classes' % (s, Mmax, len(res)))
    lvl1 = [r for r in res if r[0] == 23]
    balls = sorted(set((r[1], r[2]) for r in lvl1))
    print('23-level 1: %d classes, %d distinct 5-adic balls (5^a, residue): %s' % (len(lvl1), len(balls), balls))
    for r in lvl1:
        print('   M = %d = 5-part %d * 23 * cofactor %d, c mod 5-part = %d, %s %s'
              % (r[4], r[1], r[5], r[2], r[6], r[7]))
    for a in range(1, amax + 1):
        q = 5 ** a
        unc = [x for x in range(1, q, 5) if not any(q % b == 0 and x % b == cb for b, cb in balls)]
        print('a = %d: %d of %d residues mod 5^%d (= 1 mod 5) uncovered at 23-level 1: %s'
              % (a, len(unc), q // 5, a, unc[:60]))
    lvl2 = [r for r in res if r[0] == 529]
    print('23-level 2: %d classes; (5-part, c mod 5-part, c mod 529, M, cofactor, family):' % len(lvl2))
    for r in lvl2:
        print('  ', (r[1], r[2], r[3], r[4], r[5], r[6]))
