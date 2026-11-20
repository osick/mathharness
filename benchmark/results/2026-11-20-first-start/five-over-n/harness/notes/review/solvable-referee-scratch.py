"""Referee scratch for `solvable`: is the cleared equation the same as 5/n = 1/x + 1/y + 1/z?

Exact arithmetic only (fractions.Fraction). Compares, for all 0 <= n <= N and 0 <= x, y, z <= B,
  (A) x, y, z > 0 and 5xyz = n(yz + xz + xy)          [the definition as written]
  (B) n >= 1, x, y, z > 0 and 5/n = 1/x + 1/y + 1/z   [the sentence beside it]
and reports every disagreement. Also lists what happens when positivity is dropped.
"""
from fractions import Fraction
from itertools import product

N, B = 40, 40
disagree = []
count_a = 0
for n in range(0, N + 1):
    for x, y, z in product(range(0, B + 1), repeat=3):
        cleared = 5 * x * y * z == n * (y * z + x * z + x * y)
        a = x > 0 and y > 0 and z > 0 and cleared
        if n >= 1 and x > 0 and y > 0 and z > 0:
            b = Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
        else:
            b = False
        if a:
            count_a += 1
        if a != b:
            disagree.append((n, x, y, z, a, b))
print("triples satisfying (A):", count_a)
print("disagreements between (A) and (B):", len(disagree), disagree[:10])

# degenerate n
for n in (0, 1):
    sols = [(x, y, z) for x, y, z in product(range(1, 200), repeat=3)
            if x <= y <= z and 5 * x * y * z == n * (y * z + x * z + x * y)]
    print(f"n={n}: positive solutions with x<=y<=z<200:", sols)

# what positivity excludes: solutions of the cleared equation with a zero among x, y, z
zero_sols = [(n, x, y, z) for n in range(0, 4) for x, y, z in product(range(0, 4), repeat=3)
             if min(x, y, z) == 0 and 5 * x * y * z == n * (y * z + x * z + x * y)]
print("cleared equation with a zero variable, n<4, vars<4:", len(zero_sols), "e.g.", zero_sols[:6])

# smallest witness for each 2 <= n <= 40 (exhaustive in the box x<=y<=z, z bounded by 3*n*n*... heuristic)
missing = []
for n in range(2, N + 1):
    found = None
    # x <= y <= z forces n/5 < x <= 3n/5, and then y <= 2/(5/n - 1/x)
    for x in range(n // 5 + 1, 3 * n // 5 + 1):
        r = Fraction(5, n) - Fraction(1, x)
        if r <= 0:
            continue
        ymax = int(2 / r)
        for y in range(x, ymax + 1):
            s = r - Fraction(1, y)
            if s > 0 and s.numerator == 1 and s.denominator >= y:
                found = (x, y, s.denominator)
                break
        if found:
            break
    if found:
        x, y, z = found
        assert 5 * x * y * z == n * (y * z + x * z + x * y) and min(x, y, z) > 0
    else:
        missing.append(n)
    print(n, found)
print("2 <= n <= 40 with no solution at all (complete search):", missing)
