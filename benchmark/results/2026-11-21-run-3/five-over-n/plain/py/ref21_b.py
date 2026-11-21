#!/usr/bin/env python3
# Larger search: is there an odd-modulus class (gcd(r,M)=1) with a polynomial solution
# that is NOT wholly contained in any integer family set?  Family 1 with larger a, b first.
import time
from math import gcd
import ref21_a as R

T0 = time.time()
found = []
tested = 0
for a in range(1, 41):
    for b in range(a, 41):
        if gcd(a, b) != 1:
            continue
        for e in R.divisors(a + b):
            c = (a + b) // e
            D = 5 * a * b
            N = 2 * D
            ok = lambda n: (n + e) % 5 == 0 and (c*n*(n+e)) % (5*b) == 0 and (c*n*(n+e)) % (5*a) == 0
            I = [False] + [ok(n) for n in range(1, N + 1)]
            for M in R.divisors(D):
                if M % 2 == 0:
                    continue
                for r in range(1, M + 1):
                    if gcd(r, M) == 1 and all(I[n] for n in range(r, N + 1, M)):
                        tested += 1
                        if R.covered(r, M) is None:
                            found.append((r, M, (a, b, e)))
print("family 1, a<=b<=40: classes tested", tested, "uncovered", len(found), found[:8], "time", round(time.time() - T0, 1))
R.t8(1500, 9, 20)
print("time", round(time.time() - T0, 1))
