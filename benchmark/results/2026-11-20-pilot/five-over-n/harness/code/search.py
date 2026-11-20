"""Search for polynomial identities 5/n = 1/x + 1/y + 1/z on residue classes n = M*q + r0.

Template.  For n = M*q + r0 (5 | M) pick a > 0 with a = -n (mod 5), put x = (n + a)/5, so that
5/n - 1/x = a/(n x).  Write x = g * x1 with g the content of x as a polynomial in q.  For
d = e * n^i * x1^j  (e | g^2, 0 <= i, j <= 2)  and  d' = (n x)^2 / d  put
    y = (n x + d)/a,   z = (n x + d')/a.
Then (a y - n x)(a z - n x) = (n x)^2, i.e. 1/y + 1/z = a/(n x).  We accept the candidate when all
coefficients of n x + d and n x + d' (polynomials in q) are divisible by a.

Every identity found is re-checked exactly as a polynomial identity 5xyz = n(yz + xz + xy) and
numerically for q = 0..20.  Output: code/identities.json and a coverage report.

Usage: python3 code/search.py [MMAX] [AMAX]
"""
import json
import sys
from math import gcd
from functools import reduce

MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 420
AMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 120
L0 = 2**3 * 3**2 * 5 * 7 * 11 * 13  # master modulus for the coverage count


def padd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def ppow(p, k):
    r = [1]
    for _ in range(k):
        r = pmul(r, p)
    return r


def pscale(p, c):
    return [c * a for a in p]


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def peval(p, q):
    return sum(c * q**i for i, c in enumerate(p))


def divisors(m):
    return [d for d in range(1, m + 1) if m % d == 0]


def check_identity(n, x, y, z):
    lhs = pscale(pmul(pmul(x, y), z), 5)
    rhs = pmul(n, padd(padd(pmul(y, z), pmul(x, z)), pmul(x, y)))
    if trim(lhs) != trim(rhs):
        return False
    for q in range(21):
        nn, xx, yy, zz = (peval(p, q) for p in (n, x, y, z))
        if not (nn >= 2 and xx > 0 and yy > 0 and zz > 0):
            return False
        if 5 * xx * yy * zz != nn * (yy * zz + xx * zz + xx * yy):
            return False
    return True


def find(M, r):
    """An identity for the class n = r (mod M), or None.  Prefers small degree, then small a."""
    r0 = r if r >= 2 else r + M
    n = [r0, M]
    best = None
    for a in range(1, AMAX + 1):
        if (r0 + a) % 5:
            continue
        x = [(r0 + a) // 5, M // 5]
        g = gcd(x[0], x[1])
        x1 = [x[0] // g, x[1] // g]
        nx = pmul(n, x)
        nx2 = pmul(nx, nx)
        for e in divisors(g * g):
            for i in range(3):
                for j in range(3):
                    d = pscale(pmul(ppow(n, i), ppow(x1, j)), e)
                    d2 = pscale(pmul(ppow(n, 2 - i), ppow(x1, 2 - j)), g * g // e)
                    assert trim(pmul(d, d2)) == trim(nx2)
                    Y = padd(nx, d)
                    Z = padd(nx, d2)
                    if any(c % a for c in Y) or any(c % a for c in Z):
                        continue
                    y = trim([c // a for c in Y])
                    z = trim([c // a for c in Z])
                    if len(y) > len(z):
                        y, z = z, y
                    if not check_identity(n, x, y, z):
                        continue
                    key = (len(z), len(y), max(z))
                    if best is None or key < best[0]:
                        best = (key, dict(M=M, r=r, r0=r0, a=a, n=n, x=x, y=y, z=z))
    return best[1] if best else None


def main():
    units = [n for n in range(L0) if gcd(n, L0) == 1]
    covered = bytearray(L0)
    for n in range(0, L0, 5):
        covered[n] = 1
    found = []
    moduli = [M for M in range(5, MMAX + 1, 5) if L0 % M == 0]
    for M in moduli:
        for r in range(M):
            if r % 5 == 0 or gcd(r, M) != 1:
                continue
            # skip a class that adds no new unit of Z/L0
            new = False
            for n in range(r, L0, M):
                if not covered[n] and gcd(n, L0) == 1:
                    new = True
                    break
            if not new:
                continue
            ident = find(M, r)
            if ident is None:
                continue
            found.append(ident)
            for n in range(r, L0, M):
                covered[n] = 1
    ncov = sum(1 for n in units if covered[n])
    lcm = reduce(lambda u, v: u * v // gcd(u, v), [f["M"] for f in found], 5)
    print("identities found:", len(found))
    print("lcm of their moduli:", lcm)
    print("units of Z/%d covered: %d of %d" % (L0, ncov, len(units)))
    rest = [n for n in units if not covered[n]]
    print("uncovered units mod %d: %d" % (L0, len(rest)))
    for m in (5, 20, 60, 120, 360, 420, 840, 2520):
        if L0 % m == 0:
            print("  uncovered residues mod %d:" % m, sorted(set(n % m for n in rest)))
    for f in found:
        print(f["M"], f["r"], "a=%d" % f["a"], "x=", f["x"], "y=", f["y"], "z=", f["z"])
    with open("code/identities.json", "w") as fh:
        json.dump(found, fh, indent=0)


if __name__ == "__main__":
    main()
