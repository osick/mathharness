"""Referee scratch for `main`: try to refute "every n >= 2 is solvable".

Complete search for one n.  WLOG x <= y <= z.  Then 1/x < 5/n <= 3/x, so n/5 < x <= 3n/5.
For such an x put p/q = 5/n - 1/x in lowest terms (p > 0).  1/y + 1/z = p/q with y <= z is
(p y - q)(p z - q) = q^2 with d = p y - q a positive divisor of q^2, d <= q, d = -q (mod p).
So the search over all x in the range and all such d is exhaustive: if it returns None,
n is a counterexample.  Every solution returned is re-checked with exact integers against
5xyz = n(yz + xz + xy).
"""
import sys
from math import gcd


def factor(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def divisors_of_square(fq):
    divs = [1]
    for pr, e in fq.items():
        new = []
        pw = 1
        for _ in range(2 * e + 1):
            for d in divs:
                new.append(d * pw)
            pw *= pr
        divs = new
    return divs


def merge(f1, f2):
    f = dict(f1)
    for k, v in f2.items():
        f[k] = f.get(k, 0) + v
    return f


def solve(n, xmax=None):
    """Return (x, y, z) or None.  With xmax=None the search is complete."""
    fn = factor(n)
    lo = n // 5 + 1
    hi = 3 * n // 5 if xmax is None else min(3 * n // 5, xmax)
    for x in range(lo, hi + 1):
        p = 5 * x - n
        q = n * x
        g = gcd(p, q)
        p //= g
        fq = merge(fn, factor(x))
        # remove g from the factorisation of q
        gg = g
        for pr in list(fq):
            while gg % pr == 0 and fq[pr] > 0:
                gg //= pr
                fq[pr] -= 1
            if fq[pr] == 0:
                del fq[pr]
        assert gg == 1
        q //= g
        for d in divisors_of_square(fq):
            if d <= q and (d + q) % p == 0:
                y = (d + q) // p
                z = (q * q // d + q) // p
                assert 5 * x * y * z == n * (y * z + x * z + x * y), (n, x, y, z)
                assert x > 0 and y > 0 and z > 0
                return x, y, z
    return None


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 300

    # n = 1: no solution (the hypothesis n >= 2 is needed); complete search is trivial here:
    # yz + xz + xy <= 3xyz < 5xyz for positive x, y, z.
    assert solve(1) is None
    print("n = 1: no solution, as expected (5 > 3)")

    for n in (2, 3, 4, 5, 6, 7, 11, 31, 61, 121, 181):
        print("n =", n, "->", solve(n))

    bad = [n for n in range(2, N + 1) if solve(n) is None]
    print(f"complete search, 2 <= n <= {N}: counterexamples = {bad}")

    M = 278460
    assert M == 2**2 * 3**2 * 5 * 7 * 13 * 17
    badc = []
    for k in range(1, K + 1):
        n = 1 + M * k
        s = solve(n)          # complete search
        if s is None:
            badc.append(n)
        if k <= 5:
            print("n =", n, "->", s)
    print(f"class 1 mod {M}, n = 1 + {M}k, 1 <= k <= {K}: counterexamples = {badc}")

    # the case split of the proof: every n >= 2 is in exactly one of the two cases
    for n in range(2, 3 * M):
        a = (n % M != 1)
        b = (n % M == 1)
        assert a != b
    print("case split n !=1 / n == 1 (mod M) is a partition (checked 2 <= n < 3M)")


if __name__ == "__main__":
    main()
