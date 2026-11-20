"""Exploration (unchecked): the seventh linear cut, and what a further prime q buys inside 1 mod 278460.

Seventh cut (family C with b growing): fix c, d, m and b0 with 5 d b0^2 = -1 (mod m).  Then every
n = 5cd b0 - m (mod 5cdm) is solvable (b = b0 mod m, n = 5cd b - m, k = (5 d b^2 + 1)/m, a = ck - b).

For each q the script lists the residues i mod q such that n = 1 (mod 278460), n = i (mod q) lies in no
class of the seven kinds with modulus dividing 278460 * q (and is not a multiple of q).

usage: python3 code/explore_seven.py q1 q2 ...
"""
import sys
from math import gcd
from families import classes, divisors, is_solution

L = 278460


def prime_powers(m):
    out, p = [], 2
    while p * p <= m:
        if m % p == 0:
            e = 1
            while m % p == 0:
                m //= p
                e *= p
            out.append(e)
        p += 1
    if m > 1:
        out.append(m)
    return out


def sqrt_roots(m, d):
    """All b0 mod m with 5 d b0^2 = -1 (mod m)."""
    roots, mod = [0], 1
    for pe in prime_powers(m):
        rs = [x for x in range(pe) if (5 * d * x * x + 1) % pe == 0]
        if not rs:
            return []
        inv = pow(mod, -1, pe)
        roots = [(r0 + mod * ((x - r0) * inv % pe)) % (mod * pe) for r0 in roots for x in rs]
        mod *= pe
    return roots


def six(LL):
    """The two cuts of code/explore_new.py (b, d fixed, c growing)."""
    L5, out = LL // 5, []
    ds = divisors(L5)
    for b in ds:
        for d in ds:
            if L5 % (b * d):
                continue
            for m in divisors(5 * b * b * d + 1):
                out.append((5 * b * d, (-m) % (5 * b * d), ("C2", b, d, m)))
            for k in divisors(L5 // (b * d)):
                if gcd(k, 5 * b * d) == 1:
                    M = 5 * b * d * k
                    out.append((M, (-k - 5 * b * b * d) % M, ("A2", b, d, k)))
    return out


def seven(LL):
    L5, out = LL // 5, []
    ds = divisors(L5)
    for m in ds:
        if m == 1:
            continue
        for d in divisors(L5 // m):
            if gcd(m, 5 * d) != 1:
                continue
            roots = sqrt_roots(m, d)
            if not roots:
                continue
            for c in divisors(L5 // (m * d)):
                M = 5 * c * d * m
                for b0 in roots:
                    out.append((M, (5 * c * d * b0 - m) % M, ("C3", c, d, m, b0)))
    return out


def sol_C3(c, d, m, n):
    if (n + m) % (5 * c * d):
        return None
    b = (n + m) // (5 * c * d)
    if (5 * d * b * b + 1) % m:
        return None
    k = (5 * d * b * b + 1) // m
    a = c * k - b
    return (a * b * d * n, a * c * d, b * c * d)


for arg in sys.argv[1:]:
    q = int(arg)
    LL = L * q
    new = seven(LL)
    for M, r, fam in new[:: max(1, len(new) // 500)]:
        for n in (r + M, r + 5 * M):
            s = sol_C3(fam[1], fam[2], fam[3], n)
            assert s is not None and is_solution(n, s), (fam, n)
    fams = classes(LL) + six(LL) + new
    left, by7 = [], []
    for i in range(q):
        n = 1 + L * i
        if n % q == 0:
            continue
        hit = [fam for M, r, fam in fams if n % M == r]
        if not hit:
            left.append(n % q)
        elif all(f[0] == "C3" for f in hit):
            by7.append(n % q)
    print(f"q = {q}: {len(new)} classes of the seventh kind; inside 1 mod {L}: residues mod {q} left: "
          f"{sorted(left)} ({len(left)} of {q - 1}); covered only by the seventh kind: {sorted(by7)}")
