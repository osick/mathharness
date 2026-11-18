"""Direct check: gcd(n^17+9, (n+1)^17+9) for the n found by code/find_n.py. Exact integers."""
from math import gcd

n = 8424432925592889329288197322308900672459420460792433
p = 8936582237915716659950962253358945635793453256935559

a = n**17 + 9
b = (n + 1)**17 + 9
d = gcd(a, b)
print("n =", n)
print("gcd(n^17+9, (n+1)^17+9) =", d)
assert a % p == 0 and b % p == 0, "p does not divide both"
assert d > 1
assert d == p
print("OK: both numbers are divisible by p > 1")
