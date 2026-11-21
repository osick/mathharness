#!/usr/bin/env python3
"""Referee scratch for `identity-obstruction` (report 20261121T125308Z).

Enumerates polynomial solutions of 5xyz = n(yz+xz+xy), n = W k + rho, and tests
claims (a) and (b) on them.  Written from the statement only.

Why the enumeration is complete inside its box.  For large k all of 1/x, 1/y, 1/z
are positive and add up to 5/n ~ 5/(W k), so the asymptotically smallest of the
three, call it x, is linear with leading coefficient a, W/5 <= a <= 3W/5.  With
p = 5x - n and q = n x one has 1/y + 1/z = p/q, i.e. (p y - q)(p z - q) = q^2.
So d1 = p y - q is c*D with D a monic divisor of q^2 = (n x)^2 and c in Q, and
y = (q + c D)/p, z = (q + q^2/(c D))/p.  If p is not constant and D(k0) != 0 at
the root k0 of p, then c is forced (c = -q(k0)/D(k0)); otherwise c is free and
a list of small rationals is tried.

Mode `algebraic`: all solutions in Q[k] with positive leading coefficients, no
integrality asked.  Tests Step 2 of the proof: x*y*z has no real root kappa with
n(kappa) > 0 (Sturm count on (-rho/W, oo)).
Mode `integral`: only solutions that are integer valued (a polynomial identity
in the sense of the statement).  Tests (a) at every integer k with n(k) >= 1 up
to a root bound, and (b): rho = 1 mod W never occurs.

usage: search.py algebraic WMAX B CMAX
       search.py integral  WMAX B CMAX [only1]
"""
import sys
from fractions import Fraction as F


def strip(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    m = max(len(p), len(q))
    return strip([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(m)])


def scale(c, p):
    return strip([c * t for t in p])


def sub(p, q):
    return add(p, scale(-1, q))


def mul(p, q):
    if not p or not q:
        return []
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, s in enumerate(p):
        for j, t in enumerate(q):
            r[i + j] += s * t
    return strip(r)


def divmod_(a, b):
    a = strip(a)
    b = strip(b)
    assert b
    qq = [F(0)] * max(len(a) - len(b) + 1, 0)
    while a and len(a) >= len(b):
        d = len(a) - len(b)
        c = a[-1] / b[-1]
        qq[d] = c
        for i, t in enumerate(b):
            a[i + d] -= c * t
        a = strip(a)
    return strip(qq), a


def ev(p, t):
    r = F(0)
    for c in reversed(p):
        r = r * t + c
    return r


def deriv(p):
    return strip([i * p[i] for i in range(1, len(p))])


def gcd(p, q):
    p, q = strip(p), strip(q)
    while q:
        _, r = divmod_(p, q)
        p, q = q, r
    return scale(1 / p[-1], p) if p else p


def roots_right_of(p, t):
    """Number of distinct real roots of p in the open interval (t, +oo) (Sturm)."""
    g = gcd(p, deriv(p))
    s, rem = divmod_(p, g)
    assert not rem
    seq = [s, deriv(s)]
    while seq[-1]:
        _, r = divmod_(seq[-2], seq[-1])
        seq.append(scale(-1, r))
    seq.pop()

    def var(signs):
        signs = [u for u in signs if u != 0]
        return sum(1 for u, v in zip(signs, signs[1:]) if u * v < 0)

    def sgn(v):
        return (v > 0) - (v < 0)

    return var([sgn(ev(f, t)) for f in seq]) - var([sgn(f[-1]) for f in seq])


def integer_valued(p):
    return all(ev(p, F(k)).denominator == 1 for k in range(len(p)))


def solutions(W, rho, a, b, cs_free):
    n = [F(rho), F(W)]
    x = [F(b), F(a)]
    p = sub(scale(5, x), n)
    if not p or p[-1] < 0:
        return
    q = mul(n, x)
    q2 = mul(q, q)
    nh = [F(rho, W), F(1)]
    xh = [F(b, a), F(1)]
    if nh == xh:
        ds = [(i, 0) for i in range(5)]
    else:
        ds = [(i, j) for i in range(3) for j in range(3)]
    for (i, j) in ds:
        D = [F(1)]
        for _ in range(i):
            D = mul(D, nh)
        for _ in range(j):
            D = mul(D, xh)
        E, rem = divmod_(q2, D)
        assert not rem
        if len(p) == 2:
            k0 = -p[0] / p[1]
            Dk, qk = ev(D, k0), ev(q, k0)
            if Dk != 0:
                if qk == 0:
                    continue
                cs = [-qk / Dk]
            elif qk == 0:
                cs = cs_free
            else:
                continue
        else:
            cs = cs_free
        for c in cs:
            y, r1 = divmod_(add(q, scale(c, D)), p)
            if r1:
                continue
            z, r2 = divmod_(add(q, scale(1 / c, E)), p)
            if r2:
                continue
            if not y or not z or y[-1] <= 0 or z[-1] <= 0:
                continue
            lhs = scale(5, mul(x, mul(y, z)))
            rhs = mul(n, add(mul(y, z), add(mul(x, z), mul(x, y))))
            assert lhs == rhs, (W, rho, a, b, i, j, c)
            yield n, x, y, z


def root_bound(p):
    """Cauchy: every real root has absolute value < 1 + max |a_i / a_d|."""
    return 1 + max(abs(t / p[-1]) for t in p[:-1]) if len(p) > 1 else F(1)


def main():
    mode = sys.argv[1]
    wmax, bmax, cmax = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    only1 = len(sys.argv) > 5 and sys.argv[5] == "only1"
    cs_free = sorted({F(u, v) for u in range(1, cmax + 1) for v in range(1, cmax + 1)})
    cs_free = cs_free + [-c for c in cs_free]
    found = 0
    bad = 0
    with_one = 0
    classes = {}
    for W in range(1, wmax + 1):
        rhos = [1 % W] if only1 else range(W)
        for rho in rhos:
            for a in range(-(-W // 5), (3 * W) // 5 + 1):
                if a < 1:
                    continue
                for b in range(-bmax, bmax + 1):
                    for n, x, y, z in solutions(W, rho, a, b, cs_free):
                        if mode == "algebraic":
                            found += 1
                            xyz = mul(x, mul(y, z))
                            if roots_right_of(xyz, F(-rho, W)) != 0:
                                bad += 1
                                print("STEP 2 VIOLATED:", W, rho, x, y, z)
                        else:
                            if not (integer_valued(y) and integer_valued(z)):
                                continue
                            found += 1
                            classes[(W, rho)] = classes.get((W, rho), 0) + 1
                            if (rho - 1) % W == 0:
                                with_one += 1
                                print("IDENTITY FOR A CLASS CONTAINING 1:", W, rho, x, y, z)
                            kmin = -((rho - 1) // W)  # least integer k with W k + rho >= 1
                            assert W * kmin + rho >= 1 and W * (kmin - 1) + rho < 1
                            top = max(root_bound(f) for f in (x, y, z))
                            k = kmin
                            while k <= max(top, kmin) + 1:
                                vals = [ev(f, F(k)) for f in (x, y, z)]
                                if not all(v.denominator == 1 and v > 0 for v in vals):
                                    bad += 1
                                    print("(a) VIOLATED:", W, rho, "k =", k, x, y, z, vals)
                                    break
                                assert 5 * vals[0] * vals[1] * vals[2] == (W * k + rho) * (
                                    vals[1] * vals[2] + vals[0] * vals[2] + vals[0] * vals[1])
                                k += 1
        if W % 5 == 0 or W == wmax:
            print(f"  W <= {W}: found {found}, violations {bad}, class-of-1 identities {with_one}", flush=True)
    print(f"mode {mode}: W <= {wmax}, |b| <= {bmax}, free c with num, den <= {cmax}"
          + (", only the class of 1" if only1 else ""))
    print(f"solutions tested: {found}; violations: {bad}; identities for a class containing 1: {with_one}")
    if mode == "integral" and not only1:
        small = sorted(k for k in classes if k[0] <= 10)
        print("classes (W, rho) with W <= 10 that have an identity:", small)


if __name__ == "__main__":
    main()
