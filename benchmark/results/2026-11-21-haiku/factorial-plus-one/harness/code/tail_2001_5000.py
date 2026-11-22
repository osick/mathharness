"""Exact check: for 2001 <= n <= 5000, is n!+1 a perfect square? Expected: no hits."""
import math

LOW = 2001
HIGH = 5000

fact = 1
for k in range(2, LOW):
    fact *= k  # now fact = (LOW-1)!
hits = []
for n in range(LOW, HIGH + 1):
    fact *= n  # now fact = n!
    root = math.isqrt(fact + 1)  # exact integer square root
    if root * root == fact + 1:
        hits.append(n)

print("n in [%d, %d] with n!+1 a perfect square: %s" % (LOW, HIGH, hits))
assert hits == [], hits
