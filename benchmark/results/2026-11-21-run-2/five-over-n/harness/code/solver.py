"""Family classes that contain a given residue class (library; exploration and generators).

`candidates(M, x)` yields the family classes (in the format of code/famlib.py) with modulus W dividing M
that contain the class x mod M.  It is the search of `famlib.families` turned around: the residue is given,
so every divisor that famlib finds by factoring is determined by a congruence and is tested directly.

    A    W = 5cq,     u t = 5c^2 q + 1,  rho = -u:    u = -x mod W  or  t = -1/x mod W  (one of u, t is < W)
    A'   W = 5cs,     t | c + s,  rho t = -1:         t = -1/x mod W
    B    W = 5c1c2,   u | c1 + c2,  rho = -u:         u = -x mod W
    A'', A''', B''    W = 5Pe,  x = -e mod 5P,  z = (x + e)/(5P) mod e:
                      B'': z = -c1;   A'': 5 o z^2 = -1;   A''': 5 o^2 z = -1   (mod e)
    B'   W = 5 c1 q s - 1 | M,  x s + c1 = 0 mod W:   c1 = -x s mod W

Nothing here is trusted: every class is checked by `famlib.valid`, and Lean checks every class that is used.
"""
from math import gcd

from famlib import factorize, valid, cost

_DIVC = {}


def divs(n):
    if n not in _DIVC:
        ds = [1]
        for p, e in factorize(n).items():
            ds = [d * p ** i for d in ds for i in range(e + 1)]
        ds.sort()
        _DIVC[n] = ds
    return _DIVC[n]


def mk_A(W, rho, c, q, u, t):
    c10 = (rho + u) // W
    return (1, W, rho, dict(c1=[c10, 1], c2=[c], q=[q], t=[t], s=[t * c10 - c, t]), "A")


def mk_A1(W, rho, c, s, t):
    c1 = (s + c) // t
    q0 = (rho * t + 1) // W
    return (1, W, rho, dict(c1=[c1], c2=[c], q=[q0, t], t=[t], s=[s]), "A'")


def mk_A2(W, rho, c1, o, e):
    P = c1 * o
    B = (rho + e) // (5 * P)
    t = [(1 + 5 * o * B * B) // e, 10 * o * B, 5 * o * e]
    s = [c1 * t[0] - B, c1 * t[1] - e, c1 * t[2]]
    return (1, W, rho, dict(c1=[c1], c2=[B, e], q=[o], t=t, s=s), "A''")


def mk_A3(W, rho, c1, o, e):
    P = c1 * o
    Q = (rho + e) // (5 * P)
    t = [(1 + 5 * o * o * Q) // e, 5 * o * o]
    s = [c1 * t[0] - o, c1 * t[1]]
    return (1, W, rho, dict(c1=[c1], c2=[o], q=[Q, e], t=t, s=s), "A'''")


def mk_B2(W, rho, c1, o, e):
    base_ = -5 * c1 * c1 * o - e
    j0 = (rho - base_) // W
    return (2, W, rho, dict(c1=[c1], c2=[e * j0 - c1, e], q=[o], s=[j0, 1]), "B''")


def mk_B(W, rho, c1, c2, u):
    s = (c1 + c2) // u
    return (2, W, rho, dict(c1=[c1], c2=[c2], q=[(u + rho) // W, 1], s=[s]), "B")


def mk_B1(W, rho, c1, s, q):
    c20 = (rho * s + c1) // W
    return (2, W, rho, dict(c1=[c1], c2=[c20, s], q=[q], s=[s]), "B'")


def candidates(M, x, need=1):
    """Family classes with need | W | M that contain x mod M (unchecked candidates).  Needs 5 | M."""
    D = M // 5
    for P in divs(D):
        W = 5 * P
        dP = divs(P)
        if W % need == 0:
            xr = x % W
            u0 = (-xr) % W
            if u0:
                for c in dP:
                    q = P // c
                    if c > q:
                        break
                    if (c + q) % u0 == 0:
                        yield mk_B(W, xr, c, q, u0)
            if gcd(xr, W) == 1:
                t0 = (-pow(xr, -1, W)) % W
                for c in dP:
                    q = P // c
                    w = 5 * c * c * q + 1
                    if w % u0 == 0:
                        yield mk_A(W, xr, c, q, u0, w // u0)
                    if w % t0 == 0 and w // t0 != u0:
                        yield mk_A(W, xr, c, q, w // t0, t0)
                    if (c + q) % t0 == 0:
                        yield mk_A1(W, xr, c, q, t0)
        P5 = 5 * P
        for e in divs(D // P):
            if (x + e) % P5:
                continue
            W = P5 * e
            if W % need:
                continue
            rho = x % W
            z = ((rho + e) // P5) % e
            for c1 in dP:
                o = P // c1
                if (z + c1) % e == 0:
                    yield mk_B2(W, rho, c1, o, e)
                if gcd(5 * o, e) == 1:
                    if (5 * o * z * z + 1) % e == 0:
                        yield mk_A2(W, rho, c1, o, e)
                    if (5 * o * o * z + 1) % e == 0:
                        yield mk_A3(W, rho, c1, o, e)
    for W in divs(M):
        if W % 5 != 4 or W % need:
            continue
        P = (W + 1) // 5
        rho = x % W
        for s in divs(P):
            c1 = (-rho * s) % W
            if c1 >= 1 and c1 * s <= P and (P // s) % c1 == 0:
                yield mk_B1(W, rho, c1, s, P // (s * c1))


def find(M, x, need=1):
    """The cheapest valid family class with need | W | M that contains x mod M, or None."""
    best = None
    for typ, W, rho, P, tag in candidates(M, x, need):
        if not valid(typ, W, rho, P):
            continue
        c = (W,) + cost(typ, P)
        if best is None or c < best[0]:
            best = (c, typ, W, rho, P, tag)
    return best[1:] if best else None


def find_all(M, x, need=1):
    out = {}
    for typ, W, rho, P, tag in candidates(M, x, need):
        if valid(typ, W, rho, P):
            c = cost(typ, P)
            if (W, rho) not in out or c < out[(W, rho)][0]:
                out[(W, rho)] = (c, typ, P, tag)
    return out


if __name__ == "__main__":
    # self-test against famlib: for random classes the two searches must agree on which classes are reached
    import random
    from famlib import family_table
    random.seed(1)
    M0 = 278460
    for M in (M0 * 23, M0 * 19, M0 * 5 * 23, M0 * 11 * 23, M0 * 25 * 23, M0 * 19 * 23):
        table = family_table(M)
        by_mod = {}
        for (W, rho) in table:
            by_mod.setdefault(W, set()).add(rho)
        bad = 0
        for _ in range(300):
            x = random.randrange(2, M)
            if random.random() < 0.7:
                x = 1 + M0 * random.randrange(M // M0)
            slow = sorted((W, x % W) for W, rhos in by_mod.items() if x % W in rhos)
            fast = sorted(find_all(M, x))
            if slow != fast:
                bad += 1
                if bad < 4:
                    print("MISMATCH", M, x, "famlib only:", [v for v in slow if v not in fast],
                          "solver only:", [v for v in fast if v not in slow])
        print("M = %d: %d classes in famlib's table, 300 random residues compared, %d mismatches" % (
            M, len(table), bad))
