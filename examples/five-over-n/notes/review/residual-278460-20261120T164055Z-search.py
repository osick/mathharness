#!/usr/bin/env python3
"""Referee scratch for residual-278460: try to find an n >= 2 in the 39 classes mod 278460
that has NO solution of 5xyz = n(yz+xz+xy).  Independent of the project's code/.

Complete search for a given n: with x <= y <= z we have n/5 < x <= 3n/5.  For fixed x,
5/n - 1/x = p/q in lowest terms, and 1/y + 1/z = p/q  <=>  (py-q)(pz-q) = q^2, so a solution
exists iff q^2 has a divisor u with u = -q (mod p) (then v = q^2/u is = -q mod p too, as
gcd(p,q)=1).  The search over x is exhaustive, so "no solution found" would be a proof of
non-solvability of that n.
"""
import sys
from math import gcd, isqrt

L1 = 278460
E1 = [1, 13861, 22681, 25201, 32761, 46621, 47881, 64261, 65521, 71821, 88201, 90721, 97021,
      98281, 107101, 114661, 120961, 128521, 129781, 131041, 139861, 153721, 161281, 162541,
      163801, 172621, 194041, 195301, 196561, 219241, 221761, 228061, 235621, 238141, 243181,
      259561, 260821, 262081, 270901]
THREE = [1, 98281, 114661]

assert len(E1) == 39 and len(set(E1)) == 39 and all(0 <= e < L1 for e in E1)
assert set(THREE) <= set(E1)
assert L1 == 2**2 * 3**2 * 5 * 7 * 13 * 17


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


def is_prime(m):
    if m < 2:
        return False
    return factor(m) == {m: 1}


def divisors_of_square(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p**k for d in ds for k in range(2 * e + 1)]
    return ds


def solve(n):
    """Return (x, y, z) positive with 5xyz = n(yz+xz+xy), or None after an exhaustive search."""
    fn = factor(n)
    for x in range(n // 5 + 1, 3 * n // 5 + 1):
        p, q = 5 * x - n, n * x
        g = gcd(p, q)
        p, q = p // g, q // g
        # factor q = n*x/g from the factors of n and x
        fq = dict(fn)
        for pr, e in factor(x).items():
            fq[pr] = fq.get(pr, 0) + e
        gg = g
        for pr in list(fq):
            while gg % pr == 0:
                gg //= pr
                fq[pr] -= 1
            if fq[pr] == 0:
                del fq[pr]
        assert gg == 1
        target = (-q) % p
        for u in divisors_of_square(fq):
            if u % p == target:
                v = q * q // u
                y, z = (u + q) // p, (v + q) // p
                if (u + q) % p == 0 and (v + q) % p == 0 and y > 0 and z > 0:
                    return x, y, z
    return None


def check(n):
    s = solve(n)
    if s is None:
        return None
    x, y, z = s
    assert x > 0 and y > 0 and z > 0
    assert 5 * x * y * z == n * (y * z + x * z + x * y), (n, s)
    return s


def main():
    T_all = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    T_three = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    bad = []
    count = 0
    primes = 0
    # (a) every class, t = 0 .. T_all-1
    for e in E1:
        for t in range(T_all):
            n = e + L1 * t
            if n < 2:
                continue
            count += 1
            if check(n) is None:
                bad.append(n)
    print(f"(a) all 39 classes, t < {T_all}: {count} numbers n >= 2 checked, unsolved: {bad}")
    # (b) the three classes the proof passes to the conjecture, further out, with the primes counted
    count3 = 0
    shown = 0
    for e in THREE:
        for t in range(T_three):
            n = e + L1 * t
            if n < 2:
                continue
            count3 += 1
            s = check(n)
            if s is None:
                bad.append(n)
            if is_prime(n):
                primes += 1
                if shown < 6:
                    shown += 1
                    print(f"    prime n = {n} (class {e}): x,y,z = {s}")
    print(f"(b) classes {THREE}, t < {T_three}: {count3} numbers checked ({primes} primes), "
          f"unsolved so far: {bad}")
    # smallest members
    for n in [13861, 98281, 114661, L1 + 1]:
        print(f"    n = {n}: {check(n)}")
    print("COUNTEREXAMPLES:", bad)


if __name__ == "__main__":
    main()
