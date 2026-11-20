# Session 5.  Number of representations 5/N = 1/X + 1/Y + 1/Z, X <= Y <= Z, for N = 19^K
# (data for result.md 13a).   usage: python3 reps.py 19 3
import sys
from math import gcd

q = int(sys.argv[1])
Kmax = int(sys.argv[2])


def factor(n):
    fs = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            fs[d] = fs.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        fs[n] = fs.get(n, 0) + 1
    return fs


def divisors_sq(fs):
    ds = [1]
    for p, k in fs.items():
        ds = [d * p ** i for d in ds for i in range(2 * k + 1)]
    return ds


for K in range(1, Kmax + 1):
    N = q ** K
    count = 0
    for X in range(N // 5 + 1, 3 * N // 5 + 1):
        p0, q0 = 5 * X - N, N * X
        g = gcd(p0, q0)
        p, qq = p0 // g, q0 // g
        fs = factor(X // gcd(X, g * g * g) if False else X)
        for pr, k in factor(N).items():
            fs[pr] = fs.get(pr, 0) + k
        # qq = N*X/g : remove g
        for pr, k in factor(g).items():
            fs[pr] -= k
        for d in divisors_sq(fs):
            if d <= qq and (d + qq) % p == 0:
                Y = (qq + d) // p
                Z = (qq + qq * qq // d) // p
                if Y >= X and (qq + qq * qq // d) % p == 0:
                    assert 5 * X * Y * Z == N * (Y * Z + X * Z + X * Y)
                    count += 1
    print('N = %d^%d = %d: %d representations with X <= Y <= Z; N^(2/3) = %.0f' % (q, K, N, count, N ** (2 / 3)))
