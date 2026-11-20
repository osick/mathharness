"""Referee scratch for residual-three-278460: an attempt to refute the statement.

For every n >= 2 with n mod 278460 in {1, 98281, 114661} up to a bound, search for positive
integers x <= y <= z with 5xyz = n(yz + xz + xy), by exact integer arithmetic only.

Method (independent of the project's identities): for x with n/5 < x <= 3n/5 put
p/q = 5/n - 1/x in lowest terms; 1/y + 1/z = p/q  <=>  (py - q)(pz - q) = q^2, so look for a
divisor e of q^2 with e <= q and e = -q (mod p).  Every hit is re-checked in the defining equation.
A number for which the whole x-range is exhausted without a hit would be a counterexample.
"""
import sys
from math import gcd

M = 278460
CLASSES = (1, 98281, 114661)


def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors_of_square(f):
    divs = [1]
    for prime, e in f.items():
        new = []
        pw = 1
        for _ in range(2 * e + 1):
            new.extend(v * pw for v in divs)
            pw *= prime
        divs = new
    return divs


def solve(n):
    """Return (x, y, z) or None if the complete search finds nothing."""
    fn = factor(n)
    lo = n // 5 + 1
    hi = (3 * n) // 5
    for x in range(lo, hi + 1):
        p = 5 * x - n
        q = n * x
        g = gcd(p, q)
        p //= g
        q //= g
        f = dict(fn)
        for prime, e in factor(x).items():
            f[prime] = f.get(prime, 0) + e
        # remove the factor g from n*x
        gg = g
        for prime in list(f):
            while gg % prime == 0:
                gg //= prime
                f[prime] -= 1
            if f[prime] == 0:
                del f[prime]
        assert gg == 1
        for e in divisors_of_square(f):
            if e <= q and (e + q) % p == 0:
                y = (e + q) // p
                z = (q * q // e + q) // p
                if (q * q // e + q) % p == 0 and 5 * x * y * z == n * (y * z + x * z + x * y):
                    return x, y, z
    return None


def main():
    bound = int(sys.argv[1]) if len(sys.argv) > 1 else 6_000_000
    count = 0
    per_class = {r: 0 for r in CLASSES}
    for n in range(2, bound + 1):
        r = n % M
        if r not in CLASSES:
            continue
        s = solve(n)
        if s is None:
            print("COUNTEREXAMPLE (complete search, no solution): n =", n)
            sys.exit(1)
        x, y, z = s
        assert x > 0 and y > 0 and z > 0
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
        count += 1
        per_class[r] += 1
        print(f"n={n} (class {r}): x={x} y={y} z={z}")
    print(f"all {count} numbers n <= {bound} in the three classes are solvable; per class {per_class}")
    # the edge the hypothesis n >= 2 excludes: n = 1 lies in the class of 1 and is not solvable
    assert solve(1) is None
    print("n = 1: complete search finds no solution (5 > 3 >= 1/x + 1/y + 1/z), as expected")


if __name__ == "__main__":
    main()
