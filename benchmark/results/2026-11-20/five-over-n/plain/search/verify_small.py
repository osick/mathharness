"""Find and check an explicit solution of 5/n = 1/x + 1/y + 1/z for every n <= N in given residue
classes mod L (the classes that the Lean theorems leave open).

Usage: python3 verify_small.py L N nproc r1,r2,...
For each n it searches letters with 5efw = n + a (a = 5efw - n > 0) and
  (A) a | e + f   -> t = (e+f)/a,   (x,y,z) = (efw, n f w t, n e w t)
  (B) a | e + n f -> t = (e+nf)/a,  (x,y,z) = (efw, n f w t, e w t)
where two of e, f, w are small divisors of X = (n+a)/5.  Every solution is checked exactly:
5xyz = n(yz + xz + xy).  Prints the number of n done, the n without a solution (should be none except
n = 1), and the largest a that was needed.
"""
import sys
from multiprocessing import Pool

DMAX = 120      # bound for the two small letters
AMAX = 20000    # bound for a


def solve(n):
    a = (-n) % 5
    if a == 0:
        a = 5
    while a < AMAX:
        X = (n + a) // 5
        sd = [d for d in range(1, DMAX + 1) if X % d == 0]
        for u in sd:
            Xu = X // u
            for v in sd:
                if Xu % v:
                    continue
                big = Xu // v
                # (f, w) = (u, v), e = big
                e, f, w = big, u, v
                if (e + f) % a == 0:
                    t = (e + f) // a
                    return a, (e * f * w, n * f * w * t, n * e * w * t)
                if (e + n * f) % a == 0:
                    t = (e + n * f) // a
                    return a, (e * f * w, n * f * w * t, e * w * t)
                # (e, w) = (u, v), f = big
                e, f, w = u, big, v
                if (e + n * f) % a == 0:
                    t = (e + n * f) // a
                    return a, (e * f * w, n * f * w * t, e * w * t)
        a += 5
    return None


def work(args):
    L, r, lo, hi = args
    bad = []
    amax = 0
    cnt = 0
    n = r + L * lo
    for _ in range(lo, hi):
        if n >= 2:
            s = solve(n)
            if s is None:
                bad.append(n)
            else:
                a, (x, y, z) = s
                assert x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y), n
                amax = max(amax, a)
            cnt += 1
        n += L
    return cnt, bad, amax


if __name__ == "__main__":
    L = int(sys.argv[1])
    N = int(sys.argv[2])
    nproc = int(sys.argv[3])
    rs = [int(x) for x in sys.argv[4].split(",")]
    jobs = []
    step = 2000
    for r in rs:
        K = (N - r) // L + 1  # k = 0..K-1 gives n = r + L k <= N
        for lo in range(0, K, step):
            jobs.append((L, r, lo, min(K, lo + step)))
    tot = 0
    bad = []
    amax = 0
    with Pool(nproc) as p:
        for cnt, b, am in p.imap_unordered(work, jobs):
            tot += cnt
            bad += b
            amax = max(amax, am)
    print("L", L, "N", N, "classes", len(rs), "n checked", tot, "without solution", sorted(bad), "largest a", amax)
