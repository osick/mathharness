"""Referee scratch for `residual-class` (the class 1 modulo 278460).

Everything here is the referee's own; nothing is taken from the author's code.

A. the arithmetic the proof quotes (278460 = 102 * 2730, and the role of 23);
B. the case split: for every member of the class in a range, exactly one of the
   two hypothesis sets (layer-23 / residual-23) holds, as those are stated;
C. a search for a counterexample to the statement itself: for n = 278460 K + 1,
   K = 1 .. KMAX, look for positive x, y, z with 5xyz = n(yz + xz + xy) by a
   method that does not use any identity on a residue class, and check the
   triple found in exact arithmetic;
D. the degenerate member n = 1 of the residue class (excluded by n >= 2);
E. a spot check of layer-23 as stated, on the part of the class it is used for:
   an independent solution exists for each such n (it is in C already), and
   the residues modulo 23 it claims are exactly the complement of {1,4,6,12}.
"""
import sys
from math import gcd, isqrt

M = 278460
S = {1, 4, 6, 12}
KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1500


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


def divisors_of_square(f):
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** i for d in ds for i in range(2 * e + 1)]
    return ds


def solve(n, amax=4000):
    """Return (a, x, y, z) with 5xyz = n(yz+xz+xy), or None. x = (n+a)/5."""
    fn = factor(n)
    a = (-n) % 5
    if a == 0:
        a = 5
    while a <= amax:
        x = (n + a) // 5
        assert 5 * x == n + a
        # 5/n - 1/x = a/(n x); need 1/y + 1/z = a/b, b = n x:
        # (a y - b)(a z - b) = b^2.
        b = n * x
        fb = dict(fn)
        for p, e in factor(x).items():
            fb[p] = fb.get(p, 0) + e
        for d in divisors_of_square(fb):
            e = b * b // d
            if (b + d) % a == 0 and (b + e) % a == 0:
                y = (b + d) // a
                z = (b + e) // a
                if y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y):
                    return a, x, y, z
        a += 5
    return None


# A
assert M == 102 * 2730 == 2 ** 2 * 3 ** 2 * 5 * 7 * 13 * 17
assert M % 2730 == 0
assert 2730 == 2 * 3 * 5 * 7 * 13
assert gcd(M, 23) == 1 and M % 23 == 22
print("A ok: 278460 = 102*2730 = 2^2*3^2*5*7*13*17, coprime to 23, = -1 mod 23")

# B
cnt = {True: 0, False: 0}
seen = set()
for K in range(1, 200001):
    n = M * K + 1
    k = n % 23
    seen.add(k)
    h_layer = n >= 2 and n % 2730 == 1 and k not in S
    h_resid = n >= 2 and n % M == 1 and k in S
    assert h_layer != h_resid, n  # exactly one of the two
    cnt[h_layer] += 1
assert seen == set(range(23))
print("B ok: K=1..200000, exactly one hypothesis set holds each time;",
      "layer-23:", cnt[True], "residual-23:", cnt[False],
      "; all 23 residues occur")

# C
worst = (0, None)
bad = []
in_S = 0
first_S = []
for K in range(1, KMAX + 1):
    n = M * K + 1
    r = solve(n)
    if r is None:
        bad.append(n)
        continue
    a, x, y, z = r
    assert x > 0 and y > 0 and z > 0
    assert 5 * x * y * z == n * (y * z + x * z + x * y)
    if a > worst[0]:
        worst = (a, n)
    if n % 23 in S:
        in_S += 1
        if len(first_S) < 8:
            first_S.append((n, n % 23, a, x, y, z))
print("C: K=1..%d (n up to %d): unsolved by the search: %s" % (KMAX, M * KMAX + 1, bad))
print("   members with n mod 23 in {1,4,6,12}: %d, all solved: %s" % (in_S, not any(b % 23 in S for b in bad)))
print("   largest a needed: a=%d at n=%d" % worst)
for t in first_S:
    print("   n=%d (mod 23: %d): a=%d x=%d y=%d z=%d" % t)

# D: n = 1 is in the residue class but has no solution: yz+xz+xy <= 3xyz < 5xyz.
ok = True
for x in range(1, 40):
    for y in range(1, 40):
        for z in range(1, 40):
            if 5 * x * y * z == 1 * (y * z + x * z + x * y):
                ok = False
print("D: n=1 has no solution with x,y,z<40 (and none at all, since yz+xz+xy <= 3xyz):", ok)
