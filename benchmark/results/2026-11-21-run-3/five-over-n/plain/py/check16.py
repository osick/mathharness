# Session 3 checks.
# (1) Statement 16: for prime n != 5, n is solvable iff there are a, b, c, d >= 1 with
#     5abcd = a + b + c n   (type II)   or   5abcd = c + (a + b) n   (type I).
#     Checked against a brute-force search for x <= y <= z, for all primes n < NMAX.
# (2) Statement 15(a): if n + 1 has a divisor m = 4 mod 5 then (ad, adn, dn), d = (m+1)/5, a = (n+1)/m.
# (3) Statement 15(b): the product prod (1 - 1/(q-1)) over primes q = 4 mod 5 (slow decrease).
from fractions import Fraction as F
import sys

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 300


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def brute(n):
    """all solutions x <= y <= z of 5/n = 1/x + 1/y + 1/z"""
    sols = []
    x = n // 5 + 1
    while 5 * x <= 3 * n:  # 1/x >= 5/(3n)
        rem = F(5, n) - F(1, x)  # = p/q > 0
        p, q = rem.numerator, rem.denominator
        y = max(x, q // p + 1)
        while p * y <= 2 * q:  # 1/y >= rem/2
            r2 = rem - F(1, y)
            if r2 > 0 and r2.numerator == 1 and r2.denominator >= y:
                sols.append((x, y, r2.denominator))
            y += 1
        x += 1
    return sols


def one_equation(n):
    """search a, b, c, d with 5abcd = a+b+cn (II) or 5abcd = c+(a+b)n (I); returns a witness or None"""
    # II: a (5bcd - 1) = b + c n  -> loop over b, c, d with 5bcd - 1 <= b + c n
    lim = 4 * n + 10
    for b in range(1, lim):
        for c in range(1, lim):
            if 5 * b * c - 1 > b + c * n:
                break
            d = 1
            while 5 * b * c * d - 1 <= b + c * n:
                m = 5 * b * c * d - 1
                if (b + c * n) % m == 0:
                    return ("II", (b + c * n) // m, b, c, d)
                d += 1
        if 5 * b - 1 > b + n * lim:
            break
    # I: c (5abd - 1) = (a + b) n
    for a in range(1, lim):
        for b in range(a, lim):
            d = 1
            while 5 * a * b * d - 1 <= (a + b) * n:
                m = 5 * a * b * d - 1
                if ((a + b) * n) % m == 0:
                    return ("I", a, b, (a + b) * n // m, d)
                d += 1
    return None


bad = 0
cnt = 0
for n in range(2, NMAX):
    if not is_prime(n) or n == 5:
        continue
    s = brute(n)
    w = one_equation(n)
    cnt += 1
    if bool(s) != (w is not None):
        bad += 1
        print("MISMATCH", n, s[:1], w)
    if w is not None:
        if w[0] == "II":
            _, a, b, c, d = w
            assert 5 * a * b * c * d == a + b + c * n
            x, y, z = a * b * d, a * c * d * n, b * c * d * n
        else:
            _, a, b, c, d = w
            assert 5 * a * b * c * d == c + (a + b) * n
            x, y, z = a * b * d * n, a * c * d, b * c * d
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
print("primes checked:", cnt, "mismatches:", bad)

# (2)
c2 = 0
for n in range(1, 5000):
    for m in range(4, n + 2, 5):
        if (n + 1) % m == 0:
            d = (m + 1) // 5
            a = (n + 1) // m
            x, y, z = a * d, a * d * n, d * n
            assert 5 * x * y * z == n * (y * z + x * z + x * y)
            c2 += 1
print("Statement 15(a) instances checked:", c2)

# (3)
prod = 1.0
out = []
k = 0
for q in range(2, 200000):
    if q % 5 == 4 and is_prime(q):
        prod *= 1 - 1 / (q - 1)
        k += 1
        if k in (1, 2, 5, 10, 100, 1000, 4000):
            out.append((k, q, round(prod, 4)))
print("k, q_k, prod_{i<=k} (1 - 1/(q_i - 1)):", out)
