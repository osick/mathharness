"""Sanity check of brocard-unitary-split for 4 <= n <= 22: condition (3) by brute force over subsets S,
compared with condition (1) by integer square root. Exact arithmetic."""
from math import factorial, isqrt
from itertools import combinations

def primes(n):
    return [p for p in range(2, n + 1) if all(p % q for q in range(2, isqrt(p) + 1))]

for n in range(4, 23):
    N = factorial(n) // 4
    pp = []
    for p in primes(n):
        e, x = 0, N
        while x % p == 0:
            x //= p; e += 1
        if e:
            pp.append(p ** e)
    split = []
    for r in range(len(pp) + 1):
        for c in combinations(pp, r):
            D = 1
            for q in c:
                D *= q
            if abs(D - N // D) == 1:
                split.append(D)
    s = factorial(n) + 1
    sq = isqrt(s) ** 2 == s
    assert sq == bool(split), n
    print(n, sq, sorted(split))
print("ok")
