"""Referee scratch for `residual-class` (exploration, not part of any proof).

1. the arithmetic of the proof: 278460 = 102 * 2730, and the case split modulo 23;
2. the degenerate case n = 1;
3. an independent search for a triple (x, y, z) for the first members of the class, with the members
   of case 2 (residue 1, 4, 6, 12 modulo 23) counted separately, and for some members of the class
   1 modulo 121687020.

The search does not use the identities of the blueprint: for x = (n + a) / 5 it looks for two divisors
d1, d2 of n * x with a | d1 + d2 and then checks the defining equation 5xyz = n(yz + xz + xy) exactly.
"""
import sys
from math import gcd

M = 278460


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


def divisors(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    return ds


def is_solution(n, x, y, z):
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


def search(n, fn, amax=4000):
    """A triple for n, or None if none is found with a <= amax."""
    a = (-n) % 5
    if a == 0:
        a = 5
    while a <= amax:
        x = (n + a) // 5
        assert 5 * x == n + a
        f = dict(fn)
        for p, e in factor(x).items():
            f[p] = f.get(p, 0) + e
        ds = divisors(f)
        seen = {}
        for d in ds:
            seen.setdefault(d % a, d)
        for d1 in ds:
            d2 = seen.get((-d1) % a)
            if d2 is not None:
                s = (d1 + d2) // a
                N = n * x
                y, z = (N // d1) * s, (N // d2) * s
                assert is_solution(n, x, y, z), (n, x, y, z)
                return a, x, y, z
        a += 5
    return None


def main():
    # 1. arithmetic
    assert M == 102 * 2730 == 2 ** 2 * 3 ** 2 * 5 * 7 * 13 * 17
    assert 2730 == 2 * 3 * 5 * 7 * 13
    assert M % 2730 == 0 and gcd(M, 23) == 1
    # every n = 1 (mod 278460) is 1 (mod 2730)
    assert all((M * K + 1) % 2730 == 1 for K in range(0, 5000))
    # the case split: the 23 classes modulo 278460 * 23 inside the class
    case1, case2 = [], []
    for K in range(23):
        n = M * K + 1
        (case2 if n % 23 in (1, 4, 6, 12) else case1).append(n)
    assert len(case1) == 19 and len(case2) == 4
    print("case 2 classes modulo", M * 23, ":", sorted(case2), [c % 23 for c in sorted(case2)])
    assert sorted(case2) == [1, 3341521, 5012281, 5569201]

    # 2. n = 1 lies in the class and is not solvable: 1/x + 1/y + 1/z <= 3 < 5.
    assert 1 % M == 1
    assert not any(is_solution(1, x, y, z) for x in range(1, 40) for y in range(1, 40) for z in range(1, 40))

    # 3. search
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    fails, n_case2, n_prime, n_prime_case2, worst = [], 0, 0, 0, (0, None)
    for K in range(1, top + 1):
        n = M * K + 1
        fn = factor(n)
        prime = fn == {n: 1}
        in2 = n % 23 in (1, 4, 6, 12)
        n_case2 += in2
        n_prime += prime
        n_prime_case2 += prime and in2
        r = search(n, fn)
        if r is None:
            fails.append(n)
        elif r[0] > worst[0]:
            worst = (r[0], n)
    print("members n = 278460 K + 1, K = 1 ..", top, ":", top, "of which in case 2:", n_case2,
          "; primes:", n_prime, "; primes in case 2:", n_prime_case2)
    print("no triple found for:", fails)
    print("largest a needed:", worst)
    print("smallest member 278461 =", factor(278461), "->", search(278461, factor(278461)))

    # members of the class 1 modulo 121687020 = 278460 * 23 * 19 (no polynomial identity at all)
    big = M * 23 * 19
    fails_big, primes_big = [], 0
    for j in range(1, 301):
        n = big * j + 1
        fn = factor(n)
        primes_big += fn == {n: 1}
        if search(n, fn) is None:
            fails_big.append(n)
    print("members of 1 mod", big, "j = 1 .. 300: primes", primes_big, "; no triple found for:", fails_big)


if __name__ == "__main__":
    main()
