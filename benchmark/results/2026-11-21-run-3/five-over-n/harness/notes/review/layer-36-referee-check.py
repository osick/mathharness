"""Referee's own checks for layer-36.  Independent of the author's code.

1. Brute-force search for a counterexample: n with the hypotheses and no x<=y<=z.
2. Step 1: hypotheses imply one of the four classes (residues mod 180, and directly).
3. Step 2: the table's triples, exactly, for many t, and as polynomial identities in t.
4. The divisor-pair data named in the proof: 5x = n + a, d1 | nx, d2 | nx, a | d1 + d2,
   and that the lemma's (x, y, z) is the table's (x, y, z).
5. Is the hypothesis n !== 1 (mod 36) needed by this proof?  Which classes mod 180 are left out.
"""
from fractions import Fraction
from math import gcd


def hyp(n):
    return n >= 2 and n % 5 == 1 and gcd(n, 6) == 1 and n % 36 != 1


def eq(n, x, y, z):
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


def brute(n):
    """Some x <= y <= z with 5/n = 1/x + 1/y + 1/z, by exhaustive search, or None."""
    # 1/x < 5/n <= 3/x  ->  n/5 < x <= 3n/5
    for x in range(n // 5 + 1, (3 * n) // 5 + 1):
        p, q = 5 * x - n, n * x  # remainder p/q > 0
        if p <= 0:
            continue
        # 1/y < p/q <= 2/y  ->  q/p < y <= 2q/p
        ylo = max(x, q // p + 1)
        yhi = (2 * q) // p
        for y in range(ylo, yhi + 1):
            num, den = q * y, p * y - q
            if den > 0 and num % den == 0:
                z = num // den
                assert eq(n, x, y, z)
                assert Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
                return (x, y, z)
    return None


CLASSES = [(15, 11), (20, 11), (45, 31), (45, 16)]


def table(M, r, n):
    assert n % M == r
    t = n // M
    assert n == M * t + r and t >= 0
    if (M, r) == (15, 11):
        return (3 * (t + 1), 3 * n * (t + 1), n * (t + 1))
    if (M, r) == (20, 11):
        return (4 * t + 3, n * (4 * t + 3) * (t + 1), n * (t + 1))
    if (M, r) == (45, 31):
        return (9 * t + 8, n * (9 * t + 8) * (t + 1), n * (t + 1))
    if (M, r) == (45, 16):
        s = 45 * t * t + 41 * t + 9
        return (9 * t + 5, n * (9 * t + 5) * s, s)
    raise ValueError


def pair_data(M, r, n):
    """(a, x, d1, d2) as named in Step 2."""
    t = n // M
    if (M, r) == (15, 11):
        return (4, 3 * t + 3, 1, 3)
    if (M, r) == (20, 11):
        x = 4 * t + 3
        return (4, x, 1, x)
    if (M, r) == (45, 31):
        x = 9 * t + 8
        return (9, x, 1, x)
    if (M, r) == (45, 16):
        x = 9 * t + 5
        return (9, x, 1, n * x)
    raise ValueError


# ---- 1. brute force -------------------------------------------------------
N1 = 1500
cnt = 0
for n in range(2, N1 + 1):
    if hyp(n):
        cnt += 1
        w = brute(n)
        assert w is not None, f"COUNTEREXAMPLE n={n}"
print(f"1. brute force: all {cnt} n <= {N1} with the hypotheses are solvable")

# ---- 2. Step 1 ------------------------------------------------------------
# The hypotheses depend only on n mod 180 (5, 6 and 36 divide 180), and so do the classes.
assert all(180 % m == 0 for m in (5, 6, 36, 15, 20, 45))
good = [r for r in range(180) if r % 5 == 1 and gcd(r, 6) == 1 and r % 36 != 1]
for r in good:
    assert any(r % M == rr for M, rr in CLASSES), r
print(f"2. Step 1: all {len(good)} residues mod 180 with the hypotheses lie in a class: {good}")
for n in range(2, 200000):
    if hyp(n):
        assert any(n % M == rr for M, rr in CLASSES), n
# the case split of the proof, literally
for n in range(2, 200000):
    if not hyp(n):
        continue
    assert n % 2 == 1 and n % 3 in (1, 2)
    if n % 4 == 3:
        assert n % 20 == 11
    elif n % 3 == 2:
        assert n % 15 == 11
    else:
        assert n % 4 == 1 and n % 3 == 1 and n % 9 in (4, 7)
        if n % 9 == 4:
            assert n % 45 == 31
        else:
            assert n % 45 == 16
print("   and directly for n < 200000, following the proof's case split")

# ---- 3. Step 2, the table --------------------------------------------------
for M, r in CLASSES:
    for n in range(2, 300000):
        if n % M == r:
            x, y, z = table(M, r, n)
            assert eq(n, x, y, z), (M, r, n)
    # huge t as well
    for t in (10**9 + 7, 10**30 + 57, 2**200 + 1):
        n = M * t + r
        assert eq(n, *table(M, r, n))
    # smallest member
    assert min(n for n in range(2, 200) if n % M == r) == r
print("3. table triples satisfy the equation for all class members < 300000 and some huge t")


# polynomial identity: both sides are polynomials in t of degree <= 9; equality at 40 points proves it
# (and a direct coefficient computation below)
def padd(a, b):
    m = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(m)]


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i + j] += u * v
    return out


def pstrip(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def ptable(M, r):
    n = [r, M]
    t1 = [1, 1]
    if (M, r) == (15, 11):
        return n, ([3, 3], pmul([3], pmul(n, t1)), pmul(n, t1))
    if (M, r) == (20, 11):
        return n, ([3, 4], pmul(pmul(n, [3, 4]), t1), pmul(n, t1))
    if (M, r) == (45, 31):
        return n, ([8, 9], pmul(pmul(n, [8, 9]), t1), pmul(n, t1))
    if (M, r) == (45, 16):
        s = [9, 41, 45]
        return n, ([5, 9], pmul(pmul(n, [5, 9]), s), s)


for M, r in CLASSES:
    n, (x, y, z) = ptable(M, r)
    lhs = pmul([5], pmul(x, pmul(y, z)))
    rhs = pmul(n, padd(padd(pmul(y, z), pmul(x, z)), pmul(x, y)))
    assert pstrip(lhs) == pstrip(rhs), (M, r)
print("   and as polynomial identities in t (coefficient comparison)")

# the expansion in the 16 mod 45 case
assert pmul([16, 45], [5, 9]) == [80, 369, 405]
assert padd([80, 369, 405], [1]) == pmul([9], [9, 41, 45])

# ---- 4. the divisor-pair data ---------------------------------------------
for M, r in CLASSES:
    for n in range(2, 100000):
        if n % M != r:
            continue
        a, x, d1, d2 = pair_data(M, r, n)
        assert n >= 1 and a >= 1 and x >= 1
        assert 5 * x == n + a
        assert d1 >= 1 and d2 >= 1 and (n * x) % d1 == 0 and (n * x) % d2 == 0
        assert (d1 + d2) % a == 0
        s = (d1 + d2) // a
        y = (n * x) // d1 * s
        z = (n * x) // d2 * s
        assert (x, y, z) == table(M, r, n), (M, r, n)
        assert eq(n, x, y, z)
print("4. divisor-pair data: hypotheses hold and the lemma's triple is the table's, class members < 100000")

# ---- 5. what is left out --------------------------------------------------
left = [r for r in range(180) if r % 5 == 1 and gcd(r, 6) == 1 and r % 36 == 1]
print(f"5. residues mod 180 with n=1 (5), gcd(n,6)=1 excluded by the hypothesis: {left}")
assert left == [1]
assert not any(1 % M == rr for M, rr in CLASSES)
# degenerate: n = 0, 1 are excluded by n >= 2; n = 1 has all other hypotheses? 1 % 36 == 1, so no.
assert not hyp(0) and not hyp(1)
print("all referee checks passed")
