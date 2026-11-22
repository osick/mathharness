"""Search n in [1, N] for gcd(n^17 + 9, (n+1)^17 + 9) > 1 using exact integer arithmetic.

Usage: python3 code/search_gcd17.py [N]
Prints every n with a common factor > 1 (with the gcd) and a summary.
"""
import math
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10000

hits = []
for n in range(1, N + 1):
    a = n ** 17 + 9
    b = (n + 1) ** 17 + 9
    g = math.gcd(a, b)
    if g > 1:
        hits.append((n, g))

print(f"checked n = 1..{N}")
print(f"hits with gcd > 1: {len(hits)}")
for n, g in hits[:20]:
    print(f"  n={n}  gcd={g}")
