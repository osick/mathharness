"""Exact check: for 1 <= n <= 2000, is n!+1 a perfect square? Expected hits: [4, 5, 7]."""
import math

LIMIT = 2000

hits = []
fact = 1  # 1! = 1
for n in range(1, LIMIT + 1):
    if n > 1:
        fact *= n  # now fact = n!
    root = math.isqrt(fact + 1)  # exact integer square root
    if root * root == fact + 1:
        hits.append(n)

print("n in [1, %d] with n!+1 a perfect square: %s" % (LIMIT, hits))
assert hits == [4, 5, 7], hits
