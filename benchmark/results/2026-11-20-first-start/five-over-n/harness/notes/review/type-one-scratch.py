"""Referee scratch for `type-one`: try to refute the lemma by brute force.

Lemma: n,a,b,c,d naturals, n>=1, b>=1, c + n(a+b) = 5abcd  ==>  n solvable,
i.e. there are x,y,z >= 1 with 5xyz = n(yz+xz+xy).

Attempt 1: enumerate every (n,a,b,c,d) in a box, INCLUDING zeros for a,c,d and
           the excluded values n=0, b=0, and for every tuple satisfying the
           hypothesis check (i) the witness of the proof, (ii) independently,
           that n is solvable by a witness-free search.
Attempt 2: n = 1 is never solvable (1/x+1/y+1/z <= 3 < 5). So any tuple with
           n = 1 satisfying the hypothesis would refute the lemma. Search a
           much larger box for n = 1.
Attempt 3: drop a hypothesis (n>=1 or b>=1) and see whether it is needed.
"""
from fractions import Fraction
from itertools import product


def solvable_independent(n, bound=None):
    """Witness-free search: x <= y <= z, 5/n = 1/x+1/y+1/z."""
    if n == 0:
        return False  # 5xyz = 0 impossible with x,y,z >= 1
    t = Fraction(5, n)
    # x <= y <= z  =>  1/x < t <= 3/x
    x = 1
    while Fraction(1, x) >= t:
        x += 1
    while Fraction(3, x) >= t:
        r = t - Fraction(1, x)
        if r > 0:
            y = max(x, int(1 / r))
            while Fraction(1, y) >= r:
                y += 1
            while Fraction(2, y) >= r:
                s = r - Fraction(1, y)
                if s > 0 and s.numerator == 1 and s.denominator >= y:
                    return True
                y += 1
        x += 1
    return False


def witness_ok(n, a, b, c, d):
    x, y, z = a * b * d * n, a * c * d, b * c * d
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


# sanity of the independent search
assert not solvable_independent(1)
assert solvable_independent(2) and solvable_independent(5) and solvable_independent(3)

# Attempt 1
N, B = 60, 14
hits = 0
bad = []
ns = set()
for n, a, b, c, d in product(range(1, N + 1), range(0, B), range(1, B), range(0, B), range(0, B)):
    if c + n * (a + b) == 5 * a * b * c * d:
        hits += 1
        ns.add(n)
        if not witness_ok(n, a, b, c, d):
            bad.append(("witness", n, a, b, c, d))
for n in sorted(ns):
    if not solvable_independent(n):
        bad.append(("independent", n))
print(f"attempt 1: {hits} tuples satisfy the hypothesis, n in {sorted(ns)[:12]}..., failures: {bad}")

# Attempt 2: n = 1
B2 = 120
hits1 = [(a, b, c, d) for a, b, c, d in product(range(0, B2), range(1, B2), range(0, B2), range(0, 8))
         if c + (a + b) == 5 * a * b * c * d]
print(f"attempt 2: tuples with n = 1 in box {B2}: {hits1}")

# Attempt 3: are the hypotheses needed?
# b = 0 allowed: hypothesis reads c + n a = 0, so c = 0 and (n = 0 or a = 0).
drop_b = [(n, a, 0, c, d) for n, a, c, d in product(range(1, 8), range(0, 6), range(0, 6), range(0, 6))
          if c + n * a == 0 and not solvable_independent(n)]
print(f"attempt 3a (b = 0 allowed, n >= 1): counterexamples to the weakened lemma: {drop_b[:3]}")
drop_n = [(0, a, b, c, d) for a, b, c, d in product(range(0, 6), range(1, 6), range(0, 6), range(0, 6))
          if c == 5 * a * b * c * d]
print(f"attempt 3b (n = 0 allowed, b >= 1): tuples satisfying hypothesis with n = 0 (0 is not solvable): {drop_n[:3]}")
