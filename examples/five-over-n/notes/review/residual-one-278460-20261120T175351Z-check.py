"""Referee scratch for residual-one-278460: try to find a counterexample.

For each n = 1 (mod 278460), 2 <= n <= LIMIT, search for positive x, y, z with
5xyz = n(yz + xz + xy), and verify the solution found with exact integers.

Method: x = (n + k)/5 for k > 0 with k = -n (mod 5).  Then
5/n - 1/x = k/(n x), and 1/y + 1/z = k/q with q = n x has a solution iff
there is a divisor d of q^2 with d = -q (mod k); then y = (q + d)/k,
z = (q + q^2/d)/k.  This is a search, so a failure to find a solution within
the k-range would only be a candidate counterexample, to be confirmed by a
complete search over x in (n/5, 3n/5].
"""
import sys
from itertools import product


def factorint(m):
    """Trial division; exact for every positive integer."""
    fac = {}
    p = 2
    while p * p <= m:
        while m % p == 0:
            fac[p] = fac.get(p, 0) + 1
            m //= p
        p += 1 if p == 2 else 2
    if m > 1:
        fac[m] = fac.get(m, 0) + 1
    return fac

M = 278460
M23 = 6404580
S23 = {1, 5012281, 5569201}
M25 = 32022900
S25 = {1, 5569201, 6404581, 24226021, 25618321, 31187521}


def divisors_of_square(fac):
    primes = list(fac)
    ranges = [range(2 * fac[p] + 1) for p in primes]
    for exps in product(*ranges):
        d = 1
        for p, e in zip(primes, exps):
            d *= p ** e
        yield d


def solve(n, kmax=4000):
    fn = factorint(n)
    for k in range(1, kmax):
        if (n + k) % 5:
            continue
        x = (n + k) // 5
        fac = dict(fn)
        for p, e in factorint(x).items():
            fac[p] = fac.get(p, 0) + e
        q = n * x
        target = (-q) % k
        for d in divisors_of_square(fac):
            if d % k == target:
                y = (q + d) // k
                z = (q + q * q // d) // k
                if (q + d) % k == 0 and (q + q * q // d) % k == 0:
                    return x, y, z
    return None


def main():
    limit_mult = int(sys.argv[1]) if len(sys.argv) > 1 else 1500
    # sanity: the residue sets
    assert M23 == M * 23 and M25 == M23 * 5
    assert all(r % M == 1 for r in S23) and sorted(r % 23 for r in S23) == [1, 4, 6]
    assert all(r % M23 in S23 for r in S25)
    # the method must reject n = 1 and accept known small cases
    assert solve(1) is None
    for n in (2, 3, 7, 23, 421):
        x, y, z = solve(n)
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
    fails = []
    counts = {"cover": 0, "three": 0, "six": 0}
    worst = 0
    for j in range(1, limit_mult + 1):
        n = M * j + 1
        s = solve(n)
        cls = "six" if n % M25 in S25 else ("three" if n % M23 in S23 else "cover")
        counts[cls] += 1
        if s is None:
            fails.append((n, cls))
            continue
        x, y, z = s
        assert x > 0 and y > 0 and z > 0
        assert 5 * x * y * z == n * (y * z + x * z + x * y), n
        worst = max(worst, 5 * x - n)
    print("n = 1 mod 278460, 278461 <= n <=", M * limit_mult + 1)
    print("counts by class:", counts)
    print("largest k = 5x - n needed:", worst)
    print("no solution found in k-range for:", fails)


if __name__ == "__main__":
    main()
