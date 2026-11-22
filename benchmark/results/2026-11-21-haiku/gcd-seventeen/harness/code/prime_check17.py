"""Decide whether some prime p divides both f(n) and f(n+1) for some integer n, f(x) = x^17 + 9.

Method. R = Res_x(f(x), f(x+1)) (computed by code/resultant17.py) is in the ideal (f(x), f(x+1))
of Z[x], so a common prime divisor p of f(n) and f(n+1) divides R. For a prime p | R, such an n
exists iff the polynomials f(x) and f(x+1) have a common root in F_p, i.e. iff
gcd(f(x), f(x+1), x^p - x) over F_p is non-constant. Any integer n with n mod p equal to that root
gives p | gcd(f(n), f(n+1)).

Factoring: trial division, Miller-Rabin, Pollard-Brent rho with an iteration cap. Any cofactor that
is not factored is reported and NOT checked.

Usage: python3 code/prime_check17.py
"""
import math
import random
import sys

R = 8936582237915716659950962253358945635793453256935559
F = [1] + [0] * 16 + [9]  # x^17 + 9, high to low


def is_probable_prime(n):
    if n < 2:
        return False
    small = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_brent(n, max_iter=2_000_000):
    """Return a non-trivial factor of n, or None if the iteration cap is reached."""
    if n % 2 == 0:
        return 2
    for _ in range(20):
        y = random.randrange(1, n)
        c = random.randrange(1, n)
        m = 128
        g = r = q = 1
        x = ys = y
        it = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n)
                k += m
            r *= 2
            it += r
            if it > max_iter:
                return None
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if g != n:
            return g
    return None


def factor(n, found, unresolved):
    if n == 1:
        return
    if is_probable_prime(n):
        found[n] = found.get(n, 0) + 1
        return
    d = pollard_brent(n)
    if d is None:
        unresolved.append(n)
        return
    factor(d, found, unresolved)
    factor(n // d, found, unresolved)


def poly_mulmod(a, b, mod_poly, p):
    """Multiply polynomials (low to high coefficient lists) modulo p and mod_poly (monic, low to high)."""
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            res[i + j] = (res[i + j] + x * y) % p
    return poly_reduce(res, mod_poly, p)


def poly_reduce(a, mod_poly, p):
    a = a[:]
    dm = len(mod_poly) - 1
    while len(a) - 1 >= dm and any(a):
        if a[-1] == 0:
            a.pop()
            continue
        lead = a[-1]
        shift = len(a) - 1 - dm
        for i, c in enumerate(mod_poly):
            a[shift + i] = (a[shift + i] - lead * c) % p
        a.pop()
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_powmod_x(e, mod_poly, p):
    result = [1]
    base = [0, 1]
    while e:
        if e & 1:
            result = poly_mulmod(result, base, mod_poly, p)
        base = poly_mulmod(base, base, mod_poly, p)
        e >>= 1
    return result


def poly_gcd(a, b, p):
    a = [c % p for c in a]
    b = [c % p for c in b]
    while a and a[-1] == 0:
        a.pop()
    while b and b[-1] == 0:
        b.pop()
    while b:
        a, b = b, poly_reduce(a, b_monic(b, p), p)
    if a:
        inv = pow(a[-1], -1, p)
        a = [(c * inv) % p for c in a]
    return a


def b_monic(b, p):
    inv = pow(b[-1], -1, p)
    return [(c * inv) % p for c in b]


def to_low(high):
    return list(reversed(high))


def shift_low(high, a):
    deg = len(high) - 1
    out = [0] * (deg + 1)
    from math import comb
    for idx, c in enumerate(high):
        k = deg - idx
        for j in range(k + 1):
            out[j] += c * comb(k, j) * a ** (k - j)
    return out  # low to high


def common_root_mod_p(p):
    """Return a root r in F_p of both f(x) and f(x+1), or None."""
    f_low = to_low(F)
    g_low = shift_low(F, 1)
    # x^p - x mod f: gcd with f must be handled; we want roots in F_p of f and g.
    # gcd(f, g, x^p - x) over F_p.
    xp = poly_powmod_x(p, f_low, p)  # x^p mod f
    xp_minus_x = [(c - (1 if i == 1 else 0)) % p for i, c in enumerate(xp + [0] * (2 - len(xp)))]
    xp_minus_x = [c for c in xp_minus_x]
    while xp_minus_x and xp_minus_x[-1] == 0:
        xp_minus_x.pop()
    # gcd(f, x^p - x)  -> roots of f in F_p
    h = poly_gcd(f_low, xp_minus_x, p) if xp_minus_x else f_low
    # roots of g in F_p: gcd(g, x^p - x)
    xpg = poly_powmod_x(p, g_low, p)
    xpg_minus_x = [(c - (1 if i == 1 else 0)) % p for i, c in enumerate(xpg + [0] * (2 - len(xpg)))]
    while xpg_minus_x and xpg_minus_x[-1] == 0:
        xpg_minus_x.pop()
    k = poly_gcd(g_low, xpg_minus_x, p) if xpg_minus_x else g_low
    d = poly_gcd(h, k, p)
    if len(d) <= 1:
        return None
    # find a root of d in F_p by brute force when p is small, else by scanning a few
    if p < 10_000_000:
        for r in range(p):
            if sum(c * pow(r, i, p) for i, c in enumerate(d)) % p == 0:
                return r
        return None
    return ("nonlinear-gcd-degree", len(d) - 1)


def main():
    found, unresolved = {}, []
    factor(R, found, unresolved)
    print("prime factors found:", sorted(found))
    print("unresolved cofactors (not factored, NOT checked):", unresolved)
    for p in sorted(found):
        r = common_root_mod_p(p)
        print(f"p = {p}  (decimal digits {len(str(p))}): common root in F_p -> {r}")
    if unresolved:
        print("RESULT: incomplete; some cofactors remain unfactored", file=sys.stderr)


if __name__ == "__main__":
    main()
