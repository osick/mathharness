"""Check: the perfect squares among a_1=1, a_{k+1}=a_k+isqrt(a_k), a_k <= 10**12, are exactly 4^m."""
from math import isqrt

LIMIT = 10**12
a = 1
found = []
while a <= LIMIT:
    r = isqrt(a)
    if r * r == a:
        found.append(a)
    a += r
expected = []
p = 1
while p <= LIMIT:
    expected.append(p)
    p *= 4
assert found == expected, (found, expected)
print("ok: squares <= 10^12 in the sequence are exactly 4^m, m = 0..%d" % (len(found) - 1))
