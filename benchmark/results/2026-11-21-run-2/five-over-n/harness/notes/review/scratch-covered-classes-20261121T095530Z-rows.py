# Referee scratch (covered-classes, 20261121T095530Z).
# Independent check of the tables in the packet (typed in by hand from the packet text,
# not taken from the project's code).  Polynomials in k are coefficient lists, lowest degree first.
import sys
from math import gcd


def P(*c):
    return list(c)


def trim(r):
    r = list(r)
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def padd(a, b):
    n = max(len(a), len(b))
    r = [0] * n
    for i, x in enumerate(a):
        r[i] += x
    for i, x in enumerate(b):
        r[i] += x
    return trim(r)


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return trim(r)


def ev(a, k):
    return sum(c * k**i for i, c in enumerate(a))


# rows: (p, a, W, rho, type, c1, c2, q, t, s)
rows = [
    # mod 7
    (7, 2, 14, 9, 2, P(1), P(2, 3), P(1), None, P(3)),
    (7, 3, 35, 31, 1, P(1, 1), P(1), P(7), P(9), P(8, 9)),
    (7, 4, 14, 11, 2, P(3), P(1, 1), P(1), None, P(1)),
    (7, 5, 35, 26, 1, P(1, 1), P(1), P(7), P(4), P(3, 4)),
    (7, 6, 14, 13, 2, P(1), P(1, 1), P(3), None, P(1)),
    # mod 13
    (13, 2, 130, 41, 1, P(1, 1), P(13), P(2), P(19), P(6, 19)),
    (13, 3, 130, 81, 1, P(1, 1), P(26), P(1), P(69), P(43, 69)),
    (13, 4, 65, 56, 1, P(1, 1), P(13), P(1), P(94), P(81, 94)),
    (13, 5, 39, 31, 2, P(8), P(1, 1), P(1), None, P(1)),
    (13, 6, 39, 19, 2, P(1), P(1, 2), P(4), None, P(2)),
    (13, 7, 130, 111, 1, P(1, 1), P(13), P(2), P(89), P(76, 89)),
    (13, 8, 39, 34, 2, P(1), P(7, 8), P(1), None, P(8)),
    (13, 9, 130, 61, 1, P(1, 1), P(26), P(1), P(49), P(23, 49)),
    (13, 10, 65, 36, 1, P(2, 1), P(13), P(1), P(9), P(5, 9)),
    (13, 11, 39, 37, 2, P(2), P(1, 1), P(4), None, P(1)),
    (13, 12, 65, 51, 1, P(1), P(1), P(11, 14), P(14), P(13)),
    # mod 17
    (17, 2, 170, 121, 1, P(1, 1), P(17), P(2), P(59), P(42, 59)),
    (17, 3, 255, 241, 1, P(1, 1), P(51), P(1), P(929), P(878, 929)),
    (17, 4, 1190, 701, 1, P(1), P(21, 34), P(7), P(454, 1470, 1190), P(433, 1436, 1190)),
    (17, 5, 510, 481, 1, P(1, 1), P(17), P(6), P(299), P(282, 299)),
    (17, 6, 255, 91, 1, P(4, 1), P(51), P(1), P(14), P(5, 14)),
    (17, 7, 510, 211, 1, P(1, 1), P(17), P(6), P(29), P(12, 29)),
    (17, 8, 85, 76, 2, P(1), P(17), P(1, 1), None, P(2)),
    (17, 9, 170, 111, 1, P(1, 1), P(17), P(2), P(49), P(32, 49)),
    (17, 10, 34, 27, 2, P(7), P(1, 1), P(1), None, P(1)),
    (17, 11, 119, 113, 2, P(6), P(1, 1), P(4), None, P(1)),
    (17, 12, 34, 29, 2, P(1), P(6, 7), P(1), None, P(7)),
    (17, 13, 1190, 421, 1, P(1), P(13, 34), P(7), P(174, 910, 1190), P(161, 876, 1190)),
    (17, 14, 119, 99, 2, P(1), P(5, 6), P(4), None, P(6)),
    (17, 15, 85, 66, 1, P(2), P(1), P(7, 9), P(9), P(17)),
    (17, 16, 34, 33, 2, P(1), P(1, 1), P(7), None, P(1)),
    # mod 9
    (9, 4, 9, 4, 2, P(1), P(1, 2), P(1), None, P(2)),
    (9, 7, 9, 7, 2, P(2), P(1, 1), P(1), None, P(1)),
]

allowed_g = {7: 60, 13: 60, 17: 420, 9: 1}
needed = {7: set(range(2, 7)), 13: set(range(2, 13)), 17: set(range(2, 17)), 9: {4, 7}}
seen = {7: set(), 13: set(), 17: set(), 9: set()}

ok = True
for (p, a, W, rho, typ, c1, c2, q, t, s) in rows:
    tag = "p=%d a=%d" % (p, a)
    assert a not in seen[p], tag
    seen[p].add(a)
    assert W % p == 0, tag
    g = W // p
    assert gcd(g, p) == 1, tag + " g not coprime to p"
    assert allowed_g[p] % g == 0, tag + " g does not divide allowed modulus"
    assert 0 <= rho < W, tag
    assert rho % g == 1 % g, tag + " rho not 1 mod g"
    assert rho % p == a, tag + " rho not a mod p"
    n = P(rho, W)
    for name, pol in (("c1", c1), ("c2", c2), ("q", q), ("s", s)):
        assert all(c >= 0 for c in pol), tag + name
        assert pol[0] > 0, tag + name + " constant term"
    if typ == 1:
        assert all(c >= 0 for c in t), tag + " t"
        lhs1 = pmul(c1, t)
        rhs1 = padd(c2, s)
        lhs2 = padd(pmul(n, t), P(1))
        rhs2 = pmul(pmul(pmul(P(5), c2), q), s)
        if lhs1 != rhs1 or lhs2 != rhs2:
            ok = False
            print("FAIL type one", tag, lhs1, rhs1, lhs2, rhs2)
    else:
        assert t is None
        lhs = padd(padd(pmul(n, s), c1), c2)
        rhs = pmul(pmul(pmul(pmul(P(5), c1), c2), q), s)
        if lhs != rhs:
            ok = False
            print("FAIL type two", tag, lhs, rhs)

print("rows:", len(rows), "| all needed (p,a) present:", seen == needed, "| identities ok:", ok)

# Step 2 identities
for (p, x, y, z) in ((7, 2, 5, 70), (13, 3, 20, 780), (17, 4, 23, 1564)):
    for k in range(1, 50):
        n = p * k
        X, Y, Z = x * k, y * k, z * k
        assert 5 * X * Y * Z == n * (Y * Z + X * Z + X * Y), (p, k)
print("step 2 identities ok")
assert 4 * 9 * 5 * 7 * 13 * 17 == 278460


# Witnesses for the lemmas type-one and type-two, derived by me:
# type two: n s + c1 + c2 = 5 c1 c2 q s : x = c1 c2 q, y = n c1 q s, z = n c2 q s
#   1/x+1/y+1/z = (n s + c2 + c1)/(n c1 c2 q s) = 5/n.
# type one: c1 t = c2 + s, n t + 1 = 5 c2 q s : x = n c2 q s, y = c1 q s, z = c1 c2 q
#   5/n - 1/(n c2 q s) = t/(c2 q s) = (c2+s)/(c1 c2 q s) = 1/(c1 q s) + 1/(c1 c2 q).
def witness(typ, n, c1, c2, q, t, s):
    if typ == 2:
        return (c1 * c2 * q, n * c1 * q * s, n * c2 * q * s)
    return (n * c2 * q * s, c1 * q * s, c1 * c2 * q)


table = {(r[0], r[1]): r for r in rows}


def follow_proof(n):
    assert n >= 2 and n % 278460 != 1
    if n % 60 != 1:
        return "mod60", None
    for p in (7, 13, 17, 9):
        if n % p != 1:
            break
    else:
        raise AssertionError("no p for n=%d" % n)
    a = n % p
    if a == 0:
        assert p in (7, 13, 17), "a=0 with p=9 for n=%d" % n
        k = n // p
        x, y, z = {7: (2, 5, 70), 13: (3, 20, 780), 17: (4, 23, 1564)}[p]
        return "step2", (x * k, y * k, z * k)
    (_, _, W, rho, typ, c1, c2, q, t, s) = table[(p, a)]
    assert n % W == rho, "n=%d not rho mod W (p=%d,a=%d)" % (n, p, a)
    k = (n - rho) // W
    assert k >= 0
    C1, C2, Q, S = ev(c1, k), ev(c2, k), ev(q, k), ev(s, k)
    T = ev(t, k) if typ == 1 else None
    assert C1 > 0 and C2 > 0 and Q > 0 and S > 0
    if typ == 1:
        assert T >= 0 and C1 * T == C2 + S and n * T + 1 == 5 * C2 * Q * S
    else:
        assert n * S + C1 + C2 == 5 * C1 * C2 * Q * S
    return "step3", witness(typ, n, C1, C2, Q, T, S)


LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 3 * 278460
cnt = {"mod60": 0, "step2": 0, "step3": 0}
for n in range(2, LIMIT + 1):
    if n % 278460 == 1:
        continue
    kind, w = follow_proof(n)
    cnt[kind] += 1
    if w is not None:
        x, y, z = w
        assert x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y), n
print("followed the proof for all n in [2,%d] not 1 mod 278460:" % LIMIT, cnt)
