"""Referee scratch check for the statement `classes-mod-5`.

Independent of the author's code. Exact integer / rational arithmetic only.

A. Exact polynomial identities in k for the four table rows (proves the rows for ALL k).
B. Numeric check of the table for every n in [2, N] with n % 5 != 1, including positivity,
   and the fraction form 5/n = 1/x + 1/y + 1/z with Fraction.
C. Hypotheses of the divisor-pair lemma as used in the proof, and that the lemma's output is the table row.
D. Degenerate / boundary cases.
E. Independent brute-force search (no table) for a solution, for small n, to see whether any n in the
   claimed classes fails to be solvable at all.
"""
from fractions import Fraction
from math import gcd

# ---------- A. exact polynomial arithmetic over Z[k] ----------

def padd(p, q):
    m = max(len(p), len(q))
    r = [0] * m
    for i, c in enumerate(p):
        r[i] += c
    for i, c in enumerate(q):
        r[i] += c
    return r

def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r

def pscale(c, p):
    return [c * a for a in p]

def pzero(p):
    return all(c == 0 for c in p)

K = [0, 1]            # the polynomial k
ONE = [1]

def lin(a, b):        # a*k + b
    return [b, a]

rows = {
    0: (lin(5, 0), lin(2, 0), lin(3, 0), lin(6, 0)),
    2: (lin(5, 2), lin(1, 1), pmul(lin(1, 1), lin(2, 1)), pmul(lin(5, 2), lin(2, 1))),
    3: (lin(5, 3), lin(1, 1), pmul(lin(5, 3), lin(1, 1)), pmul(lin(5, 3), lin(1, 1))),
    4: (lin(5, 4), lin(1, 1), pscale(2, pmul(lin(5, 4), lin(1, 1))), pscale(2, pmul(lin(5, 4), lin(1, 1)))),
}
for r, (n, x, y, z) in rows.items():
    lhs = pscale(5, pmul(pmul(x, y), z))
    rhs = pmul(n, padd(padd(pmul(y, z), pmul(x, z)), pmul(x, y)))
    diff = padd(lhs, pscale(-1, rhs))
    assert pzero(diff), (r, diff)
    print(f"A. r={r}: 5xyz - n(yz+xz+xy) is the zero polynomial in k; 5xyz = {lhs}")

# ---------- B. numeric check of the table ----------

def table(n):
    k, r = divmod(n, 5)
    if r == 0:
        return (2 * k, 3 * k, 6 * k)
    if r == 2:
        return (k + 1, (k + 1) * (2 * k + 1), n * (2 * k + 1))
    if r == 3:
        return (k + 1, n * (k + 1), n * (k + 1))
    if r == 4:
        return (k + 1, 2 * n * (k + 1), 2 * n * (k + 1))
    raise ValueError(n)

N = 300000
count = 0
for n in range(2, N + 1):
    if n % 5 == 1:
        continue
    x, y, z = table(n)
    assert x > 0 and y > 0 and z > 0, (n, x, y, z)
    assert 5 * x * y * z == n * (y * z + x * z + x * y), (n, x, y, z)
    if n <= 5000:
        assert Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z), n
    count += 1
print(f"B. table row verified (positivity + equation) for all {count} n in [2,{N}] with n%5 != 1")

# ---------- C. the divisor-pair lemma as used ----------

def lemma(n, a, x, d1, d2):
    assert n > 0 and a > 0
    assert 5 * x == n + a
    assert d1 > 0 and d2 > 0
    assert (n * x) % d1 == 0 and (n * x) % d2 == 0
    assert (d1 + d2) % a == 0
    s = (d1 + d2) // a
    return (x, (n * x // d1) * s, (n * x // d2) * s)

for n in range(2, 20001):
    k, r = divmod(n, 5)
    if r in (0, 1):
        continue
    x = k + 1
    a = 5 - r
    if r == 4:
        t = lemma(n, a, x, 1, 1)
    elif r == 3:
        t = lemma(n, a, x, 1, 1)
    else:
        t = lemma(n, a, x, n, x)
    assert t == table(n), (n, t, table(n))
print("C. divisor-pair hypotheses hold and its output equals the table row, n in [2,20000], r in {2,3,4}")

# ---------- D. boundary cases ----------
for n in (2, 3, 4, 5, 7, 8, 9, 10):
    x, y, z = table(n)
    print(f"D. n={n}: (x,y,z)={(x, y, z)}  5xyz={5*x*y*z}  n(yz+xz+xy)={n*(y*z+x*z+x*y)}")
# r = 0 with k = 0 would be n = 0: the row gives (0,0,0), not positive; n = 0 is excluded by n >= 2.
print("D. r=0,k=0 (n=0, excluded by n>=2): row gives", (0, 0, 0), "- not positive, as expected outside the hypothesis")

# ---------- E. independent brute force, no table ----------

def brute(n):
    """Some (x,y,z), x<=y<=z, with 5/n = 1/x+1/y+1/z, or None. Exhaustive."""
    t = Fraction(5, n)
    x = n // 5 + 1                      # 1/x < 5/n
    while Fraction(3, x) >= t:          # 3/x >= 5/n
        r1 = t - Fraction(1, x)
        if r1 > 0:
            y = max(x, r1.denominator // r1.numerator + (1 if r1.denominator % r1.numerator else 0))
            if Fraction(1, y) == r1:
                y += 1                  # need 1/y < r1 strictly, z positive
            while Fraction(2, y) >= r1:
                r2 = r1 - Fraction(1, y)
                if r2 > 0 and r2.numerator == 1 and r2.denominator >= y:
                    return (x, y, r2.denominator)
                y += 1
        x += 1
    return None

unsolved_claimed = []
unsolved_other = []
for n in range(2, 301):
    sol = brute(n)
    if sol is None:
        (unsolved_other if n % 5 == 1 else unsolved_claimed).append(n)
    else:
        x, y, z = sol
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
print("E. brute force n in [2,300]: unsolved in claimed classes:", unsolved_claimed,
      "| unsolved with n%5==1 (not claimed):", unsolved_other)
assert unsolved_claimed == []
print("all checks passed")
