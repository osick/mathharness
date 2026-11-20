"""Refutation attempt for the three classes left modulo 6404580 = 278460 * 23: is every n >= 2 with
n mod 6404580 in {1, 5012281, 5569201} solvable, for the first J members of each class?

Same search as code/check_residual.py: x runs upward from floor(n/5) + 1; with m = 5x - n the fraction
5/n - 1/x = m/(nx) is a sum of two unit fractions if there are divisors d1, d2 of nx with m | d1 + d2
(here: divisors of the form e or n e with e | x).  Every solution found is re-checked with the cleared
equation 5xyz = n(yz + xz + xy).  Exact integers only.

usage: python3 code/check_residual_23.py [J]     (default J = 200)
"""
import sys

L = 6404580
CLASSES = [1, 5012281, 5569201]
J = int(sys.argv[1]) if len(sys.argv) > 1 else 200


def divisors(m):
    ds = [d for d in range(1, int(m ** 0.5) + 1) if m % d == 0]
    return sorted(set(ds + [m // d for d in ds]))


def solve(n, xspan=20000):
    x0 = n // 5 + 1
    for x in range(x0, x0 + xspan):
        m = 5 * x - n
        M = n * x
        ds = divisors(x)
        ds = ds + [n * d for d in ds]
        seen = {}
        for d in ds:
            seen.setdefault(d % m, d)
        for d1 in ds:
            d2 = seen.get((-d1) % m)
            if d2 is not None:
                s = (d1 + d2) // m
                y, z = s * (M // d1), s * (M // d2)
                assert 5 * x * y * z == n * (y * z + x * z + x * y)
                return x, y, z
    return None


def is_prime(n):
    if n < 2:
        return False
    p = 2
    while p * p <= n:
        if n % p == 0:
            return False
        p += 1
    return True


for r in CLASSES:
    assert r % 278460 == 1 and r % 23 in (1, 4, 6)
    members = [r + L * j for j in range(J + 1) if r + L * j >= 2][:J]
    fails, worst, primes = [], (0, None), 0
    for n in members:
        sol = solve(n)
        if sol is None:
            fails.append(n)
            continue
        primes += is_prime(n)
        gap = 5 * sol[0] - n
        if gap > worst[0]:
            worst = (gap, n)
    print(f"class {r} mod {L}: the first {len(members)} members n >= 2 ({members[0]} to {members[-1]}), "
          f"{primes} of them prime; without solution found: {len(fails)} {fails[:10]}; "
          f"largest 5x - n needed: {worst[0]} at n = {worst[1]}")
