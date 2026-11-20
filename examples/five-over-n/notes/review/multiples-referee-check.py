"""Referee scratch for `multiples`: try to break "n solvable, m >= 1  =>  m n solvable".

1. For every n < 60, list all solutions (x <= y < 400) of 5xyz = n(yz + xz + xy) and check
   that the scaled triple (mx, my, mz) solves the equation for mn, for m = 1..15.
2. Independently of the proof's triple: for every solvable n < 30 found in 1, search for ANY
   solution of the equation for mn (m = 1..6) by brute force.  A solvable n with an unsolvable
   multiple would be a counterexample.
3. Edge cases: n = 0, n = 1, m = 0, m = 1.
"""


def sols(n, bound):
    out = []
    for x in range(1, bound):
        for y in range(x, bound):
            # 5xyz = n(yz + xz + xy)  <=>  z (5xy - n(x + y)) = nxy
            d = 5 * x * y - n * (x + y)
            if d > 0 and (n * x * y) % d == 0:
                z = n * x * y // d
                if z > 0:
                    out.append((x, y, z))
    return out


def holds(n, x, y, z):
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


checked = bad = 0
solvable = set()
for n in range(0, 60):
    for (x, y, z) in sols(n, 400):
        assert holds(n, x, y, z)
        solvable.add(n)
        for m in range(1, 16):
            checked += 1
            if not holds(m * n, m * x, m * y, m * z):
                bad += 1
                print("FAIL scaled triple", n, m, (x, y, z))
print("1. scaled triples checked:", checked, "failures:", bad)

missing = []
for n in sorted(s for s in solvable if s < 30):
    for m in range(1, 7):
        if not sols(m * n, 600):
            missing.append((n, m))
print("2. solvable n < 30:", sorted(s for s in solvable if s < 30))
print("   multiples mn (m <= 6) with no solution found:", missing)

print("3. n = 0 solutions (x <= y < 400):", sols(0, 400))
print("   n = 1 solutions:", sols(1, 400))
print("   m = 0 on (1,1,2) for n = 2 gives the triple (0,0,0): holds?", holds(0, 0, 0, 0))
print("   m = 1 on (1,1,2) for n = 2: holds?", holds(2, 1, 1, 2))
