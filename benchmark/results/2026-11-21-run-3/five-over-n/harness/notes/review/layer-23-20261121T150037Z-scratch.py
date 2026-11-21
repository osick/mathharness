"""Referee scratch for layer-23 (written by the referee, independent of the author's code).

Attempt A: independent brute-force search for a decomposition 5/n = 1/x+1/y+1/z for the first n in
           the claimed set (no use of the proof's triples).
Attempt B: Step 1 as a covering statement: every n = 1 mod 2730 with n mod 23 not in {1,4,6,12} over a
           full period 2730*23 lies in 0 mod 23 or in one of the eighteen classes.
Attempt C: Step 2, each class on its own (no hypothesis n = 1 mod 2730): the triple of the table satisfies
           5xyz = n(yz+xz+xy) with x,y,z > 0, for t = 0..N, and as a polynomial identity in t
           (exact integer evaluation at more points than the degree).
Attempt D: the hypotheses of divisor-pair in each class: 5x = n+a, d1 | nx, d2 | nx, a | d1+d2, and the
           y, z of the proof equal (nx/d1)s, (nx/d2)s.
Attempt E: Step 0, multiples of 23.
Attempt F: are the four excluded residues really needed by this proof (do the 18 classes + 0 mod 23 miss them)?
"""
from fractions import Fraction
from math import gcd, isqrt

EXCL = {1, 4, 6, 12}


def solvable_bruteforce(n):
    """Search x <= y <= z with 5/n = 1/x+1/y+1/z. Complete: x in (n/5, 3n/5], y in (.., 2/rem]."""
    target = Fraction(5, n)
    x = n // 5 + 1
    while Fraction(1, x) * 3 >= target:
        rem = target - Fraction(1, x)
        if rem > 0:
            # 1/y + 1/z = rem = p/q, y <= z, so 1/y < rem <= 2/y
            p, q = rem.numerator, rem.denominator
            y = max(x, q // p + 1)
            ymax = (2 * q) // p
            while y <= ymax:
                r2 = rem - Fraction(1, y)
                if r2 > 0 and r2.numerator == 1:
                    return (x, y, r2.denominator)
                y += 1
        x += 1
    return None


def check(n, x, y, z):
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


# the eighteen classes: (M, r, a, x(t), d1(t,n,x), d2(t,n,x), s(t), y(t,n,x,s), z(t,n,x,s))
C = [
    (8970, 8581, 299, lambda t: 1794*t+1776, lambda t, n, x: 299*t+296, lambda t, n, x: 3,
     lambda t: t+1, lambda t, n, x, s: 6*n*s, lambda t, n, x, s: 2*n*(299*t+296)*s),
    (690, 601, 69, lambda t: 138*t+134, lambda t, n, x: 2, lambda t, n, x: 69*t+67,
     lambda t: t+1, lambda t, n, x, s: n*(69*t+67)*s, lambda t, n, x, s: 2*n*s),
    (115, 51, 294, lambda t: 23*(t+3), lambda t, n, x: t+3, lambda t, n, x: 23*n,
     lambda t: 9*t+4, lambda t, n, x, s: 23*n*s, lambda t, n, x, s: (t+3)*s),
    (690, 421, 269, lambda t: 138*(t+1), lambda t, n, x: t+1, lambda t, n, x: 23*n,
     lambda t: 59*t+36, lambda t, n, x, s: 138*n*s, lambda t, n, x, s: 6*(t+1)*s),
    (345, 31, 69, lambda t: 69*t+20, lambda t, n, x: 1, lambda t, n, x: n*x,
     lambda t: 345*t*t+131*t+9, lambda t, n, x, s: n*x*s, lambda t, n, x, s: s),
    (115, 101, 14, lambda t: 23*(t+1), lambda t, n, x: t+1, lambda t, n, x: 23*n,
     lambda t: 189*t+166, lambda t, n, x, s: 23*n*s, lambda t, n, x, s: (t+1)*s),
    (690, 631, 59, lambda t: 138*(t+1), lambda t, n, x: t+1, lambda t, n, x: 23*n,
     lambda t: 269*t+246, lambda t, n, x, s: 138*n*s, lambda t, n, x, s: 6*(t+1)*s),
    (690, 241, 69, lambda t: 138*t+62, lambda t, n, x: 1, lambda t, n, x: 2*n,
     lambda t: 20*t+7, lambda t, n, x, s: n*x*s, lambda t, n, x, s: (69*t+31)*s),
    (2415, 841, 69, lambda t: 483*t+182, lambda t, n, x: 7, lambda t, n, x: n*(69*t+26),
     lambda t: 2415*t*t+1751*t+317, lambda t, n, x, s: n*(69*t+26)*s, lambda t, n, x, s: 7*s),
    (115, 106, 9, lambda t: 23*(t+1), lambda t, n, x: t+1, lambda t, n, x: 23*n,
     lambda t: 294*t+271, lambda t, n, x, s: 23*n*s, lambda t, n, x, s: (t+1)*s),
    (115, 61, 54, lambda t: 23*(t+1), lambda t, n, x: t+1, lambda t, n, x: 23*n,
     lambda t: 49*t+26, lambda t, n, x, s: 23*n*s, lambda t, n, x, s: (t+1)*s),
    (690, 361, 69, lambda t: 138*t+86, lambda t, n, x: 2, lambda t, n, x: n*(69*t+43),
     lambda t: 690*t*t+791*t+225, lambda t, n, x, s: n*(69*t+43)*s, lambda t, n, x, s: 2*s),
    (115, 86, 29, lambda t: 23*(t+1), lambda t, n, x: t+1, lambda t, n, x: n,
     lambda t: 4*t+3, lambda t, n, x, s: 23*n*s, lambda t, n, x, s: 23*(t+1)*s),
    (115, 41, 189, lambda t: 23*(t+2), lambda t, n, x: t+2, lambda t, n, x: 23*n,
     lambda t: 14*t+5, lambda t, n, x, s: 23*n*s, lambda t, n, x, s: (t+2)*s),
    (115, 111, 4, lambda t: 23*(t+1), lambda t, n, x: 1, lambda t, n, x: 23,
     lambda t: 6, lambda t, n, x, s: 138*n*(t+1), lambda t, n, x, s: 6*n*(t+1)),
    (115, 66, 49, lambda t: 23*(t+1), lambda t, n, x: t+1, lambda t, n, x: 23*n,
     lambda t: 54*t+31, lambda t, n, x, s: 23*n*s, lambda t, n, x, s: (t+1)*s),
    (690, 481, 69, lambda t: 138*t+110, lambda t, n, x: 2, lambda t, n, x: n,
     lambda t: 10*t+7, lambda t, n, x, s: n*(69*t+55)*s, lambda t, n, x, s: (138*t+110)*s),
    (115, 91, 24, lambda t: 23*(t+1), lambda t, n, x: 1, lambda t, n, x: 23,
     lambda t: 1, lambda t, n, x, s: 23*n*(t+1), lambda t, n, x, s: n*(t+1)),
]
# the table of Step 1: k -> (m, r)
T1 = {2: (390, 8581), 3: (30, 601), 5: (5, 51), 7: (30, 421), 8: (15, 31), 9: (5, 101), 10: (30, 631),
      11: (30, 241), 13: (105, 841), 14: (5, 106), 15: (5, 61), 16: (30, 361), 17: (5, 86), 18: (5, 41),
      19: (5, 111), 20: (5, 66), 21: (30, 481), 22: (5, 91)}

print("== A: brute force, independent of the proof ==")
cnt = 0
n = 1
while cnt < 8:
    n += 2730
    if n % 23 in EXCL:
        continue
    sol = solvable_bruteforce(n)
    print(n, "k =", n % 23, "->", sol, "ok" if sol and check(n, *sol) else "NO SOLUTION FOUND")
    assert sol and check(n, *sol)
    cnt += 1

print("== B: Step 1 covering over one full period 2730*23 (and three more) ==")
assert sorted(T1) == [k for k in range(23) if k not in EXCL and k != 0], "table does not list the 18 k"
assert len(C) == 18 and [(M, r) for (M, r, *_) in C] == [(23*T1[k][0], T1[k][1]) for k in sorted(T1)]
for k, (m, r) in T1.items():
    assert 2730 % m == 0 and gcd(m, 23) == 1 and r % 23 == k and r % m == 1 and 0 < r < 23*m, (k, m, r)
bad = []
seen = 0
for n in range(1, 4 * 2730 * 23 + 2, 2730):
    if n < 2 or n % 23 in EXCL:
        continue
    seen += 1
    k = n % 23
    if k == 0:
        continue
    m, r = T1[k]
    if n % (23 * m) != r:
        bad.append(n)
print("n checked:", seen, "not covered:", bad)
assert not bad

print("== C + D: each class by itself, t = 0..3000, all hypotheses of divisor-pair ==")
for (M, r, a, fx, fd1, fd2, fs, fy, fz) in C:
    assert 0 < r < M and r >= 2
    for t in range(0, 3001):
        n = M * t + r
        x = fx(t)
        assert 5 * x == n + a, (M, r, t, "5x != n+a")
        d1, d2 = fd1(t, n, x), fd2(t, n, x)
        assert d1 > 0 and d2 > 0 and (n * x) % d1 == 0 and (n * x) % d2 == 0, (M, r, t, "divisors")
        assert (d1 + d2) % a == 0, (M, r, t, "a | d1+d2")
        s = (d1 + d2) // a
        assert s == fs(t), (M, r, t, "s")
        y, z = fy(t, n, x, s), fz(t, n, x, s)
        assert y == (n * x // d1) * s and z == (n * x // d2) * s, (M, r, t, "y,z formulas")
        assert check(n, x, y, z), (M, r, t, "equation")
    # polynomial identity: both sides have degree <= 12 in t; 3001 integer points decide it.
print("all 18 classes: ok for t = 0..3000 (an identity of degree < 3001 in t, so for all t)")

print("== C': every n >= 2 in a class is M*t + r with t >= 0 (smallest member is r) ==")
for (M, r, *_rest) in C:
    members = [n for n in range(2, 3 * M) if n % M == r]
    assert members[0] == r

print("== E: Step 0 ==")
assert 5 * 5 * 58 * 6670 == 9671500 == 23 * (58 * 6670 + 5 * 6670 + 5 * 58)
assert 58 * 6670 == 386860 and 386860 + 33350 + 290 == 420500
for j in range(1, 5000):
    assert check(23 * j, 5 * j, 58 * j, 6670 * j)
print("23j solvable by (5j,58j,6670j) for j = 1..4999")

print("== F: what the 19 classes do with the excluded residues ==")
for k in sorted(EXCL):
    ns = [n for n in range(1, 2730 * 23 * 2, 2730) if n % 23 == k and n >= 2]
    hit = [n for n in ns if any(n % M == r for (M, r, *_x) in C)]
    print("k =", k, "members in two periods:", ns, "caught by one of the 18 classes:", hit)

print("== G: arithmetic quoted in the proof ==")
facts = [
    2730 == 2*3*5*7*13, 2730 == 5*546 == 15*182 == 30*91 == 105*26 == 390*7,
    8970 == 23*390, 690 == 23*30, 115 == 23*5, 345 == 23*15, 2415 == 23*105,
    8581 == 373*23+2 == 22*390+1, 601 == 26*23+3 == 20*30+1, 51 == 2*23+5 == 10*5+1,
    421 == 18*23+7 == 14*30+1, 31 == 23+8 == 2*15+1, 101 == 4*23+9 == 20*5+1,
    631 == 27*23+10 == 21*30+1, 241 == 10*23+11 == 8*30+1, 841 == 36*23+13 == 8*105+1,
    106 == 4*23+14 == 21*5+1, 61 == 2*23+15 == 12*5+1, 361 == 15*23+16 == 12*30+1,
    86 == 3*23+17 == 17*5+1, 41 == 23+18 == 8*5+1, 111 == 4*23+19 == 22*5+1,
    66 == 2*23+20 == 13*5+1, 481 == 20*23+21 == 16*30+1, 91 == 3*23+22 == 18*5+1,
    294*9 == 2646, 294*4 == 1176, 269*59 == 15871, 269*36 == 9684, 69*345 == 23805, 69*131 == 9039,
    69*9 == 621, 14*189 == 2646, 14*166 == 2324, 59*246 == 14514, 69*20 == 1380, 69*7 == 483,
    69*2415 == 166635, 69*1751 == 120819, 69*317 == 21873, 9*294 == 2646, 9*271 == 2439,
    54*49 == 2646, 54*26 == 1404, 69*690 == 47610, 69*791 == 54579, 69*225 == 15525,
    29*4 == 116, 29*3 == 87, 189*14 == 2646, 189*5 == 945, 49*54 == 2646, 49*31 == 1519,
    2415*26 == 62790, 841*69 == 58029, 841*26 == 21866, 690*43 == 29670, 361*69 == 24909, 361*43 == 15523,
    345*20 == 6900, 31*69 == 2139, 31*20 == 620, 23*51 == 1173, 23*421 == 9683, 23*101 == 2323,
    23*631 == 14513, 23*106 == 2438, 23*61 == 1403, 23*41 == 943, 23*66 == 1518,
]
assert all(facts), [i for i, f in enumerate(facts) if not f]
print(len(facts), "arithmetic facts: all true")
