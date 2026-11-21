"""Explicit solutions for ALL open residues r > 1 (session 3, Statement 17).

usage: solve_all.py [NPROC] [LIMIT]

Reads uncovered_all.txt (score3.py --all: every residue r mod L that lies in no theorem class, sorted)
and searches for every r > 1 a solution of 5/r = 1/x + 1/y + 1/z of the form of Statement 8:
    a = 5x - r,  d1, d2 divisors of r*x,  a | d1 + d2;   (x, y, z) = (x, r x s/d1, r x s/d2), s = (d1+d2)/a.
Fast path: only the divisors of the 3000-smooth part of x (times 1 or the cofactor, times 1 or r) are
used, a < 400; fallback: full factorisation of x (solve_small.py), a < 20000.
Writes all_solutions.txt.gz with lines "r a d1 d2" (the first LIMIT residues if LIMIT is given).
Every line is checked here by exact arithmetic; verify_all.py checks the file again independently.
"""
import gzip
import sys
from multiprocessing import Pool

from solve_small import divisors, factor

PRIMES = [p for p in range(2, 3000) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def smooth_divisors(x):
    f = {}
    for p in PRIMES:
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            f[p] = e
            if x == 1:
                break
    ds = divisors(f)
    if x > 1:
        ds = ds + [d * x for d in ds]
    return ds


def find(n, x, a, dx):
    ds = dx + [d * n for d in dx]
    res = {}
    for d in ds:
        res.setdefault(d % a, d)
    for d in ds:
        d2 = res.get((-d) % a)
        if d2 is not None:
            return d, d2
    return None


def solve(n):
    a0 = (-n) % 5 or 5
    for full, amax in ((False, 400), (True, 20000)):
        for a in range(a0, amax, 5):
            x = (n + a) // 5
            dx = divisors(factor(x)) if full else smooth_divisors(x)
            hit = find(n, x, a, dx)
            if hit:
                d1, d2 = hit
                s = (d1 + d2) // a
                y, z = n * x * s // d1, n * x * s // d2
                assert x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)
                return n, a, d1, d2, full
    return n, None, None, None, True


def main():
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else None
    rs = [int(x) for x in open("uncovered_all.txt").read().split("\n")[1:] if x.strip()]
    rs = [r for r in rs if r > 1]
    if limit:
        rs = rs[:limit]
    fails = []
    amaxv = 0
    nfull = 0
    done = 0
    with Pool(nproc) as pool, gzip.open("all_solutions.txt.gz", "wt") as out:
        for n, a, d1, d2, full in pool.imap(solve, rs, chunksize=500):
            done += 1
            if a is None:
                fails.append(n)
            else:
                out.write("%d %d %d %d\n" % (n, a, d1, d2))
                amaxv = max(amaxv, a)
                nfull += full
            if done % 100000 == 0:
                print("  %d done, failed %d, largest a %d, fallback used %d"
                      % (done, len(fails), amaxv, nfull), flush=True)
    print("residues > 1: %d, solved: %d, failed: %d, largest a used: %d, fallback used: %d"
          % (len(rs), len(rs) - len(fails), len(fails), amaxv, nfull))
    if fails:
        print("failed:", fails[:20])


if __name__ == "__main__":
    main()
