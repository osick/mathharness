"""Refutation attempt for the residual class: is every n = 1 (mod 420), 2 <= n <= N, solvable?

For each such n we look for a solution of 5/n = 1/x + 1/y + 1/z directly: x runs upward from
ceil((n+1)/5); with m = 5x - n the fraction 5/n - 1/x = m/(nx) is a sum of two unit fractions
iff there are divisors d1, d2 of nx with m | d1 + d2.  Every solution found is re-checked with
the cleared equation 5xyz = n(yz + xz + xy).  Exact integers only.

usage: python3 code/check_residual.py [N]     (default N = 2000000)
"""
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000


def divisors(m):
    ds = [d for d in range(1, int(m ** 0.5) + 1) if m % d == 0]
    return sorted(set(ds + [m // d for d in ds]))


def solve(n, xspan=4000):
    x0 = n // 5 + 1
    for x in range(x0, x0 + xspan):
        m = 5 * x - n
        M = n * x
        ds = divisors(x)
        ds = ds + [n * d for d in ds]          # divisors of nx of the form e or n e, e | x
        seen = {}
        for d in ds:
            seen.setdefault(d % m, d)
        for d1 in ds:
            d2 = seen.get((-d1) % m)
            if d2 is not None and M % d1 == 0 and M % d2 == 0:
                s = (d1 + d2) // m
                y, z = s * (M // d1), s * (M // d2)
                assert 5 * x * y * z == n * (y * z + x * z + x * y)
                return x, y, z
    return None


worst, count, fails = (0, None), 0, []
for n in range(421, N + 1, 420):
    sol = solve(n)
    count += 1
    if sol is None:
        fails.append(n)
    else:
        gap = 5 * sol[0] - n
        if gap > worst[0]:
            worst = (gap, n)
print(f"n = 1 (mod 420), 421 <= n <= {N}: {count} numbers, without solution found: {len(fails)} {fails[:20]}")
print(f"largest 5x - n needed: {worst[0]} at n = {worst[1]}")
