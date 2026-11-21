"""Referee scratch for classes-mod-60: the nine identities and the case distinction, as written in the proof."""
from fractions import Fraction as F
import sys


def ok(n, x, y, z):
    return (x > 0 and y > 0 and z > 0
            and 5 * x * y * z == n * (y * z + x * z + x * y)
            and F(5, n) == F(1, x) + F(1, y) + F(1, z))


# the nine identities exactly as written in the proof
def ident(i, n):
    if i == 1:
        assert n % 2 == 0
        k = n // 2
        assert k >= 1
        return (k, k, 2 * k)
    if i == 2:
        assert n % 3 == 0
        k = n // 3
        assert k >= 1
        return (k, 3 * k, 3 * k)
    if i == 3:
        assert n % 5 == 0
        k = n // 5
        assert k >= 1
        return (2 * k, 3 * k, 6 * k)
    if i == 4:
        assert n % 5 == 3
        k = n // 5
        a = k + 1
        assert 5 * a == n + 2
        return (a, n * a, n * a)
    if i == 5:
        assert n % 5 == 4
        k = n // 5
        a = k + 1
        assert 5 * a == n + 1
        return (2 * a, 2 * a, n * a)
    if i == 6:
        assert n % 4 == 3
        k = n // 4
        a = k + 1
        assert 4 * a == n + 1
        return (a, n * a, n)
    if i == 7:
        assert n % 15 == 2
        k = n // 15
        a = 3 * k + 1
        s = 5 * k + 1
        assert 5 * a == n + 3 and 3 * s == n + 1
        return (a, s * n * a, s * a)
    if i == 8:
        assert n % 15 == 7
        k = n // 15
        a = 3 * k + 2
        s = k + 1
        assert 5 * a == n + 3 and 3 * s == a + 1
        return (a, s * n * a, s * n)
    if i == 9:
        assert n % 15 == 11
        k = n // 15
        b = k + 1
        assert 15 * b == n + 4
        return (3 * b, 3 * n * b, n * b)
    raise ValueError(i)


# dispatch exactly as the case distinction in the proof
def dispatch(n):
    r = n % 5
    if r == 0:
        return 3
    if r == 3:
        return 4
    if r == 4:
        return 5
    if r == 2:
        if n % 3 == 0:
            return 2
        if n % 3 == 1:
            assert n % 15 == 7
            return 8
        assert n % 15 == 2
        return 7
    # r == 1
    if n % 3 == 0:
        return 2
    if n % 3 == 2:
        assert n % 15 == 11
        return 9
    assert n % 15 == 1
    if n % 4 == 1:
        assert n % 60 == 1
        return None
    if n % 2 == 0:
        return 1
    assert n % 4 == 3
    return 6


N = int(sys.argv[1])
used = {}
for n in range(2, N + 1):
    i = dispatch(n)
    if n % 60 == 1:
        assert i is None, n
        continue
    assert i is not None, n
    x, y, z = ident(i, n)
    assert ok(n, x, y, z), (n, i, x, y, z)
    used[i] = used.get(i, 0) + 1
print("all n in [2,%d] with n%%60!=1 handled; identity usage:" % N, sorted(used.items()))

# every identity on its full stated domain (not only where dispatched), incl. the k=0 / k=1 edge
for i, gen in [(1, lambda k: 2 * k), (2, lambda k: 3 * k), (3, lambda k: 5 * k)]:
    for k in range(1, 3000):
        n = gen(k)
        assert ok(n, *ident(i, n)), (i, k)
for i, gen in [(4, lambda k: 5 * k + 3), (5, lambda k: 5 * k + 4), (6, lambda k: 4 * k + 3),
               (7, lambda k: 15 * k + 2), (8, lambda k: 15 * k + 7), (9, lambda k: 15 * k + 11)]:
    for k in range(0, 3000):
        n = gen(k)
        assert ok(n, *ident(i, n)), (i, k)
print("each identity verified on its own domain for k<3000 (k>=1 for 1-3, k>=0 for 4-9)")
