"""Referee's independent checks for cover-420. Written from the statement and proof text only."""
from fractions import Fraction as F


def solvable_brute(n):
    """Search 5/n = 1/x + 1/y + 1/z with x <= y <= z, exhaustively. Returns a triple or None."""
    target = F(5, n)
    # x <= y <= z  =>  1/x < 5/n <= 3/x  =>  n/5 < x <= 3n/5
    x = n // 5 + 1
    while F(1, x) >= target:
        x += 1
    while F(3, x) >= target:
        r = target - F(1, x)  # > 0, = 1/y + 1/z, y <= z => 1/y < r <= 2/y
        p, q = r.numerator, r.denominator
        y = max(x, q // p + 1)
        while F(2, y) >= r:
            rr = r - F(1, y)
            if rr > 0 and rr.numerator == 1:
                z = rr.denominator
                assert 5 * x * y * z == n * (y * z + x * z + x * y)
                return (x, y, z)
            y += 1
        x += 1
    return None


def ok(n, x, y, z):
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


# ---- Attempt 1: exhaustive search for a counterexample among small n (including n == 1 mod 420) ----
bad = []
for n in range(2, 900):
    s = solvable_brute(n)
    if s is None:
        bad.append(n)
print("attempt 1: n in [2,900) with NO solution at all:", bad)
print("   of these, not == 1 mod 420:", [n for n in bad if n % 420 != 1])


# ---- Step 1: the table, as written in the proof ----
def famA(n, a, b, c, d, k):
    assert min(a, b, c, d) > 0 and n > 0
    assert a + b == c * k and n + k == 5 * a * b * d
    return (a * b * d, a * c * d * n, b * c * d * n)


def famC(n, a, b, c, d, k):
    assert min(a, b, c, d) > 0 and n > 0
    assert a + b == c * k and n * k + 1 == 5 * a * b * d
    return (a * b * d * n, a * c * d, b * c * d)


def famB(n, w, s, e1, f1, e2, f2):
    assert w > 0 and s > 0 and n > 0
    assert w == e1 * f1 == e2 * f2 and e1 + n * e2 + s == 5 * w * s
    return (n * w, s * n * f1, s * f2)


rows = [
    (4, 3,   lambda t, n: famB(n, 1, t + 1, 1, 1, 1, 1)),
    (5, 2,   lambda t, n: famC(n, 1, 1, 1, 2 * t + 1, 2)),
    (5, 3,   lambda t, n: famA(n, 1, 1, 1, t + 1, 2)),
    (5, 4,   lambda t, n: famA(n, 1, 1, 2, t + 1, 1)),
    (14, 9,  lambda t, n: famB(n, 3, 3 * t + 2, 1, 3, 3, 1)),
    (14, 11, lambda t, n: famB(n, 3, t + 1, 3, 1, 1, 3)),
    (14, 13, lambda t, n: famB(n, 3, t + 1, 1, 3, 1, 3)),
    (15, 11, lambda t, n: famA(n, 1, 3, 1, t + 1, 4)),
    (35, 26, lambda t, n: famC(n, 1, 7, 2, 4 * t + 3, 4)),
    (35, 31, lambda t, n: famA(n, 1, 7, 2, t + 1, 4)),
]
for M, r, f in rows:
    for t in range(0, 3000):
        n = M * t + r
        x, y, z = f(t, n)          # asserts the family hypotheses exactly as stated
        assert ok(n, x, y, z), (M, r, t)
        assert F(5, n) == F(1, x) + F(1, y) + F(1, z)
print("step 1: all 10 rows satisfy the stated hypotheses and give true solutions for t = 0..2999")
print("        (the hypotheses are linear identities in t, so two values of t determine them)")

# ---- Step 2 ----
base = {2: (1, 1, 2), 3: (1, 2, 6), 5: (2, 3, 6), 7: (2, 5, 70)}
for n, (x, y, z) in base.items():
    assert ok(n, x, y, z) and F(5, n) == F(1, x) + F(1, y) + F(1, z)
print("step 2: the four base decompositions are correct")

# ---- Step 3: covering modulo 420 (complete: a finite check over all residues) ----
classes = [(4, 3), (5, 2), (5, 3), (5, 4), (14, 9), (14, 11), (14, 13), (15, 11), (35, 26), (35, 31)]
for M, _ in classes:
    assert 420 % M == 0
unc = [r for r in range(420)
       if not any(r % M == a for M, a in classes) and all(r % p for p in (2, 3, 5, 7))]
print("step 3: residues mod 420 not covered:", unc)

# sub-claims of step 3
assert {n % 15 for n in range(10**4) if n % 3 == 2 and n % 5 == 1} == {11}
for a, b in ((2, 9), (4, 11), (6, 13)):
    assert {n % 14 for n in range(10**4) if n % 2 == 1 and n % 7 == a} == {b}
assert {n % 35 for n in range(10**4) if n % 5 == 1 and n % 7 == 3} == {31}
assert {n % 35 for n in range(10**4) if n % 5 == 1 and n % 7 == 5} == {26}
print("step 3: the CRT sub-claims (11 mod 15; 9,11,13 mod 14; 31, 26 mod 35) are right")

# is every class needed? (not required for correctness, only a remark)
for drop in classes:
    rest = [c for c in classes if c != drop]
    u = [r for r in range(420)
         if not any(r % M == a for M, a in rest) and all(r % p for p in (2, 3, 5, 7))]
    print("   without", drop, "uncovered:", u)


# ---- Attempt 2: end-to-end, the proof's own recipe for every n up to a bound ----
def by_proof(n):
    for M, r, f in rows:
        if n % M == r:
            return f((n - r) // M, n)
    for p, (x, y, z) in base.items():
        if n % p == 0:
            m = n // p
            return (m * x, m * y, m * z)
    return None


miss = []
for n in range(2, 200001):
    s = by_proof(n)
    if s is None:
        miss.append(n)
    else:
        assert ok(n, *s), n
print("attempt 2: n in [2,200000] where the proof's recipe gives nothing:",
      len(miss), "| all == 1 mod 420:", all(n % 420 == 1 for n in miss),
      "| count of n == 1 mod 420 in range:", sum(1 for n in range(2, 200001) if n % 420 == 1))

# ---- Attempt 3: boundary cases ----
for n in (2, 3, 4, 5, 6, 7, 9, 11, 13, 26, 31, 419, 420, 422, 839, 840, 842):
    assert n % 420 != 1 and by_proof(n) is not None and ok(n, *by_proof(n)), n
print("attempt 3: boundary n all fine. n = 1 has solutions",
      [(x, y, z) for x in range(1, 4) for y in range(1, 4) for z in range(1, 4) if ok(1, x, y, z)],
      "(none; n = 1 is excluded by n >= 2, and it is 1 mod 420 anyway)")
print("           n = 0:", ok(0, 1, 1, 1), "(Solvable 0 is false: 5xyz > 0; excluded by n >= 2)")
