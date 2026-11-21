"""Explicit solutions for the smallest open residues (session 3, Statement 17).

usage: solve_small.py [NPROC] [AMAX]

Reads uncovered.txt (written by score3.py: the 2000 smallest residues r mod L that lie in no theorem
class) and, for every r > 1 in it, searches a solution of 5/r = 1/x + 1/y + 1/z of the form of
Statement 8: a = 5x - r small, d1, d2 divisors of r*x with a | d1 + d2.  x is factored with
Miller-Rabin + Pollard rho (Brent).  Every solution is checked by exact integer arithmetic before it is
written to small_solutions.txt (lines "n x y z"); verify_small.py checks the file again independently.
"""
import random
import sys
from math import gcd
from multiprocessing import Pool

SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n):
    """deterministic Miller-Rabin for n < 3.3e24 (bases = the first 12 primes)"""
    if n < 2:
        return False
    for p in SMALL:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in SMALL:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """a non-trivial factor of the odd composite n (Brent's variant of Pollard rho)"""
    while True:
        y, c, m = random.randrange(1, n), random.randrange(1, n), 128
        g = r = q = 1
        x = ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g


def factor(n):
    f = {}
    p = 2
    while p < 2000 and p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            f[m] = f.get(m, 0) + 1
        else:
            d = rho(m)
            stack.append(d)
            stack.append(m // d)
    return f


def divisors(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    return ds


def solve(arg):
    n, amax = arg
    for a in range((-n) % 5 or 5, amax, 5):
        x = (n + a) // 5
        dx = divisors(factor(x))
        ds = dx + [d * n for d in dx]
        res = {}
        for d in ds:
            res.setdefault(d % a, d)
        for d in ds:
            d2 = res.get((-d) % a)
            if d2 is not None:
                s = (d + d2) // a
                y, z = n * x * s // d, n * x * s // d2
                assert x > 0 and y > 0 and z > 0
                assert 5 * x * y * z == n * (y * z + x * z + x * y)
                return n, x, y, z, a
    return n, None, None, None, None


def main():
    nproc = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    amax = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    rs = [int(x) for x in open("uncovered.txt").read().split("\n")[1:] if x.strip()]
    rs = sorted(r for r in rs if r > 1)
    fails = []
    amaxs = []
    with Pool(nproc) as pool, open("small_solutions.txt", "w") as out:
        for n, x, y, z, a in pool.imap(solve, [(r, amax) for r in rs], chunksize=4):
            if x is None:
                fails.append(n)
            else:
                out.write("%d %d %d %d\n" % (n, x, y, z))
                amaxs.append(a)
    print("residues: %d, solved: %d, failed: %d, largest a used: %d"
          % (len(rs), len(amaxs), len(fails), max(amaxs) if amaxs else -1))
    if fails:
        print("failed:", fails[:20])


if __name__ == "__main__":
    main()
