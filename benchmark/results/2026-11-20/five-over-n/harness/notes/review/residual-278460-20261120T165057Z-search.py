"""Referee scratch for residual-278460 (review 20261120T165057Z).

Attempt to refute: for every e in E_1 and every n = e + 278460*t >= 2 with t < T,
look for positive x <= y <= z with 5xyz = n(yz + xz + xy), by exact integer arithmetic.

Method: for x just above n/5 put p = 5x - n > 0, q = n*x.  Then 5/n - 1/x = p/q and
1/y + 1/z = p/q  <=>  (p*y - q)(p*z - q) = q^2.  So look for a divisor d of q^2 with
d = -q (mod p) and q^2/d = -q (mod p); then y = (q + d)/p, z = (q + q^2/d)/p.
Every solution found is checked against the defining equation of `solvable`.
A class for which nothing is found is only "not found", never "unsolvable".
"""
import sys
from math import gcd

L1 = 278460
E1 = [1, 13861, 22681, 25201, 32761, 46621, 47881, 64261, 65521, 71821, 88201, 90721, 97021,
      98281, 107101, 114661, 120961, 128521, 129781, 131041, 139861, 153721, 161281, 162541, 163801,
      172621, 194041, 195301, 196561, 219241, 221761, 228061, 235621, 238141, 243181, 259561, 260821,
      262081, 270901]
THREE = {1, 98281, 114661}


def factor(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def divisors_of_square(fq):
    ds = [1]
    for p, e in fq.items():
        ds = [d * p ** i for d in ds for i in range(2 * e + 1)]
    return ds


def solve(n, xsteps=400):
    fn = factor(n)
    x0 = n // 5 + 1
    for x in range(x0, x0 + xsteps):
        p = 5 * x - n
        q = n * x
        fq = dict(fn)
        for pr, e in factor(x).items():
            fq[pr] = fq.get(pr, 0) + e
        for d in divisors_of_square(fq):
            if (q + d) % p == 0 and (q + q * q // d) % p == 0:
                y = (q + d) // p
                z = (q + q * q // d) // p
                assert x > 0 and y > 0 and z > 0
                assert 5 * x * y * z == n * (y * z + x * z + x * y)
                return x, y, z
    return None


def main():
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    # sanity on the data of the definition
    assert len(E1) == 39 and len(set(E1)) == 39
    assert all(0 <= e < L1 for e in E1)
    assert THREE <= set(E1)
    assert all(e % 420 == 1 and gcd(e, L1) == 1 for e in E1)
    assert L1 == 2 ** 2 * 3 ** 2 * 5 * 7 * 13 * 17
    # the case split of the proof is exhaustive on E1 (trivially): 36 + 3
    assert len([e for e in E1 if e not in THREE]) == 36
    # boundary: n = 1 (residue 1, excluded by n >= 2) is NOT solvable: 1/x+1/y+1/z <= 3 < 5
    notfound = []
    count = 0
    for e in E1:
        for t in range(T):
            n = e + L1 * t
            if n < 2:
                continue
            count += 1
            s = solve(n)
            if s is None:
                notfound.append(n)
            elif t == 0 or (e == 1 and t == 1):
                print(n, "class", e, "solution", s)
    print("tested", count, "values of n; no solution found for:", notfound)


if __name__ == "__main__":
    main()
