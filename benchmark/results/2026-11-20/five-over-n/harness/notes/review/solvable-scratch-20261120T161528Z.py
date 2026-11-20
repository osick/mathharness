"""Referee scratch for `solvable`: compare the cleared equation with the equation in fractions."""
from fractions import Fraction

B = 40  # bound on x, y, z
N = 30  # bound on n

# 1. For n >= 1 and x, y, z >= 1: cleared equation <=> 5/n = 1/x + 1/y + 1/z (exact rationals).
mismatch = 0
for n in range(1, N + 1):
    for x in range(1, B + 1):
        for y in range(x, B + 1):
            for z in range(y, B + 1):
                cleared = 5 * x * y * z == n * (y * z + x * z + x * y)
                frac = Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
                if cleared != frac:
                    mismatch += 1
                    print("MISMATCH", n, x, y, z)
print("mismatches for 1<=n<=%d, 1<=x<=y<=z<=%d:" % (N, B), mismatch)

# 2. n = 0: is there any positive solution of the cleared equation? (There must be none.)
zero = [(x, y, z) for x in range(1, B + 1) for y in range(1, B + 1) for z in range(1, B + 1)
        if 5 * x * y * z == 0 * (y * z + x * z + x * y)]
print("solutions with n=0:", zero)

# 3. What the definition would say if positivity were dropped (x, y or z = 0 allowed):
#    every n would be "solvable" by x = y = 0. So the conditions 0 < x, 0 < y, 0 < z carry weight.
print("x=y=0, z=1, n=7 satisfies the bare equation:", 5 * 0 * 0 * 1 == 7 * (0 * 1 + 0 * 1 + 0 * 0))

# 4. Smallest cases: which n <= N have a solution (search is complete: x <= y <= z forces x <= 3n/5, y <= 2/(5/n-1/x))
def solvable(n):
    out = None
    for x in range(1, 3 * n // 5 + 2):
        r = Fraction(5, n) - Fraction(1, x)
        if r <= 0:
            continue
        ymax = int(2 / r) + 1
        for y in range(x, ymax + 1):
            s = r - Fraction(1, y)
            if s > 0 and s.numerator == 1:
                return (x, y, s.denominator)
    return out

for n in range(0, N + 1):
    w = solvable(n) if n >= 1 else None
    if w:
        x, y, z = w
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
    print(n, w)
