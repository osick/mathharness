"""The seven kinds of linear residue classes of solutions of 5/n = 1/x + 1/y + 1/z, with certificates.

Two types of solutions (all letters positive integers):

  type A:  c n + a + b = 5 a b c d      (x, y, z) = (abd, acdn, bcdn)      [k = (a+b)/c, n + k = 5abd]
  type C:  (a + b) n + c = 5 a b c d    (x, y, z) = (abdn, acd, bcd)       [k = (a+b)/c, nk + 1 = 5abd]

Seven ways to fix some of the letters so that the rest is determined by n along a whole residue class:

  A1 (a, b, k):      k | a+b;                  n = -k            mod 5ab        d linear
  A2 (b, d, k):                                n = -k - 5b^2 d   mod 5bdk       a, c linear
  B  (w, e1, e2):    e1 e2 | w;                e1 + n e2 = 0     mod 5w - 1     (type A with b, c, d fixed)
  C1 (a, b, k):      k | a+b;                  n k = -1          mod 5ab        d linear
  C2 (b, d, m):      m | 5b^2 d + 1;           n = -m            mod 5bd        c, a linear
  C3 (c, d, m, b0):  m | 5 d b0^2 + 1;         n = 5cd b0 - m    mod 5cdm       b linear, a quadratic
  D  (m, e1, e2):    n = -m mod 5 e1 e2 and e1 + n e2 = 0 mod m                 (type C with b, c, m fixed)

`kinds(LL)` lists all classes of these kinds whose modulus divides LL (for D: only m = 4 mod 5, which is
all that can meet n = 1 mod 5).  Exact integer arithmetic; factorisation by Miller-Rabin and Pollard rho.
"""
from math import gcd
import random

from families import classes

_rng = random.Random(5)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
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


def _rho(n):
    if n % 2 == 0:
        return 2
    while True:
        c = _rng.randrange(1, n)
        y, r, q, g = _rng.randrange(1, n), 1, 1, 1
        x = ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g


def factor(n):
    """dict prime -> exponent"""
    out = {}
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        g = _rho(m)
        stack += [g, m // g]
    return out


_divcache = {}


def divisors(n):
    if n in _divcache:
        return _divcache[n]
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    ds.sort()
    assert all(n % d == 0 for d in ds)
    if len(_divcache) < 200000:
        _divcache[n] = ds
    return ds


def sqrt_roots(m, d):
    """All b0 mod m with 5 d b0^2 = -1 (mod m)."""
    roots, mod = [0], 1
    for p, e in factor(m).items():
        pe = p ** e
        rs = [x for x in range(pe) if (5 * d * x * x + 1) % pe == 0]
        if not rs:
            return []
        inv = pow(mod, -1, pe)
        roots = [(r0 + mod * ((x - r0) * inv % pe)) % (mod * pe) for r0 in roots for x in rs]
        mod *= pe
    return roots


def kinds_c2_a2(LL):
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


def kinds_c3(LL):
    L5, out = LL // 5, []
    for m in divisors(L5):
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


def kinds(LL):
    """All (modulus, residue, family) of the seven kinds with modulus dividing LL (LL divisible by 5)."""
    assert LL % 5 == 0
    return classes(LL) + kinds_c2_a2(LL) + kinds_c3(LL)


def is_solution(n, xyz):
    x, y, z = xyz
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


def left_over(L, bases, j, fams=None):
    """(number of residues mod L*j over the bases and coprime to L*j, those of them in no class of fams)"""
    LL = L * j
    if fams is None:
        fams = kinds(LL)
    mods = {}
    for M, r, fam in fams:
        mods.setdefault(M, set()).add(r)
    mods = sorted(mods.items())
    total, left = 0, []
    for base in bases:
        for i in range(j):
            n = base + L * i
            if gcd(n, LL) != 1:
                continue
            total += 1
            if not any(n % M in rs for M, rs in mods):
                left.append(n)
    return total, left
