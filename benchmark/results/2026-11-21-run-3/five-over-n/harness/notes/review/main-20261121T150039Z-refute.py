"""Referee scratch for `main` (review main-20261121T150039Z): attempts to refute
"every n >= 2 has positive x, y, z with 5xyz = n(yz + xz + xy)".

Independent of the project's own code. Three parts:

A. Naive exhaustive search (no number theory beyond bounds on x and y) for 2 <= n <= NAIVE.
   Also confirms that n = 1 is NOT solvable (so the hypothesis n >= 2 is needed).
B. Divisor search for every n with 2 <= n <= FULL (this includes the whole first period
   2..278460 of the modulus, and the first members of the class 1 mod 278460).
C. Divisor search for the residual class n = 278460*K + 1, K = 1..KMAX.

Every solution reported is re-checked with the exact integer equation.
"""
import sys
from math import gcd

NAIVE = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
FULL = int(sys.argv[2]) if len(sys.argv) > 2 else 300000
KMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 5000
M = 278460


def exact(n, x, y, z):
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


def naive(n):
    """All x <= y <= z by the elementary bounds n/5 < x <= 3n/5, b/a < y <= 2b/a."""
    for x in range(n // 5 + 1, 3 * n // 5 + 1):
        a, b = 5 * x - n, n * x  # 5/n - 1/x = a/b, a > 0
        if a <= 0:
            continue
        for y in range(max(x, b // a + 1), 2 * b // a + 1):
            num, den = b * y, a * y - b  # z = b y / (a y - b)
            if den > 0 and num % den == 0:
                z = num // den
                if z >= y and exact(n, x, y, z):
                    return (x, y, z)
    return None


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


def divisors_of_square(fb):
    ds = [1]
    for p, e in fb.items():
        ds = [d * p ** k for d in ds for k in range(2 * e + 1)]
    return ds


def by_divisors(n, fn, smax=4000):
    """x = (n + s)/5; then 5/n - 1/x = s/(n x) = a/b in lowest terms, and
    1/y + 1/z = a/b iff (a y - b)(a z - b) = b^2, i.e. a divisor d of b^2 with d = -b mod a."""
    s = (-n) % 5
    if s == 0:
        s = 5
    while s <= smax:
        x = (n + s) // 5
        g = gcd(s, n * x)
        a, b = s // g, n * x // g
        fb = dict(fn)
        for p, e in factor(x).items():
            fb[p] = fb.get(p, 0) + e
        for p, e in factor(g).items():
            fb[p] -= e
            if fb[p] == 0:
                del fb[p]
        for d in divisors_of_square(fb):
            if (d + b) % a == 0:
                y = (d + b) // a
                z = (b * b // d + b) // a
                if exact(n, x, y, z):
                    return (x, y, z)
        s += 5
    return None


def main():
    # n = 1 must fail: 5 > 3 >= 1/x + 1/y + 1/z.
    assert naive(1) is None, "n = 1 unexpectedly solvable"
    print("n = 1: not solvable (as expected; the hypothesis n >= 2 is needed)")
    for n in (2, 3, 4, 5, 6):
        print("n =", n, "naive solution", naive(n))

    bad = [n for n in range(2, NAIVE + 1) if naive(n) is None]
    print(f"A. naive search, 2 <= n <= {NAIVE}: failures = {bad}")

    bad = []
    for n in range(2, FULL + 1):
        if by_divisors(n, factor(n)) is None:
            bad.append(n)
    print(f"B. divisor search, 2 <= n <= {FULL}: failures = {bad}")

    bad, primes, worst = [], 0, (0, 0)
    for K in range(1, KMAX + 1):
        n = M * K + 1
        fn = factor(n)
        if len(fn) == 1 and list(fn.values()) == [1]:
            primes += 1
        sol = by_divisors(n, fn)
        if sol is None:
            bad.append(n)
        else:
            s = 5 * sol[0] - n
            if s > worst[0]:
                worst = (s, n)
        if K <= 3:
            print("   K =", K, "n =", n, "factors", fn, "solution", sol)
    print(f"C. class 1 mod {M}, K = 1..{KMAX} ({primes} primes): failures = {bad}; "
          f"largest 5x - n needed = {worst[0]} at n = {worst[1]}")


if __name__ == "__main__":
    main()
