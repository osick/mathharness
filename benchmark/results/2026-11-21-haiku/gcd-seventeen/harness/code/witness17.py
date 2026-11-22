"""Look for an explicit n with gcd(n^17 + 9, (n+1)^17 + 9) > 1, by the modulus R.

R = Res_x(f(x), f(x+1)) from code/resultant17.py. Over F_R (if R is prime), the gcd of
f(x) and f(x+1) is found by Euclid; a linear common factor gives a root r mod R.
This script does NOT trust that: it recomputes f(r) and f(r+1) mod R, and then computes
gcd(f(n), f(n+1)) exactly for the integer n = r.

Usage: python3 code/witness17.py
"""
import math

R = 8936582237915716659950962253358945635793453256935559


def f(n):
    return n ** 17 + 9


def poly_gcd_mod(a, b, p):
    """gcd of polynomials (low to high) over F_p, p assumed prime; returns monic gcd."""
    def trim(x):
        x = [c % p for c in x]
        while x and x[-1] == 0:
            x.pop()
        return x

    a, b = trim(a), trim(b)
    while b:
        inv = pow(b[-1], -1, p)
        bm = [(c * inv) % p for c in b]
        # a mod bm
        r = a[:]
        while len(r) >= len(bm) and r:
            coef = r[-1]
            shift = len(r) - len(bm)
            for i, c in enumerate(bm):
                r[shift + i] = (r[shift + i] - coef * c) % p
            r.pop()
            while r and r[-1] == 0:
                r.pop()
        a, b = b, r
    if a:
        inv = pow(a[-1], -1, p)
        a = [(c * inv) % p for c in a]
    return a


def from_binomial_shift(a_low, shift):
    """Return low-to-high coefficients of g(x + shift) for g given low-to-high."""
    from math import comb
    deg = len(a_low) - 1
    out = [0] * (deg + 1)
    for k, c in enumerate(a_low):
        for j in range(k + 1):
            out[j] += c * comb(k, j) * shift ** (k - j)
    return out


# f(x) = x^17 + 9, low to high
f_low = [9] + [0] * 16 + [1]
g_low = from_binomial_shift(f_low, 1)

d = poly_gcd_mod(f_low, g_low, R)
print("degree of gcd over F_R:", len(d) - 1)
if len(d) == 2:
    r = (-d[0]) % R
    print("candidate root r mod R =", r)
    ok1 = f(r) % R == 0
    ok2 = f(r + 1) % R == 0
    print("f(r) == 0 mod R:", ok1, "  f(r+1) == 0 mod R:", ok2)
    n = r if r >= 1 else R
    g = math.gcd(f(n), f(n + 1))
    print("n =", n)
    print("gcd(f(n), f(n+1)) > 1:", g > 1, " (digits of gcd:", len(str(g)), ")")
    if g > 1:
        print("gcd has", len(str(g)), "digits; R divides it:", g % R == 0)
