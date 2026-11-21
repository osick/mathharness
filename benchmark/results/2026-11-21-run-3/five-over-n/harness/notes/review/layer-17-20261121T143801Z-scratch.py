"""Referee scratch for layer-17 (written by the referee, independent of code/check_layer17.py).

A. Step 1: the table, and an exhaustive pass over three full periods of 3570.
B. Step 2: every identity of the proof as an identity of integer polynomials in t (own polynomial
   arithmetic, no computer algebra), plus the hypotheses of the divisor-pair lemma.
C. Refutation attempt 1: an independent search (not the proof's formulas) for 5/n = 1/x+1/y+1/z
   for every n of the statement below a bound; reports any n for which no triple exists.
D. Refutation attempt 2: the proof's triples, in exact integers, for every n >= 2 in each of the
   fifteen classes below a bound (t = 0 included), with the positivity and integrality claims.
E. The Lean parity split table.
"""
import sys
from math import gcd, isqrt


# ---------- polynomials in t with integer coefficients: tuples, lowest degree first ----------
def P(*c):
    c = list(c)
    while c and c[-1] == 0:
        c.pop()
    return tuple(c)


def add(p, q):
    n = max(len(p), len(q))
    return P(*[(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def mul(p, q):
    if not p or not q:
        return P()
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return P(*r)


def sc(k, p):
    return P(*[k * a for a in p])


def ev(p, t):
    v = 0
    for a in reversed(p):
        v = v * t + a
    return v


def prod(*ps):
    r = P(1)
    for p in ps:
        r = mul(r, p)
    return r


T = P(0, 1)
ONE = P(1)


def lin(a, b):  # a*t + b
    return P(b, a)


fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)
        print("FAIL:", msg)


# ---------- A. Step 1 ----------
table = {  # k: (m, r)
    2: (10, 121), 3: (15, 241), 4: (70, 701), 5: (30, 481), 6: (15, 91), 7: (30, 211), 8: (5, 76),
    9: (10, 111), 10: (35, 316), 11: (210, 2731), 12: (5, 46), 13: (70, 421), 14: (70, 1051),
    15: (10, 151), 16: (5, 16),
}
claimed_classes = [(170, 121), (255, 241), (1190, 701), (510, 481), (255, 91), (510, 211), (85, 76),
                   (170, 111), (595, 316), (3570, 2731), (85, 46), (1190, 421), (1190, 1051),
                   (170, 151), (85, 16)]
check(sorted(table) == list(range(2, 17)), "table covers k = 2..16")
got = []
for k, (m, r) in sorted(table.items()):
    check(210 % m == 0, f"k={k}: m={m} divides 210")
    check(gcd(m, 17) == 1, f"k={k}: gcd(m,17)=1")
    check(r % 17 == k, f"k={k}: r={r} = k mod 17")
    check(r % m == 1, f"k={k}: r={r} = 1 mod m")
    check(0 < r < 17 * m, f"k={k}: 0 < r < 17m")
    got.append((17 * m, r))
check(got == claimed_classes, "the fifteen classes are those listed, in order")
cnt = 0
for n in range(0, 3 * 3570 + 5):
    if n >= 2 and n % 210 == 1 and n % 17 not in (0, 1):
        cnt += 1
        m, r = table[n % 17]
        check(n % (17 * m) == r, f"n={n} in class {r} mod {17*m}")
check(cnt == 45, f"15 residues per period of 3570, 45 in three periods (got {cnt})")
# hypotheses exclude nothing they should not, and n=1 is the only n<2 with n%210==1
check([n for n in range(0, 2) if n % 210 == 1 and n % 17 not in (0, 1)] == [], "no n<2 in scope")
print("A done: Step 1 table and exhaustive pass over 3 periods")

# ---------- B. Step 2: polynomial identities ----------
# class -> (M, r, a, x, d1, e1, d2, e2, twice_s) with n*x = d1*e1 = d2*e2 and 2*(d1+d2) = a*twice_s
def cls(M, r, a, x, d1, e1, d2, e2, s2):
    return dict(M=M, r=r, a=a, n=lin(M, r), x=x, d1=d1, e1=e1, d2=d2, e2=e2, s2=s2)


def N(M, r):
    return lin(M, r)


C = [
    cls(170, 121, 49, sc(34, lin(1, 1)), lin(1, 1), sc(34, N(170, 121)), sc(17, N(170, 121)),
        sc(2, lin(1, 1)), sc(2, lin(59, 42))),
    cls(255, 241, 14, sc(51, lin(1, 1)), lin(1, 1), sc(51, N(255, 241)), sc(51, N(255, 241)),
        lin(1, 1), sc(2, lin(929, 878))),
    cls(1190, 701, 34, lin(238, 147), ONE, mul(N(1190, 701), lin(238, 147)),
        mul(N(1190, 701), lin(34, 21)), P(7), sc(2, P(433, 1436, 1190))),
    cls(510, 481, 29, sc(102, lin(1, 1)), lin(1, 1), sc(102, N(510, 481)), sc(17, N(510, 481)),
        sc(6, lin(1, 1)), sc(2, lin(299, 282))),
    cls(255, 91, 929, sc(51, lin(1, 4)), lin(1, 4), sc(51, N(255, 91)), sc(51, N(255, 91)),
        lin(1, 4), sc(2, lin(14, 5))),
    cls(510, 211, 299, sc(102, lin(1, 1)), lin(1, 1), sc(102, N(510, 211)), sc(17, N(510, 211)),
        sc(6, lin(1, 1)), sc(2, lin(29, 12))),
    cls(85, 76, 9, sc(17, lin(1, 1)), ONE, mul(N(85, 76), sc(17, lin(1, 1))), P(17),
        mul(N(85, 76), lin(1, 1)), P(4)),
    cls(170, 111, 59, sc(34, lin(1, 1)), lin(1, 1), sc(34, N(170, 111)), sc(17, N(170, 111)),
        sc(2, lin(1, 1)), sc(2, lin(49, 32))),
    cls(595, 316, 34, lin(119, 70), mul(N(595, 316), lin(17, 10)), P(7), lin(119, 70), N(595, 316),
        mul(lin(17, 10), lin(35, 19))),
    cls(3570, 2731, 119, lin(714, 570), N(3570, 2731), lin(714, 570), P(6),
        mul(N(3570, 2731), lin(119, 95)), sc(2, lin(30, 23))),
    cls(85, 46, 34, lin(17, 16), N(85, 46), lin(17, 16), mul(N(85, 46), lin(17, 16)), ONE,
        mul(N(85, 46), lin(1, 1))),
    cls(1190, 421, 34, lin(238, 91), ONE, mul(N(1190, 421), lin(238, 91)),
        mul(N(1190, 421), lin(34, 13)), P(7), sc(2, P(161, 876, 1190))),
    cls(1190, 1051, 119, lin(238, 234), lin(119, 117), sc(2, N(1190, 1051)), P(2),
        mul(N(1190, 1051), lin(119, 117)), sc(2, lin(1, 1))),
    cls(170, 151, 19, sc(34, lin(1, 1)), lin(1, 1), sc(34, N(170, 151)), N(170, 151),
        sc(34, lin(1, 1)), sc(2, lin(9, 8))),
    cls(85, 16, 34, lin(17, 10), lin(17, 10), N(85, 16), mul(N(85, 16), lin(17, 10)), ONE,
        mul(lin(17, 10), lin(5, 1))),
]
check([(c["M"], c["r"]) for c in C] == claimed_classes, "B covers the fifteen classes, in order")
for c in C:
    tag = f"{c['r']} mod {c['M']}"
    n, x, a = c["n"], c["x"], c["a"]
    check(0 < c["r"] < c["M"], f"{tag}: 0<r<M")
    check(sc(5, x) == add(n, P(a)), f"{tag}: 5x = n + a")
    nx = mul(n, x)
    check(mul(c["d1"], c["e1"]) == nx, f"{tag}: d1 | nx with cofactor e1")
    check(mul(c["d2"], c["e2"]) == nx, f"{tag}: d2 | nx with cofactor e2")
    check(sc(2, add(c["d1"], c["d2"])) == sc(a, c["s2"]), f"{tag}: 2(d1+d2) = a * (2s)")
    # the equation, with Y = 2y = e1*(2s), Z = 2z = e2*(2s):  5 x Y Z = n (Y Z + 2 x Z + 2 x Y)
    Y, Z = mul(c["e1"], c["s2"]), mul(c["e2"], c["s2"])
    lhs = sc(5, prod(x, Y, Z))
    rhs = mul(n, add(mul(Y, Z), add(sc(2, mul(x, Z)), sc(2, mul(x, Y)))))
    check(lhs == rhs, f"{tag}: 5xyz = n(yz+xz+xy) as polynomials (cleared of the 2)")
    # all coefficients of x, d1, d2, e1, e2, s2 are >= 0 with positive constant term => positive for t>=0
    for nm in ("x", "d1", "d2", "e1", "e2", "s2", "n"):
        p = c[nm]
        check(all(co >= 0 for co in p) and p[0] > 0, f"{tag}: {nm} has coefficients >=0, constant >0")
print("B done: polynomial identities and divisor-pair hypotheses for the fifteen classes")


# ---------- C. independent search ----------
def factorize(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def divisors_of_square(q):
    ds = [1]
    for p, e in factorize(q).items():
        ds = [d * p ** i for d in ds for i in range(2 * e + 1)]
    return ds


def two_units(p, q):
    """some (y, z) of positive integers with p/q = 1/y + 1/z, or None; (py-q)(pz-q) = q^2."""
    g = gcd(p, q)
    p, q = p // g, q // g
    for d in divisors_of_square(q):
        if (d + q) % p == 0 and (q * q // d + q) % p == 0:
            return (d + q) // p, (q * q // d + q) // p
    return None


def search(n):
    """independent search: x with n/5 < x <= 3n/5, then two unit fractions for 5/n - 1/x."""
    x = n // 5 + 1
    while 5 * x <= 3 * n:
        p, q = 5 * x - n, n * x
        yz = two_units(p, q)
        if yz:
            y, z = yz
            assert x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)
            return x, y, z
        x += 1
    return None


BOUND_C = 60000
scope = [n for n in range(2, BOUND_C) if n % 210 == 1 and n % 17 not in (0, 1)]
unsolved = [n for n in scope if search(n) is None]
print(f"C done: {len(scope)} n of the statement below {BOUND_C}; independent search fails for: {unsolved}")
check(unsolved == [], "independent search finds a triple for every n in scope below the bound")
BOUND_C2 = 6000
inclass = [n for n in range(2, BOUND_C2) if any(n % M == r for M, r in claimed_classes)]
unsolved2 = [n for n in inclass if search(n) is None]
print(f"C2 done: {len(inclass)} n >= 2 in the fifteen classes below {BOUND_C2}; search fails for: {unsolved2}")
check(unsolved2 == [], "independent search finds a triple for every n in the 15 classes below bound")

# ---------- D. the proof's triples in exact integers ----------
BOUND_D = 2_000_000
tested = 0
for c in C:
    M, r, a = c["M"], c["r"], c["a"]
    tag = f"{r} mod {M}"
    n = r
    t = 0
    while n < BOUND_D:
        assert n >= 2 and n % M == r and (n - r) // M == t
        x = ev(c["x"], t)
        d1, d2 = ev(c["d1"], t), ev(c["d2"], t)
        ok = x > 0 and d1 > 0 and d2 > 0 and 5 * x == n + a
        ok = ok and (n * x) % d1 == 0 and (n * x) % d2 == 0 and (d1 + d2) % a == 0
        if ok:
            s = (d1 + d2) // a
            y, z = (n * x // d1) * s, (n * x // d2) * s
            ok = s > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)
            ok = ok and 2 * s == ev(c["s2"], t)
        if not ok:
            check(False, f"{tag}: triple fails at n={n} (t={t})")
            break
        tested += 1
        t += 1
        n += M
print(f"D done: the proof's triples hold in exact integers for all {tested} n >= 2 in the classes below {BOUND_D}")

# the summary table of the proof (y and z columns), as polynomials, against (nx/d1)s and (nx/d2)s
summary = {  # (M, r): (2y, 2z) written as in the summary table, with s2 = 2s
    (170, 121): lambda c: (sc(34, mul(c["n"], c["s2"])), sc(2, mul(lin(1, 1), c["s2"]))),
    (255, 241): lambda c: (sc(51, mul(c["n"], c["s2"])), mul(lin(1, 1), c["s2"])),
    (1190, 701): lambda c: (prod(c["n"], c["x"], c["s2"]), sc(7, c["s2"])),
    (510, 481): lambda c: (sc(102, mul(c["n"], c["s2"])), sc(6, mul(lin(1, 1), c["s2"]))),
    (255, 91): lambda c: (sc(51, mul(c["n"], c["s2"])), mul(lin(1, 4), c["s2"])),
    (510, 211): lambda c: (sc(102, mul(c["n"], c["s2"])), sc(6, mul(lin(1, 1), c["s2"]))),
    (85, 76): lambda c: (sc(2 * 34, mul(c["n"], lin(1, 1))), sc(2 * 2, mul(c["n"], lin(1, 1)))),
    (170, 111): lambda c: (sc(34, mul(c["n"], c["s2"])), sc(2, mul(lin(1, 1), c["s2"]))),
    (595, 316): lambda c: (sc(7, c["s2"]), mul(c["n"], c["s2"])),
    (3570, 2731): lambda c: (mul(c["x"], c["s2"]), prod(c["n"], lin(119, 95), c["s2"])),
    (85, 46): lambda c: (mul(c["x"], c["s2"]), c["s2"]),
    (1190, 421): lambda c: (prod(c["n"], c["x"], c["s2"]), sc(7, c["s2"])),
    (1190, 1051): lambda c: (sc(2 * 2, mul(c["n"], lin(1, 1))), sc(2, prod(c["n"], lin(119, 117), lin(1, 1)))),
    (170, 151): lambda c: (sc(34, mul(c["n"], c["s2"])), sc(34, mul(lin(1, 1), c["s2"]))),
    (85, 16): lambda c: (mul(c["n"], c["s2"]), c["s2"]),
}
for c in C:
    Y, Z = mul(c["e1"], c["s2"]), mul(c["e2"], c["s2"])
    y2, z2 = summary[(c["M"], c["r"])](c)
    check((Y, Z) == (y2, z2), f"{c['r']} mod {c['M']}: y, z of the summary table = (nx/d1)s, (nx/d2)s")
print("D2 done: the y and z columns of the summary table agree with the divisor-pair formulas")


# ---------- E. the Lean parity split (polynomials in u) ----------
def subst(p, a, b):  # p(a*u + b)
    r = P()
    for co in reversed(p):
        r = add(mul(r, lin(a, b)), P(co))
    return r


lean_split = [  # (M, r, parity, n(u), x(u), s(u), y-rule, z-rule)
    (595, 316, 0, lin(1190, 316), lin(238, 70), mul(lin(17, 5), lin(70, 19))),
    (595, 316, 1, lin(1190, 911), lin(238, 189), mul(lin(34, 27), lin(35, 27))),
    (85, 46, 0, lin(170, 46), lin(34, 16), mul(lin(85, 23), lin(2, 1))),
    (85, 46, 1, lin(170, 131), lin(34, 33), mul(lin(170, 131), lin(1, 1))),
    (85, 16, 0, lin(170, 16), lin(34, 10), mul(lin(17, 5), lin(10, 1))),
    (85, 16, 1, lin(170, 101), lin(34, 27), mul(lin(34, 27), lin(5, 3))),
]
byclass = {(c["M"], c["r"]): c for c in C}
for M, r, par, nu, xu, su in lean_split:
    c = byclass[(M, r)]
    tag = f"{r} mod {M}, t = 2u+{par}"
    check(subst(c["n"], 2, par) == nu, f"{tag}: n(u)")
    check(subst(c["x"], 2, par) == xu, f"{tag}: x(u)")
    check(subst(c["s2"], 2, par) == sc(2, su), f"{tag}: s(u) = s(t)")
    if (M, r) == (595, 316):
        y, z = sc(7, su), mul(nu, su)
    elif (M, r) == (85, 46):
        y, z = mul(xu, su), su
    else:
        y, z = mul(nu, su), su
    check(sc(5, prod(xu, y, z)) == mul(nu, add(mul(y, z), add(mul(xu, z), mul(xu, y)))),
          f"{tag}: 5xyz = n(yz+xz+xy) as polynomials in u")
print("E done: the Lean parity-split table")

print()
print("ALL CHECKS PASSED" if not fails else f"{len(fails)} CHECK(S) FAILED")
sys.exit(1 if fails else 0)
