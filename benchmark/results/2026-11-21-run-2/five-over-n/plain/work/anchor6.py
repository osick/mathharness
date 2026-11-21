"""Session 2: the explicit Ic identity that anchors the residue 6 at 23 (result.md, Statement 8).
Prints the parameters and verifies the identity for q < 2000.

usage: python3 anchor6.py
"""
import reach

f = reach.main(23, 40000)
for m, fam, par in f[(1, 6)]:
    print('cofactor', m, 'family', fam, '(w, h, c, X0) =', par)
    w, h, c0, X0 = par
    M = 5 * w * h * c0
    for q in range(0, 2000):
        X = X0 + c0 * q
        n = 5 * w * h * X - c0
        k, rem = divmod(1 + 5 * w * X * X, c0)
        assert rem == 0
        Y = h * k - X
        assert X + Y == h * k and n * k + 1 == 5 * w * X * Y and Y >= 1
        x, y, z = w * h * X, w * h * Y, n * w * X * Y
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
        assert n % 1575 == 1 and n % 23 == 6 and n % M == (5 * w * h * X0 - c0) % M
        if q == 0:
            print('q = 0: n =', n, 'X =', X, 'k =', k, 'Y =', Y, '(x, y, z) =', (x, y, z))
    print('modulus', M, '= 23 *', M // 23, 'class', (5 * w * h * X0 - c0) % M, 'verified for q < 2000')
