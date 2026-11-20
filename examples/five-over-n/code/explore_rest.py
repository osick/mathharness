"""Exploration: for the coprime classes r mod L left over by explore_cover.py, search the four
linear families with large parameters.  A witness must work for every n = r (mod L).
Scratch, unchecked.

  A: k | a + b,  5ab | n + k                (x, y, z) = (abd, acdn, bcdn),  c = (a+b)/k, d = (n+k)/(5ab)
  C: k | a + b,  5ab | nk + 1               (x, y, z) = (abdn, acd, bcd),   c = (a+b)/k, d = (nk+1)/(5ab)
  B: e1, e2 | w, (5w-1) | e1 + n e2         (x = nw)
  D: x = (n+m)/5, e1, e2 | x, m | e1 + n e2
"""
import sys
from math import gcd

L = int(sys.argv[2]) if len(sys.argv) > 2 else 278460
AMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2000


def divisors(m):
    ds = [d for d in range(1, int(m ** 0.5) + 1) if m % d == 0]
    return sorted(set(ds + [m // d for d in ds]))


DL5 = divisors(L // 5)


def witness(r):
    # A and C
    for a in DL5:
        for b in DL5:
            if b < a or (L // 5) % (a * b):
                continue
            for k in divisors(a + b):
                if (r + k) % (5 * a * b) == 0:
                    return ("A", a, b, k)
                if (r * k + 1) % (5 * a * b) == 0:
                    return ("C", a, b, k)
    # D
    for m in range(4, AMAX, 5):
        if (r + m) % 5:
            continue
        G = gcd((r + m) // 5, L // 5)
        ds = divisors(G)
        for e1 in ds:
            for e2 in ds:
                if (e1 + r * e2) % m == 0 and (L * e2) % m == 0:
                    return ("D", m, e1, e2)
    # B
    for q in divisors(L):
        if q % 5 != 4:
            continue
        w = (q + 1) // 5
        ds = divisors(w)
        for e1 in ds:
            for e2 in ds:
                if (e1 + r * e2) % q == 0:
                    return ("B", w, e1, e2)
    return None


rest = []
for r in range(1, L, 5):
    if gcd(r, L) != 1:
        continue
    if witness(r) is None:
        rest.append(r)
print("L =", L, "coprime classes = 1 mod 5 without witness:", len(rest))
primes = [p for p in (4, 3, 7, 11, 13, 17, 19, 23) if L % p == 0]
for r in rest[:80]:
    print(r, primes, [r % p for p in primes])
