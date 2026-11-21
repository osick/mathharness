"""Referee scratch for residual-mod-23: look for a counterexample without the proof's table.

For n = 1 mod 278460 with n mod 23 not in {1, 4, 6}, search for x <= y <= z with
5/n = 1/x + 1/y + 1/z by a method that does not know about types one and two:
x runs upwards from ceil((n+1)/5); for each x write 5/n - 1/x = p/r in lowest terms and look for
a divisor d of r*r with d = -r mod p (then y = (r + d)/p, z = (r + r*r/d)/p).
Every hit is re-checked with the integer equation 5xyz = n(yz + xz + xy).
Reports, for each n, the first solution found, or NONE within the x-budget.
"""
import sys
from math import gcd

M = 278460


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


def divisors_of_square(fx, fn):
    f = dict(fx)
    for p, e in fn.items():
        f[p] = f.get(p, 0) + e
    ds = [1]
    for p, e in f.items():
        ds = [d * p**i for d in ds for i in range(2 * e + 1)]
    return ds


def solve(n, budget):
    fn = factor(n)
    x = n // 5 + 1
    for _ in range(budget):
        p, r = 5 * x - n, n * x
        g = gcd(p, r)
        p, r = p // g, r // g
        # divisors of r^2: r divides n*x, so use the factorisation of n*x and filter
        for d in divisors_of_square(factor(x), fn):
            if (r * r) % d:
                continue
            if (r + d) % p == 0 and (r + r * r // d) % p == 0:
                y, z = (r + d) // p, (r + r * r // d) // p
                assert x > 0 and y > 0 and z > 0
                assert 5 * x * y * z == n * (y * z + x * z + x * y)
                return x, y, z
        x += 1
    return None


if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    budget = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    seen = set()
    bad = []
    tested = 0
    m = 1
    while tested < count:
        n = M * m + 1
        m += 1
        a = n % 23
        if a in (1, 4, 6):
            continue
        tested += 1
        seen.add(a)
        sol = solve(n, budget)
        if sol is None:
            bad.append(n)
            print(f"n={n} (mod 23: {a}): NONE within {budget} values of x")
        else:
            print(f"n={n} (mod 23: {a}): {sol}")
    print("residues mod 23 seen:", sorted(seen))
    print("without a solution in the budget:", bad)
