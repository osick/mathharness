# Sanity checks for Statement 14 (session 3): the identities used in the positivity argument,
# tested with random rationals, and an illustration of Lemma B (gcd of polynomial values).
from fractions import Fraction as F
from math import gcd
import random

random.seed(1)


def rnd():
    return F(random.randint(1, 30), random.randint(1, 30))


ok = 0
for _ in range(20000):
    b, c, d, n = rnd(), rnd(), rnd(), rnd()
    # type I: k = 5bcd - n, e = (1 + 5b^2 d)/k, a = ce - b  =>  5abd = ne + 1 and a k = c + b n
    k = 5 * b * c * d - n
    if k != 0:
        e = (1 + 5 * b * b * d) / k
        a = c * e - b
        assert 5 * a * b * d == n * e + 1
        assert a * k == c + b * n
        x, y, z = a * b * d * n, a * c * d, b * c * d
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
        ok += 1
    # type II: m = 5bcd - 1, e = (n + 5b^2 d)/m, a = ce - b  =>  5abd = n + e and a m = c n + b
    m = 5 * b * c * d - 1
    if m != 0:
        e = (n + 5 * b * b * d) / m
        a = c * e - b
        assert 5 * a * b * d == n + e
        assert a * m == c * n + b
        x, y, z = a * b * d, a * c * d * n, b * c * d * n
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
        ok += 1
print("identities ok", ok)

# Lemma B illustration: u = G*A, v = G*B with G = t^2+1, A = 3t+2, B = 5t+1 (resultant of A, B is 7):
# gcd(u(t), v(t)) / G(t) takes only the values 1 and 7.
vals = set()
for t in range(1, 5000):
    u = (t * t + 1) * (3 * t + 2)
    v = (t * t + 1) * (5 * t + 1)
    vals.add(F(gcd(u, v), t * t + 1))
print("gcd/G values:", sorted(vals))

# The seven shapes of Statement 11 at t = 0: every parameter is positive for n >= 0 (checked on random
# positive rational constants; n ranges over [0, 30]).
cnt = 0
for _ in range(20000):
    n = F(random.randint(0, 30), random.randint(1, 30))
    a, b, c, d, e, k = rnd(), rnd(), rnd(), rnd(), rnd(), rnd()
    # 1: a b c e const, d = (n+e)/(5ab)
    assert (n + e) / (5 * a * b) > 0
    # 2: b c d const with 5bcd > 1
    m = 5 * b * c * d - 1
    if m > 0:
        assert (c * n + b) / m > 0 and (n + 5 * b * b * d) / m > 0
    # 3: b d e const
    a3 = (n + e) / (5 * b * d)
    assert a3 > 0 and (a3 + b) / e > 0
    # 4: a b c e const
    assert (n * e + 1) / (5 * a * b) > 0
    # 5: b c k const (k > 0)
    d5 = (n + k) / (5 * b * c)
    e5 = (1 + 5 * b * b * d5) / k
    a5 = c * e5 - b
    assert d5 > 0 and e5 > 0 and a5 > 0 and a5 == (c + b * n) / k
    # 6: b d k const (k > 0), e = (1+5b^2 d)/k
    e6 = (1 + 5 * b * b * d) / k
    c6 = (n + k) / (5 * b * d)
    a6 = c6 * e6 - b
    assert c6 > 0 and a6 > 0 and a6 == (c6 + b * n) / k
    # 7: c d k const (k > 0)
    b7 = (n + k) / (5 * c * d)
    e7 = (1 + 5 * b7 * b7 * d) / k
    a7 = c * e7 - b7
    assert b7 > 0 and e7 > 0 and a7 > 0 and a7 == (c + b7 * n) / k
    cnt += 1
print("positivity ok", cnt)
