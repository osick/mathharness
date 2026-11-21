"""Referee's own checks for layer-13.  Written from the statement and the proof text only.

A. Step 1 (the eleven classes): exhaustive over the residues modulo lcm = 2730 * 7 * ... (see below).
B. Step 2: every identity of the proof as an identity of polynomials in t (exact coefficient arithmetic),
   and positivity for t >= 0.
C. Step 2 numerically, with exact fractions, for t = 0 .. 2000 in each class.
D. An independent search (it does not use the triples of the proof) for a solution of
   5/n = 1/x + 1/y + 1/z for every n <= BOUND as in the statement: an attempt to find a counterexample.
E. Is the statement vacuous, and are the hypotheses needed for the *method* (not for the truth)?
"""
from fractions import Fraction
from math import gcd, lcm
import sys

fails = 0


def check(cond, msg):
    global fails
    if not cond:
        fails += 1
        print("FAIL:", msg)


# ---------------------------------------------------------------- polynomials in t, integer coefficients
class P:
    def __init__(self, *c):
        c = list(c)
        while c and c[-1] == 0:
            c.pop()
        self.c = c  # c[i] is the coefficient of t^i

    @staticmethod
    def of(v):
        return v if isinstance(v, P) else P(v)

    def __add__(self, o):
        o = P.of(o)
        m = max(len(self.c), len(o.c))
        a = self.c + [0] * (m - len(self.c))
        b = o.c + [0] * (m - len(o.c))
        return P(*[u + v for u, v in zip(a, b)])

    __radd__ = __add__

    def __mul__(self, o):
        o = P.of(o)
        if not self.c or not o.c:
            return P()
        r = [0] * (len(self.c) + len(o.c) - 1)
        for i, u in enumerate(self.c):
            for j, v in enumerate(o.c):
                r[i + j] += u * v
        return P(*r)

    __rmul__ = __mul__

    def __eq__(self, o):
        return self.c == P.of(o).c

    def __call__(self, t):
        return sum(c * t ** i for i, c in enumerate(self.c))

    def positive_for_t_ge_0(self):
        # sufficient: all coefficients >= 0 and the constant coefficient > 0
        return bool(self.c) and self.c[0] > 0 and all(c >= 0 for c in self.c)

    def __repr__(self):
        return "P" + repr(tuple(self.c))


T = P(0, 1)

# ---------------------------------------------------------------- the data, typed in from the proof text
# k = n mod 13, m, r, M as in the table of Step 1
STEP1 = {
    2: (10, 41, 130),
    3: (10, 81, 130),
    4: (5, 56, 65),
    5: (35, 421, 455),
    6: (30, 331, 390),
    7: (10, 111, 130),
    8: (15, 151, 195),
    9: (10, 61, 130),
    10: (5, 36, 65),
    11: (30, 271, 390),
    12: (5, 51, 65),
}


# Step 2, per class (M, r): a, x, d1, e1 = nx/d1, d2, e2 = nx/d2, s, and the y, z the proof prints.
def step2(M, r):
    n = M * T + r
    t1 = T + 1
    if (M, r) == (130, 41):
        a, x = 89, 26 * t1
        d1, e1, d2, e2, s = t1, 26 * n, 13 * n, 2 * t1, 19 * T + 6
        y, z = 26 * n * s, 2 * t1 * s
    elif (M, r) == (130, 81):
        a, x = 49, 26 * t1
        d1, e1, d2, e2, s = t1, 26 * n, 26 * n, t1, 69 * T + 43
        y, z = 26 * n * s, t1 * s
    elif (M, r) == (65, 56):
        a, x = 9, 13 * t1
        d1, e1, d2, e2, s = t1, 13 * n, 13 * n, t1, 94 * T + 81
        y, z = 13 * n * s, t1 * s
    elif (M, r) == (455, 421):
        a, x = 34, 91 * t1
        d1, e1, d2, e2, s = t1, 91 * n, 13 * n, 7 * t1, 174 * T + 161
        y, z = 91 * n * s, 7 * t1 * s
    elif (M, r) == (390, 331):
        a, x = 39, 78 * T + 74
        d1, e1, d2, e2, s = P(1), n * x, 2 * n, 39 * T + 37, 20 * T + 17
        y, z = n * x * s, (39 * T + 37) * s
    elif (M, r) == (130, 111):
        a, x = 19, 26 * t1
        d1, e1, d2, e2, s = t1, 26 * n, 13 * n, 2 * t1, 89 * T + 76
        y, z = 26 * n * s, 2 * t1 * s
    elif (M, r) == (195, 151):
        a, x = 39, 39 * T + 38
        d1, e1, d2, e2, s = P(1), n * x, x, n, T + 1
        y, z = n * x * s, n * s
    elif (M, r) == (130, 61):
        a, x = 69, 26 * t1
        d1, e1, d2, e2, s = t1, 26 * n, 26 * n, t1, 49 * T + 23
        y, z = 26 * n * s, t1 * s
    elif (M, r) == (65, 36):
        a, x = 94, 13 * (T + 2)
        d1, e1, d2, e2, s = T + 2, 13 * n, 13 * n, T + 2, 9 * T + 5
        y, z = 13 * n * s, (T + 2) * s
    elif (M, r) == (390, 271):
        a, x = 39, 78 * T + 62
        d1, e1, d2, e2, s = n, x, P(2), n * (39 * T + 31), 10 * T + 7
        y, z = x * s, n * (39 * T + 31) * s
    elif (M, r) == (65, 51):
        a, x = 14, 13 * t1
        d1, e1, d2, e2, s = P(1), n * x, P(13), n * t1, P(1)
        y, z = 13 * n * t1, n * t1
    else:
        raise KeyError((M, r))
    return n, a, x, d1, e1, d2, e2, s, y, z


# ================================================================ A. Step 1
print("A. Step 1")
# A1. the arithmetic of the table
for k, (m, r, M) in STEP1.items():
    check(r % 13 == k, f"r={r} is not {k} mod 13")
    check(r % m == 1, f"r={r} is not 1 mod {m}")
    check(M == 13 * m, f"M={M} is not 13*{m}")
    check(210 % m == 0, f"{m} does not divide 210")
    check(gcd(13, m) == 1, f"gcd(13,{m}) != 1")
    check(0 < r < M, f"not 0 < {r} < {M}")
check(sorted(STEP1) == list(range(2, 13)), "the table does not have the residues 2..12")
# A2. exhaustively over a full period: L is a common multiple of 210, 13 and every M
L = lcm(210, 13, *[M for (_, _, M) in STEP1.values()])
print("   period L =", L)
count = 0
for n in range(0, 3 * L):
    if n % 210 == 1 and n % 13 not in (0, 1):
        count += 1
        m, r, M = STEP1[n % 13]
        check(n % M == r, f"n={n} is not {r} mod {M}")
print("   n checked over three periods:", count, "(expected", 3 * 11 * (L // 2730), ")")
check(count == 3 * 11 * (L // 2730), "count of residues")

# ================================================================ B. Step 2, polynomial identities
print("B. Step 2 as polynomial identities in t")
classes = [(M, r) for (_, r, M) in STEP1.values()]
for (M, r) in classes:
    n, a, x, d1, e1, d2, e2, s, y, z = step2(M, r)
    tag = f"class {r} mod {M}"
    check(5 * x == n + a, tag + ": 5x = n + a")
    check(isinstance(a, int) and a > 0, tag + ": a > 0")
    check(d1 * e1 == n * x, tag + ": d1 divides nx with the stated cofactor")
    check(d2 * e2 == n * x, tag + ": d2 divides nx with the stated cofactor")
    check(d1 + d2 == a * s, tag + ": d1 + d2 = a s")
    check(y == e1 * s, tag + ": y = (nx/d1) s")
    check(z == e2 * s, tag + ": z = (nx/d2) s")
    check(5 * x * y * z == n * (y * z + x * z + x * y), tag + ": 5xyz = n(yz+xz+xy)")
    for name, p in (("n", n), ("x", x), ("d1", d1), ("d2", d2), ("s", s), ("y", y), ("z", z)):
        check(P.of(p).positive_for_t_ge_0(), tag + f": {name} > 0 for t >= 0")
    print(f"   {tag}: a={a} x={x} s={s} deg(5xyz)={len((5 * x * y * z).c) - 1}")

# ================================================================ C. Step 2 numerically
print("C. Step 2 with exact fractions, t = 0..2000")
for (M, r) in classes:
    n, a, x, d1, e1, d2, e2, s, y, z = step2(M, r)
    for t in range(0, 2001):
        nn, xx, yy, zz = n(t), x(t), y(t), z(t)
        check(nn % M == r and nn >= 2, "n in class")
        check(xx > 0 and yy > 0 and zz > 0, f"positivity at {r} mod {M}, t={t}")
        check(Fraction(5, nn) == Fraction(1, xx) + Fraction(1, yy) + Fraction(1, zz),
              f"5/n at {r} mod {M}, t={t}")
        check((nn * xx) % d1(t) == 0 and (nn * xx) % d2(t) == 0 and (d1(t) + d2(t)) % a == 0,
              f"divisibility at {r} mod {M}, t={t}")
# the smallest member of each class, printed
for (M, r) in classes:
    n, a, x, d1, e1, d2, e2, s, y, z = step2(M, r)
    print(f"   n={n(0)}: 5/{n(0)} = 1/{x(0)} + 1/{y(0)} + 1/{z(0)}")


# ================================================================ D. independent search
def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors_of_square(N):
    ds = [1]
    for p, e in factor(N).items():
        ds = [d * p ** i for d in ds for i in range(2 * e + 1)]
    return ds


def search(n):
    """Find x <= y, z with 5/n = 1/x + 1/y + 1/z, by a method that is not the proof's.

    5/n - 1/x = a/N with a = 5x - n > 0, N = nx.  1/y + 1/z = a/N  <=>  (ay - N)(az - N) = N^2.
    So take a divisor d of N^2 with a | d + N and a | N^2/d + N.
    """
    for x in range(n // 5 + 1, 3 * n // 5 + 2):
        a = 5 * x - n
        if a <= 0:
            continue
        N = n * x
        for d in divisors_of_square(N):
            if d * d > N * N:
                continue
            if (d + N) % a == 0 and (N * N // d + N) % a == 0:
                y, z = (d + N) // a, (N * N // d + N) // a
                assert Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
                return x, y, z
    return None


BOUND = 60000
print(f"D. independent search for a counterexample, n <= {BOUND}")
tested = 0
worst = None
for n in range(2, BOUND + 1):
    if n % 210 == 1 and n % 13 not in (0, 1):
        tested += 1
        sol = search(n)
        check(sol is not None, f"NO SOLUTION FOUND for n={n}")
        if sol is not None:
            x, y, z = sol
            check(x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y),
                  f"search returned a wrong triple for n={n}")
print("   tested", tested, "values of n; first few:",
      [n for n in range(2, 2000) if n % 210 == 1 and n % 13 not in (0, 1)])

# ================================================================ E. vacuity, and the excluded residues
print("E. vacuity and the excluded residues")
ex = [n for n in range(2, 6000) if n % 210 == 1 and n % 13 not in (0, 1)]
check(len(ex) > 0, "the statement is vacuous")
print("   smallest n in the statement:", ex[:5])
# the excluded n (0 or 1 mod 13) are not claimed; just show the statement does not say more than it proves
exc = [n for n in range(2, 6000) if n % 210 == 1 and n % 13 in (0, 1)]
print("   excluded n below 6000 (not claimed):", exc)
# the eleven classes are claimed solvable in full ('with no further hypothesis'): check by the search too
for (M, r) in classes:
    for n in range(r, 4000, M):
        if n >= 2:
            check(search(n) is not None, f"class {r} mod {M}: no solution found for n={n}")

print("FAILS:", fails)
sys.exit(1 if fails else 0)
