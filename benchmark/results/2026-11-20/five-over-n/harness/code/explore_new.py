"""Exploration (unchecked): two further linear families, and what they leave of the leftover classes.

Type II  (n + k = 5abd, a + b = ck, solution (abd, acdn, bcdn)) with b, d, k fixed and c varying:
  A'(b, d, k):  a = ck - b,  n = 5bdk c - k - 5 b^2 d,   i.e.  n = -k - 5b^2d (mod 5bdk).
Type I   (nk + 1 = 5abd, a + b = ck, solution (abdn, acd, bcd)) with b, d, m fixed and c varying:
  C'(b, d, m):  m | 5b^2d + 1, k = (5b^2d+1)/m, a = ck - b, n = 5bd c - m,  i.e.  n = -m (mod 5bd).

usage: python3 code/explore_new.py L
"""
import sys
from math import gcd
from families import classes, sieve, divisors, is_solution

L = int(sys.argv[1])
L5 = L // 5
assert L % 5 == 0


def sol_A2(b, d, k, n):
    # n + k = 5 a b d, a + b = c k
    if (n + k) % (5 * b * d):
        return None
    a = (n + k) // (5 * b * d)
    if (a + b) % k:
        return None
    c = (a + b) // k
    return (a * b * d, a * c * d * n, b * c * d * n)


def sol_C2(b, d, m, n):
    if (5 * b * b * d + 1) % m or (n + m) % (5 * b * d):
        return None
    k = (5 * b * b * d + 1) // m
    c = (n + m) // (5 * b * d)
    a = c * k - b
    if a <= 0:
        return None
    assert n * k + 1 == 5 * a * b * d
    return (a * b * d * n, a * c * d, b * c * d)


new = []
ds = divisors(L5)
for b in ds:
    for d in ds:
        if L5 % (b * d):
            continue
        # C'
        for m in divisors(5 * b * b * d + 1):
            new.append((5 * b * d, (-m) % (5 * b * d), ("C2", b, d, m)))
        # A'
        for k in divisors(L5 // (b * d)):
            if gcd(k, 5 * b * d) != 1:
                continue
            M = 5 * b * d * k
            new.append((M, (-k - 5 * b * b * d) % M, ("A2", b, d, k)))

for M, c, fam in new:
    f = sol_A2 if fam[0] == "A2" else sol_C2
    for n in (c + 3 * M, c + 7 * M):
        s = f(fam[1], fam[2], fam[3], n)
        assert s is not None and is_solution(n, s), (fam, n, s)

old = classes(L)
cov = sieve(L, old)
for p in divisors(L):
    if p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1)):
        cov[0::p] = b"\x01" * len(range(0, L, p))
left_old = [r for r in range(L) if not cov[r]]
cov2 = sieve(L, new)
left_new = [r for r in left_old if not cov2[r]]
print(f"L = {L}: old families leave {len(left_old)}, with A', C' {len(left_new)}")
print(left_new)
for r in left_old:
    if cov2[r]:
        hits = [(M, fam) for M, c, fam in new if r % M == c]
        hits.sort()
        print(r, hits[:3])
