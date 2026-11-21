"""Session 2: which lifts mod p^2 of a level-1 residue s are 1-anchored (reach.py), moduli <= Mmax.

usage: python3 lifts.py p Mmax s1 s2 ...
"""
import sys
import reach

p, Mmax = int(sys.argv[1]), int(sys.argv[2])
found = reach.main(p, Mmax)
lvl1 = sorted(r for v, r in found if v == 1)
print('p = %d, moduli <= %d' % (p, Mmax))
print('level 1: not anchored (besides 0, 1):', [r for r in range(2, p) if r not in lvl1])
print('level 1: largest cofactor seen:', max(m for (v, r), lst in found.items() if v == 1 for m, f, par in lst),
      ' bound', Mmax // p)
for s in [int(a) for a in sys.argv[3:]]:
    lifts = sorted(r for v, r in found if v == 2 and r % p == s)
    print('residue %d: anchored at level 1: %s; lifts mod p^2 anchored at level 2: %d of %d: %s'
          % (s, s in lvl1, len(lifts), p, lifts))
    for r in lifts:
        print('    %d: cofactors %s' % (r, sorted(set(m for m, f, par in found[(2, r)]))[:8]))
print('level 2: number of anchored residues mod p^2:', len([1 for v, r in found if v == 2]),
      ' largest cofactor seen:', max((m for (v, r), lst in found.items() if v == 2 for m, f, par in lst), default=0),
      ' bound', Mmax // (p * p))
