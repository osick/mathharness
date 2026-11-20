"""Referee scratch for `solvable`: is the cleared-denominator equation the same as 5/n = 1/x + 1/y + 1/z?"""
from fractions import Fraction as F

# 1. The two equations agree on a box of positive integers (exact rational arithmetic).
bad = 0
cnt = 0
for n in range(1, 31):
    for x in range(1, 41):
        for y in range(1, 41):
            for z in range(1, 41):
                a = F(5, n) == F(1, x) + F(1, y) + F(1, z)
                b = 5 * x * y * z == n * (y * z + x * z + x * y)
                cnt += 1
                if a != b:
                    bad += 1
print("box n<=30, x,y,z<=40: checked", cnt, "mismatches", bad)


# 2. Small n: a witness x <= y <= z, or None. (x ranges over all possible values: n/5 < x <= 3n/5.)
def wit(n, B=2000):
    for x in range(1, B):
        if 5 * x <= n:
            continue
        if 5 * x > 3 * n:
            break
        for y in range(x, B):
            d = 5 * x * y - n * y - n * x
            if d > 0 and (n * x * y) % d == 0:
                z = n * x * y // d
                if z >= y:
                    return (x, y, z)
    return None


for n in range(1, 13):
    w = wit(n)
    ok = w is not None and 5 * w[0] * w[1] * w[2] == n * (w[1] * w[2] + w[0] * w[2] + w[0] * w[1])
    print("n =", n, "witness", w, "equation holds" if ok else "")

# 3. n = 1 : no solution in a box (and none at all, since 1/x + 1/y + 1/z <= 3 < 5).
print("n=1 solution with x,y,z<60:",
      any(5 * x * y * z == (y * z + x * z + x * y) for x in range(1, 60) for y in range(1, 60) for z in range(1, 60)))

# 4. n = 0 : 5xyz = 0 has no solution in positive integers.
print("n=0 solution with x,y,z<60:",
      any(5 * x * y * z == 0 for x in range(1, 60) for y in range(1, 60) for z in range(1, 60)))

# 5. Why positivity is needed: with a zero allowed the cleared equation has junk solutions for every n.
print("n=7, zeros allowed, solutions in {0,1}^3:",
      [(x, y, z) for x in range(2) for y in range(2) for z in range(2)
       if 5 * x * y * z == 7 * (y * z + x * z + x * y)])
