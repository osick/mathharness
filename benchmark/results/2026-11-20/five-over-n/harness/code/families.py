"""The four linear families of solutions of 5/n = 1/x + 1/y + 1/z, and a sieve over residue classes.

Each family is a triple of positive integers and gives one residue class "n = c (mod m)":

  A(a, b, k):  k | a + b,  n = -k (mod 5ab).
               With c = (a+b)/k, d = (n+k)/(5ab):   (x, y, z) = (abd, acdn, bcdn).
  C(a, b, k):  k | a + b,  nk = -1 (mod 5ab).
               With c = (a+b)/k, d = (nk+1)/(5ab):  (x, y, z) = (abdn, acd, bcd).
  B(w, e1, e2): e1 | w, e2 | w, e1 + n e2 = 0 (mod 5w - 1).
               With s = (e1 + n e2)/(5w-1):         (x, y, z) = (nw, s n w/e1, s w/e2).
  D(m, e1, e2): n = -m (mod 5 e1 e2), e1 + n e2 = 0 (mod m), gcd(e1, e2) = 1.
               With x = (n+m)/5, s = (e1 + n e2)/m: (x, y, z) = (x, s n x/e1, s x/e2).

`classes(L)` lists every family class whose modulus divides L.  Exact integer arithmetic.
"""
from math import gcd


def divisors(m):
    ds = [d for d in range(1, int(m ** 0.5) + 1) if m % d == 0]
    return sorted(set(ds + [m // d for d in ds]))


def solution(fam, n):
    """The triple (x, y, z) the family gives for n, or None if n is not in its class."""
    t, p, q, r = fam
    if t == "A":
        a, b, k = p, q, r
        if (a + b) % k or (n + k) % (5 * a * b):
            return None
        c, d = (a + b) // k, (n + k) // (5 * a * b)
        return (a * b * d, a * c * d * n, b * c * d * n)
    if t == "C":
        a, b, k = p, q, r
        if (a + b) % k or (n * k + 1) % (5 * a * b):
            return None
        c, d = (a + b) // k, (n * k + 1) // (5 * a * b)
        return (a * b * d * n, a * c * d, b * c * d)
    if t == "B":
        w, e1, e2 = p, q, r
        if w % e1 or w % e2 or (e1 + n * e2) % (5 * w - 1):
            return None
        s = (e1 + n * e2) // (5 * w - 1)
        return (n * w, s * n * (w // e1), s * (w // e2))
    if t == "D":
        m, e1, e2 = p, q, r
        if (n + m) % 5:
            return None
        x = (n + m) // 5
        if x % e1 or x % e2 or (e1 + n * e2) % m:
            return None
        s = (e1 + n * e2) // m
        return (x, s * n * (x // e1), s * (x // e2))
    raise ValueError(fam)


def is_solution(n, xyz):
    x, y, z = xyz
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


def crt(c1, m1, c2, m2):
    """n = c1 (m1), n = c2 (m2) with gcd(m1, m2) = 1."""
    return (c1 + m1 * ((c2 - c1) * pow(m1, -1, m2) % m2)) % (m1 * m2), m1 * m2


def classes(L):
    """All (modulus, residue, family) with modulus | L, for the four families."""
    out = []
    L5 = L // 5 if L % 5 == 0 else 0
    if L5:
        ds = divisors(L5)
        for a in ds:
            for b in ds:
                if b < a or gcd(a, b) != 1 or L5 % (a * b):
                    continue
                m = 5 * a * b
                for k in divisors(a + b):
                    out.append((m, (-k) % m, ("A", a, b, k)))
                    if gcd(k, m) == 1:
                        out.append((m, (-pow(k, -1, m)) % m, ("C", a, b, k)))
    for q in divisors(L):
        if q % 5 != 4:
            continue
        w = (q + 1) // 5
        for e1 in divisors(w):
            for e2 in divisors(w):
                if gcd(e1, e2) != 1:
                    continue
                out.append((q, (-e1 * pow(e2, -1, q)) % q, ("B", w, e1, e2)))
        # D with m = q
        if L5 and L5 % q == 0:
            ds = divisors(L5 // q)
            for e1 in ds:
                for e2 in ds:
                    if gcd(e1, e2) != 1 or (L5 // q) % (e1 * e2) or gcd(q, e1 * e2) != 1:
                        continue
                    m0 = 5 * e1 * e2
                    if gcd(m0, q) != 1:
                        continue
                    c, m = crt((-q) % m0, m0, (-e1 * pow(e2, -1, q)) % q, q)
                    out.append((m, c, ("D", q, e1, e2)))
    return out


def sieve(L, fams=None):
    """bytearray of length L: 1 where the class mod L lies in a family class."""
    if fams is None:
        fams = classes(L)
    cov = bytearray(L)
    for m, c, _ in fams:
        cnt = len(range(c, L, m))
        cov[c::m] = b"\x01" * cnt
    return cov
