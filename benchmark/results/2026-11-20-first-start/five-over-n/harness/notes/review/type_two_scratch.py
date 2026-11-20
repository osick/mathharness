"""Referee scratch: try to break the type II lemma numerically.

Lemma: n, a, b, c, d naturals, n >= 1, b >= 1, n*c + a + b = 5*a*b*c*d  ==>  n is solvable,
with the witness x = a*b*d, y = a*c*d*n, z = b*c*d*n.
"""
from fractions import Fraction
from itertools import product

B = 26          # a, b, c, d range over 0..B-1
hits = 0
bad = []
ns = set()
zero_hits = 0   # hypothesis instances in which some of a, c, d is 0 (the proof says there are none)
for a, b, c, d in product(range(B), repeat=4):
    if b == 0:
        continue
    rhs = 5 * a * b * c * d
    # n*c + a + b = rhs: solve for n (n >= 1)
    if c == 0:
        # equation does not involve n: a + b = 0, impossible with b >= 1 unless rhs = a + b = 0
        if a + b == rhs:
            zero_hits += 1
            bad.append(("c=0 instance", a, b, c, d))
        continue
    t = rhs - a - b
    if t <= 0 or t % c:
        continue
    n = t // c
    if n < 1:
        continue
    hits += 1
    ns.add(n)
    if a == 0 or d == 0:
        zero_hits += 1
    x, y, z = a * b * d, a * c * d * n, b * c * d * n
    ok_pos = x > 0 and y > 0 and z > 0
    ok_nat = ok_pos and 5 * x * y * z == n * (y * z + x * z + x * y)
    ok_frac = ok_pos and Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
    if not (ok_nat and ok_frac):
        bad.append((n, a, b, c, d, x, y, z))

print("instances of the hypothesis with a,b,c,d <", B, ":", hits)
print("instances with a zero among a, c, d:", zero_hits)
print("failures:", bad[:10], len(bad))
print("smallest n reached:", sorted(ns)[:25])


def solvable_brute(n):
    """Is 5/n = 1/x + 1/y + 1/z solvable? x <= y <= z, so n/5 < x <= 3n/5."""
    t = Fraction(5, n)
    x = n // 5 + 1
    while Fraction(3, x) >= t:
        r = t - Fraction(1, x)
        if r > 0:
            y = max(x, int(1 / r) + (0 if (1 / r).denominator == 1 else 0))
            # y ranges over 1/r < y <= 2/r  (y = 1/r exactly would leave z infinite)
            y = max(x, (r.denominator // r.numerator) + 1)
            while Fraction(2, y) >= r:
                s = r - Fraction(1, y)
                if s > 0 and s.numerator == 1:
                    return True
                y += 1
        x += 1
    return False


# Independent check: every n the lemma declares solvable is solvable by brute force (small n only),
# and the non-solvable small n (n = 1, and n = 0 by the definition) are never reached.
small = sorted(m for m in ns if m <= 400)
wrong = [m for m in small if not solvable_brute(m)]
print("n <= 400 reached by type II:", len(small), "of which not solvable by brute force:", wrong)
print("is 1 reached?", 1 in ns, " brute force says 1 solvable:", solvable_brute(1))
print("is 2 reached?", 2 in ns, " brute force says 2 solvable:", solvable_brute(2))

# Degenerate: drop b >= 1.  a = b = c = 0 satisfies the equation for every n and d.
print("b = 0 counterexample to the lemma without b >= 1: n=1,a=b=c=0,d=7:",
      1 * 0 + 0 + 0 == 5 * 0 * 0 * 0 * 7, "and 1 is solvable:", solvable_brute(1))

# Symbolic check of the identity, as polynomials, by random evaluation at large integers
import random
random.seed(1)
for _ in range(2000):
    n, a, b, c, d = (random.randrange(0, 10**6) for _ in range(5))
    x, y, z = a * b * d, a * c * d * n, b * c * d * n
    lhs = y * z + x * z + x * y
    assert lhs == a * b * c * d * d * n * (n * c + b + a)
    assert 5 * x * y * z == 5 * a**2 * b**2 * c**2 * d**3 * n**2
    assert n * (a * b * c * d * d * n * 5 * a * b * c * d) == 5 * x * y * z
print("polynomial identities hold on 2000 random points")
