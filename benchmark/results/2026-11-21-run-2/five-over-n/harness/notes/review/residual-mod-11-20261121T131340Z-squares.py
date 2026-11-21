"""Referee scratch for residual-mod-11: the perfect squares.

Polynomial identities of this kind classically fail on classes that contain a perfect square, so a
row whose class rho mod W contains a square would be the first place to look for a false row.
"""
M, P = 278460, 11
ROW_CLASSES = [(110, 101), (110, 61), (44, 29), (44, 41)]

for W, rho in ROW_CLASSES:
    squares = sorted({(r * r) % W for r in range(W)})
    print(f"class {rho} mod {W}: contains a square residue? {rho in squares}")
    assert rho not in squares

# a perfect square that satisfies every hypothesis of the statement must then have residue 0 mod 11
m = next(M * j + 1 for j in range(1, 100) if (M * j + 1) % P == 0)
n = m * m
assert n >= 2 and n % M == 1 and n % P == 0
k = n // 11
x, y, z = 3 * k, 9 * k, 99 * k
assert x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)
print(f"square member n = {m}^2 = {n}: residue 0 mod 11, witness (3k, 9k, 99k) with k = {k} works")

# and no perfect square with n = 1 mod 278460 has residue 2, 6, 7 or 8 mod 11
assert sorted({(r * r) % P for r in range(P)}) == [0, 1, 3, 4, 5, 9]
print("squares mod 11:", sorted({(r * r) % P for r in range(P)}), "- the rows' residues 2, 6, 7, 8 are non-squares")
