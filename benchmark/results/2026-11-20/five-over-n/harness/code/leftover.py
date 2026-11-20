"""List the residue classes mod L that are neither multiples of a prime dividing L nor inside a
family class (code/families.py) with modulus dividing L.  Exact integers.

usage: python3 code/leftover.py L
"""
import sys
from families import classes, sieve, divisors, solution, is_solution

L = int(sys.argv[1])
fams = classes(L)
for m, c, fam in fams:                      # every family class really gives solutions
    for n in (c + m, c + 3 * m):
        assert is_solution(n, solution(fam, n)), (fam, n)
cov = sieve(L, fams)
for p in divisors(L):
    if p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1)):
        cov[0::p] = b"\x01" * len(range(0, L, p))
left = [r for r in range(L) if not cov[r]]
print(f"L = {L}: {len(left)} classes left")
print(left)
