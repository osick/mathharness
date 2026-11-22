"""Check the counterexample: a common divisor > 1 of n^17 + 9 and (n+1)^17 + 9.

n = 8424432925592889329288197322308900672459420460792433
D = 8936582237915716659950962253358945635793453256935559 (52 digits)

Checks, all exact integer arithmetic:
  D > 1, n >= 1, D divides n^17 + 9, D divides (n+1)^17 + 9,
  and gcd(n^17 + 9, (n+1)^17 + 9) is divisible by D.
Usage: python3 code/counterexample17.py   (prints PASS and exits 0 on success)
"""
import math
import sys

n = 8424432925592889329288197322308900672459420460792433
D = 8936582237915716659950962253358945635793453256935559

a = n ** 17 + 9
b = (n + 1) ** 17 + 9
g = math.gcd(a, b)

ok = (
    n >= 1
    and D > 1
    and a % D == 0
    and b % D == 0
    and g % D == 0
    and g > 1
)
print("n =", n)
print("D =", D)
print("D divides n^17+9:", a % D == 0)
print("D divides (n+1)^17+9:", b % D == 0)
print("gcd digits:", len(str(g)), " gcd == D:", g == D)
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
