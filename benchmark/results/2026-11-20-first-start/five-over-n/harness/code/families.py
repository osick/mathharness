"""The seven one-parameter families of solutions of 5/n = 1/x + 1/y + 1/z, as residue classes of n.

Two shapes of solution, each given by four positive integers a, b, c, d:

  type II:  n*c + a + b   = 5*a*b*c*d   and  (x, y, z) = (a*b*d,   a*c*d*n, b*c*d*n)
  type I :  c + n*(a + b) = 5*a*b*c*d   and  (x, y, z) = (a*b*d*n, a*c*d,   b*c*d)

In each family below some of a, b, c, d are constants and the others are determined by n; they are
integers exactly when n lies in one residue class r modulo M.

  fam   type  constants        the rest                                         class of n
  II.1  II    a, b, c | a+b    j = (a+b)/c, d = (n+j)/(5ab)                      -j                 mod 5ab
  II.2  II    b, c, d          a = (nc+b)/(5bcd-1)                               -b/c               mod 5bcd-1
  II.3  II    b, d, j          a = (n+j)/(5bd), c = (a+b)/j                      -5b^2 d - j        mod 5bdj
  I.1   I     a, b, g | a+b    c = (a+b)/g, d = (ng+1)/(5ab)                     -1/g               mod 5ab
  I.2   I     b, c, kappa      d = (n+kappa)/(5bc), g = (5b^2 d+1)/kappa,        5bc*d0 - kappa     mod 5bc*kappa
                               a = c*g - b                                       (d0 = -1/(5b^2) mod kappa)
  I.3   I     b, d, g|5b^2d+1  a = (ng+1)/(5bd), c = (a+b)/g                     -(5b^2 d+1)/g      mod 5bd
  I.4   I     c, d, j, b0      b = (n+j)/(5cd), a = (c+nb)/j                     5cd*b0 - j         mod 5cdj
                               (j | c(1 + 5 d b0^2), b = b0 mod j)

`classes(L)` lists every class of these families whose modulus divides L, `params` evaluates a, b, c, d at
a given n, and every class is tested on its first members before it is used (`selftest`).
"""
from math import gcd


def divisors(m):
    small = [d for d in range(1, int(m ** 0.5) + 1) if m % d == 0]
    return sorted(set(small + [m // d for d in small]))


def classes(L):
    """All (M, r, fam, consts) with M | L."""
    out = []
    if L % 5 == 0:
        Q = L // 5
        DQ = divisors(Q)
        for a in DQ:
            for b in divisors(Q // a):
                if a > b:
                    continue
                M = 5 * a * b
                for c in divisors(a + b):
                    j = (a + b) // c
                    out.append((M, (-j) % M, "II.1", (a, b, c)))
                    if gcd(j, M) == 1:
                        out.append((M, (-pow(j, -1, M)) % M, "I.1", (a, b, j)))
        for u in DQ:
            for v in divisors(Q // u):
                # II.3 with (b, d) = (u, v) and I.3 with (b, d) = (u, v)
                for g in divisors(5 * u * u * v + 1):
                    M = 5 * u * v
                    out.append((M, (-(5 * u * u * v + 1) // g) % M, "I.3", (u, v, g)))
                for w in divisors(Q // (u * v)):
                    # II.3: (b, d, j) = (u, v, w)
                    M = 5 * u * v * w
                    out.append((M, (-5 * u * u * v - w) % M, "II.3", (u, v, w)))
                    # I.2: (b, c, kappa) = (u, v, w)
                    if gcd(5 * u, w) == 1:
                        d0 = (-pow(5 * u * u, -1, w)) % w if w > 1 else 0
                        out.append((M, (5 * u * v * d0 - w) % M, "I.2", (u, v, w)))
                    # I.4: (c, d, j) = (u, v, w)
                    for b0 in range(w):
                        if (u * (1 + 5 * v * b0 * b0)) % w == 0:
                            out.append((M, (5 * u * v * b0 - w) % M, "I.4", (u, v, w, b0)))
    for m in divisors(L):
        if m % 5 == 4:
            t = (m + 1) // 5
            for b in divisors(t):
                for c in divisors(t // b):
                    d = t // (b * c)
                    out.append((m, (-b * pow(c, -1, m)) % m, "II.2", (b, c, d)))
    return out


def params(fam, consts, n):
    """(type, a, b, c, d) at n, or None if n is not in the class (a division is not exact)."""
    def div(p, q):
        if p % q:
            raise ZeroDivisionError
        return p // q
    try:
        if fam == "II.1":
            a, b, c = consts
            j = div(a + b, c)
            return ("II", a, b, c, div(n + j, 5 * a * b))
        if fam == "II.2":
            b, c, d = consts
            return ("II", div(n * c + b, 5 * b * c * d - 1), b, c, d)
        if fam == "II.3":
            b, d, j = consts
            a = div(n + j, 5 * b * d)
            return ("II", a, b, div(a + b, j), d)
        if fam == "I.1":
            a, b, g = consts
            return ("I", a, b, div(a + b, g), div(n * g + 1, 5 * a * b))
        if fam == "I.2":
            b, c, kappa = consts
            d = div(n + kappa, 5 * b * c)
            g = div(5 * b * b * d + 1, kappa)
            return ("I", c * g - b, b, c, d)
        if fam == "I.3":
            b, d, g = consts
            a = div(n * g + 1, 5 * b * d)
            return ("I", a, b, div(a + b, g), d)
        if fam == "I.4":
            c, d, j, _ = consts
            b = div(n + j, 5 * c * d)
            return ("I", div(c + n * b, j), b, c, d)
    except ZeroDivisionError:
        return None
    raise ValueError(fam)


def holds(typ, n, a, b, c, d):
    if min(a, b, c, d) <= 0:
        return False
    if typ == "II":
        return n * c + a + b == 5 * a * b * c * d
    return c + n * (a + b) == 5 * a * b * c * d


def xyz(typ, n, a, b, c, d):
    return (a * b * d, a * c * d * n, b * c * d * n) if typ == "II" else (a * b * d * n, a * c * d, b * c * d)


def selftest(cls, members=6):
    """The class really is solved by its family: check the first members n >= 1 exactly."""
    M, r, fam, consts = cls
    for k in range(members):
        n = M * k + r
        if n == 0:
            continue
        p = params(fam, consts, n)
        if p is None or not holds(p[0], n, *p[1:]):
            return False
        x, y, z = xyz(p[0], n, *p[1:])
        if 5 * x * y * z != n * (y * z + x * z + x * y):
            return False
    return True


def cover(L, cls_list):
    cov = bytearray(L)
    for (M, r, _, _) in cls_list:
        cnt = len(range(r, L, M))
        cov[r::M] = b"\x01" * cnt
    return cov


if __name__ == "__main__":
    import sys
    L = int(sys.argv[1])
    cl = classes(L)
    bad = [c for c in cl if not selftest(c)]
    print("L =", L, " classes:", len(cl), " distinct (M, r):", len({(c[0], c[1]) for c in cl}),
          " failing the self-test:", len(bad), bad[:5])
    cl = [c for c in cl if selftest(c)]
    cov = cover(L, cl)
    unc = [r for r in range(L) if not cov[r]]
    cop = [r for r in unc if gcd(r, L) == 1]
    print("uncovered residues:", len(unc), " of them coprime to L:", len(cop))
    print("uncovered coprime:", cop[:100])
    print("uncovered, not coprime (first 40):", [r for r in unc if gcd(r, L) > 1][:40])
