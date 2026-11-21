"""Check the observation: above every uncovered class u mod L0, the subclass that is 1 mod p is
again uncovered mod L0*p.  Also print the bad residues mod p above each u.

usage: python3 check_one.py L0 p1 p2 ...
"""
import sys
from math import gcd
from gen import families, coverage
from extend import run

if __name__ == '__main__':
    L0 = int(sys.argv[1])
    cov = coverage(L0, families(L0))
    U0 = [i for i in range(1, L0, 5) if not cov[i] and gcd(i, L0) == 1]
    for p in [int(a) for a in sys.argv[2:]]:
        _, n, ph, share, left = run((L0, U0, p))
        bad = {u: sorted(t % p for t in left if t % L0 == u) for u in U0}
        ok = all(1 in bad[u] for u in U0)
        same = len(set(map(tuple, bad.values()))) == 1
        print(p, 'uncovered', n, '| 1 always bad:', ok, '| same bad set above every class:', same,
              '| sizes', [len(b) for b in bad.values()], '| above class 1:', bad[1], flush=True)
