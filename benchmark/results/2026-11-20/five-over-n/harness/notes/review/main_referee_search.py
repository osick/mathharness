"""Referee's own search (independent of code/): try to find an n >= 2 with no solution of
5/n = 1/x + 1/y + 1/z in positive integers.

Exact method. With x <= y <= z we have n/5 < x <= 3n/5. For such x put p/q = 5/n - 1/x in lowest terms.
1/y + 1/z = p/q  <=>  (p y - q)(p z - q) = q^2, so a solution exists iff q^2 has a divisor d with
d = -q (mod p) (then q^2/d = -q (mod p) too, as gcd(p, q) = 1). The search over x is exhaustive, so a
"no solution" answer would be a proof for that n; every solution found is re-checked in integers.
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


def divisors_of_square(q):
    divs = [1]
    for p, e in factor(q).items():
        divs = [d * p**k for d in divs for k in range(2 * e + 1)]
    return divs


def solve(n):
    """Return (x, y, z) or None. Exhaustive over x."""
    x = n // 5 + 1
    while 5 * x <= 3 * n:
        p, q = 5 * x - n, n * x
        g = gcd(p, q)
        p, q = p // g, q // g
        for d in divisors_of_square(q):
            if (d + q) % p == 0:
                y = (d + q) // p
                z = (q * q // d + q) // p
                assert x > 0 and y > 0 and z > 0
                assert 5 * x * y * z == n * (y * z + x * z + x * y), (n, x, y, z)
                return (x, y, z)
        x += 1
    return None


def main():
    all_upto = int(sys.argv[1])
    res_upto = int(sys.argv[2])
    bad = []
    for n in range(2, all_upto + 1):
        if solve(n) is None:
            bad.append(n)
    print(f"all n in [2, {all_upto}]: unsolvable = {bad}")
    bad = []
    cnt = 0
    for n in range(421, res_upto + 1, 420):
        cnt += 1
        if solve(n) is None:
            bad.append(n)
    print(f"n = 1 mod 420, 421 <= n <= {res_upto} ({cnt} numbers): unsolvable = {bad}")
    print("n = 1:", solve(1), " n = 0: not searched (5xyz = 0 impossible for positive x, y, z)")
    for n in (2, 3, 4, 5, 6, 7, 421, 841, 1261):
        print(n, solve(n))


if __name__ == "__main__":
    main()
