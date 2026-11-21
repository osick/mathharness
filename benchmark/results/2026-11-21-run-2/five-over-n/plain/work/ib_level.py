"""Session 3.  COMPLETE list of the classes of family Ib that are {5}-anchored of level P = 5^v.

Family Ib: w, X, d, k >= 1 with d*k = 1 + 5wX^2; class -d mod 5wX.
Anchored of level P: 5wX = P*M', 5 does not divide M', -d = 1 mod M'.
Statement 9 (c): M' <= 2P^2 + 2, d = a*M' - 1, k = b*M' - 1.  So the search
    M' in 1 .. 2P^2+2 (prime to 5),  X | (P/5)*M'  (then w = P*M'/(5X)),
    a >= 1 with (a*M' - 1)^2 <= 1 + P*M'*X and (a*M' - 1) | 1 + P*M'*X      (the smaller of d, k)
is exhaustive; both d and k = (1 + P M' X)/d give a class.

With a target (tau, T), T | P, only classes c = tau mod T are wanted; then c = 1 - a*M' or 1 - b*M' and
(a M')(b M') = a M' + b M' mod P, so a*M' = sigma or sigma/(sigma - 1) mod T with sigma = 1 - tau
(tau must be invertible mod T).  Without a target every a is tried.

usage: python3 ib_level.py v [tau T]          (P = 5^v)
"""
import sys
from math import isqrt
from multiprocessing import Pool


def work(args):
    lo, hi, P, tau, T = args
    out = []
    divs = [[] for _ in range(hi - lo)]
    for d in range(1, hi):
        for m in range(((lo + d - 1) // d) * d, hi, d):
            divs[m - lo].append(d)
    p5 = []
    q = 1
    while q <= P // 5:
        p5.append(q)
        q *= 5
    for Mp in range(max(lo, 1), hi):
        if Mp % 5 == 0:
            continue
        if T:
            inv = pow(Mp, -1, T)
            sigma = (1 - tau) % T
            alphas = {sigma, sigma * pow(sigma - 1, -1, T) % T}
            res = sorted(set(al * inv % T for al in alphas))
        for dd in divs[Mp - lo]:
            for f in p5:
                X = dd * f
                N1 = 1 + P * Mp * X
                amax = (isqrt(N1) + 1) // Mp + 1
                if T:
                    cand = [a for r in res for a in range(r if r else T, amax + 1, T)]
                else:
                    cand = range(1, amax + 1)
                for a in cand:
                    d = a * Mp - 1
                    if d <= 0 or d * d > N1 or N1 % d:
                        continue
                    for e in {d, N1 // d}:
                        c = (-e) % (P * Mp)
                        assert (c - 1) % Mp == 0
                        if c == 1:
                            continue
                        if T and c % T != tau:
                            continue
                        out.append((c % P, Mp, P * Mp // (5 * X), X, e))
    return out


if __name__ == '__main__':
    v = int(sys.argv[1])
    P = 5 ** v
    tau, T = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 0)
    B = 2 * P * P + 3
    n = 15
    step = B // (n * 4) + 1
    tasks = [(lo, min(lo + step, B), P, tau, T) for lo in range(1, B, step)]
    with Pool(n) as pool:
        res = [r for part in pool.map(work, tasks, chunksize=1) for r in part]
    res = sorted(set(res))
    print('family Ib, level P = %d, cofactors M\' <= %d (complete by Statement 9c)%s: %d classes'
          % (P, B - 1, ', target %d mod %d' % (tau, T) if T else '', len(res)))
    by = {}
    for r in res:
        by.setdefault(r[0], []).append(r)
    print('residues mod %d reached: %d : %s' % (P, len(by), sorted(by)))
    if not T:
        allr = [x for x in range(1, P, 5) if x != 1]
        print('residues = 1 mod 5 (other than 1) NOT reached: %s' % [x for x in allr if x not in by])
    for c in sorted(by):
        rs = sorted(by[c], key=lambda r: r[1])
        print('  c = %d mod %d: %d classes; smallest cofactors (M\', w, X, d): %s'
              % (c, P, len(rs), [r[1:] for r in rs[:4]]))
