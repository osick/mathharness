"""Compare many moduli L <= LMAX: uncovered share of coprime classes under identities A/B."""
import sys, itertools
from math import gcd
from search2 import stage, phi
LMAX = int(sys.argv[1])
res = []
for a in range(2, 7):
    for b in range(1, 4):
        for k in range(0, 6):
            for ps in itertools.combinations([7, 11, 13, 17, 19, 23, 29, 31], k):
                if 7 not in ps:
                    continue
                mults = [2] * a + [3] * b + list(ps)
                L = 5
                for m in mults:
                    L *= m
                if L > LMAX or L < LMAX // 5:
                    continue
                L = 5
                chosen = []
                U = stage(L, [1, 2, 3, 4], chosen)
                for m in mults:
                    U = [t + L * j for t in U for j in range(m) if gcd(t + L * j, L * m) == 1]
                    L *= m
                    U = stage(L, U, chosen)
                res.append((len(U) / phi(L), L, mults, len(chosen)))
                print(f"{len(U)/phi(L):.6%} L={L} {mults} thms={len(chosen)}", flush=True)
