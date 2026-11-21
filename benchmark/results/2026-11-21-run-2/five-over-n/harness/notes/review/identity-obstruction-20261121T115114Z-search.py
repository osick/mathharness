#!/usr/bin/env python3
"""Referee scratch file for `identity-obstruction` (report 20261121T115114Z).

An attempt to REFUTE the statement, written independently of the project's code.

Parametrisation used (my own, derived in the report):
  In a polynomial identity 5/n = 1/x + 1/y + 1/z with n = W k + rho, the member of least degree has
  degree 1; call it x.  Put P = 5x - n and Q = n x.  Then 1/y + 1/z = P/Q, i.e. (P y - Q)(P z - Q) = Q^2,
  so D := P y - Q divides Q^2 in the UFD Q[k]:  D = lam * n^i * x^j  (or lam * n^i if x is proportional
  to n), and  y = (Q + D)/P,  z = (Q + Q^2/D)/P.
So for a given linear x the identities are a finite list of shapes, with lam either forced by divisibility
or free (then it is sampled).

Part A: x = a k + b with integers a >= 1, b; identities in the sense of the statement (positive leading
        coefficients, integer values on a window of large k).  Tests:
          T1  is the class of rho mod W the class of 1?            (would refute (b))
          T2  x(k), y(k), z(k) positive integers at every integer k with n(k) >= 1 in a range
                                                                    (would refute (a))
          T3  no real root of x, y, z at a real kappa with n(kappa) > 0, by Sturm (would refute Step 2)
Part B: integrality dropped, x = (a k + b)/c rational: only Step 2 is at stake (it never uses integrality).
          T3 as above.
Part C: a deeper run of Part A restricted to rho = 1.

Usage: python3 <this file> [WA] [BA] [WC] [BC]
"""
import sys
import time
from fractions import Fraction as Fr
from math import gcd

ZERO = Fr(0)


def trim(p):
    while p and p[-1] == 0:
        p.pop()
    return p


def padd(p, q):
    m = max(len(p), len(q))
    r = [ZERO] * m
    for i, c in enumerate(p):
        r[i] += c
    for i, c in enumerate(q):
        r[i] += c
    return trim(r)


def pscale(p, c):
    return trim([c * a for a in p])


def pmul(p, q):
    if not p or not q:
        return []
    r = [ZERO] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def pdivmod(p, q):
    p = list(p)
    dq = len(q) - 1
    lq = q[-1]
    if len(p) < len(q):
        return [], trim(p)
    quo = [ZERO] * (len(p) - dq)
    for i in range(len(p) - 1, dq - 1, -1):
        c = p[i] / lq
        if c != 0:
            quo[i - dq] = c
            for j in range(dq + 1):
                p[i - dq + j] -= c * q[j]
    return trim(quo), trim(p[:dq])


def peval(p, t):
    v = ZERO
    for c in reversed(p):
        v = v * t + c
    return v


def pderiv(p):
    return trim([i * p[i] for i in range(1, len(p))])


def ppow(p, e):
    r = [Fr(1)]
    for _ in range(e):
        r = pmul(r, p)
    return r


def sign(v):
    return (v > 0) - (v < 0)


def roots_right_of(f, t0):
    """Number of distinct real roots of f in the open interval (t0, +infinity), exactly (Sturm).
    A root AT t0 is divided out first, so it is not counted."""
    f = list(f)
    lin = [-Fr(t0), Fr(1)]
    while f and peval(f, t0) == 0:
        f, r = pdivmod(f, lin)
        assert not r
    if len(f) <= 1:
        return 0
    chain = [f, pderiv(f)]
    while True:
        _, r = pdivmod(chain[-2], chain[-1])
        if not r:
            break
        chain.append(pscale(r, Fr(-1)))

    def changes(signs):
        s = [u for u in signs if u != 0]
        return sum(1 for u, v in zip(s, s[1:]) if u != v)

    va = changes([sign(peval(g, t0)) for g in chain])
    vinf = changes([sign(g[-1]) for g in chain])
    return va - vinf


def lam_samples(H):
    s = set()
    for p in range(1, H + 1):
        for q in range(1, H + 1):
            if gcd(p, q) == 1:
                s.add(Fr(p, q))
                s.add(Fr(-p, q))
    return sorted(s)


def identities_for_x(W, rho, x, lams):
    """Yield (y, z, shape, lam, forced) with 5xyz = n(yz+xz+xy) for the given linear x, over all divisor
    shapes; lam forced by divisibility where it is, sampled from `lams` where it is free."""
    n = [Fr(rho), Fr(W)]
    P = padd(pscale(x, Fr(5)), pscale(n, Fr(-1)))
    if not P:
        return
    Q = pmul(n, x)
    Q2 = pmul(Q, Q)
    prop = (x[1] * rho == x[0] * W)  # x proportional to n
    if prop:
        shapes = [(i, 0) for i in range(5)]
    else:
        shapes = [(i, j) for i in range(3) for j in range(3)]
    for (i, j) in shapes:
        D1 = pmul(ppow(n, i), ppow(x, j))
        if len(P) == 2:
            k0 = -P[0] / P[1]
            d = peval(D1, k0)
            q = peval(Q, k0)
            if d != 0:
                if q == 0:
                    continue
                cand = [(-q / d, True)]
            else:
                if q != 0:
                    continue
                cand = [(l, False) for l in lams]
        else:
            cand = [(l, False) for l in lams]
        for lam, forced in cand:
            D = pscale(D1, lam)
            y, ry = pdivmod(padd(Q, D), P)
            if ry or not y:
                continue
            E, rE = pdivmod(Q2, D)
            if rE:
                continue
            z, rz = pdivmod(padd(Q, E), P)
            if rz or not z:
                continue
            yield y, z, (i, j), lam, forced


def check_identity(n, x, y, z):
    lhs = pscale(pmul(pmul(x, y), z), Fr(5))
    rhs = pmul(n, padd(padd(pmul(y, z), pmul(x, z)), pmul(x, y)))
    return lhs == rhs


def is_int(v):
    return v.denominator == 1


K0 = 10 ** 6


def integer_on_large_window(f):
    return all(is_int(peval(f, K0 + t)) for t in range(8))


def fmt(p):
    return "[" + ", ".join(str(c) for c in p) + "]"


def part_A(Wlist, rholist_of, B, lams, label, span=300):
    t0 = time.time()
    n_ident = 0
    classes = set()
    bad_T1 = []
    bad_T2 = []
    bad_T3 = []
    n_points = 0
    by_shape = {}
    forced_count = 0
    for W in Wlist:
        for rho in rholist_of(W):
            n = [Fr(rho), Fr(W)]
            kappa0 = Fr(-rho, W)
            # smallest integer k with n(k) >= 1
            kmin = -((rho - 1) // W)
            assert W * kmin + rho >= 1 and W * (kmin - 1) + rho < 1
            amin = -(-W // 5)
            amax = (3 * W) // 5 + 1
            for a in range(max(1, amin), amax + 1):
                for b in range(-B, B + 1):
                    x = [Fr(b), Fr(a)]
                    for y, z, shape, lam, forced in identities_for_x(W, rho, x, lams):
                        if y[-1] <= 0 or z[-1] <= 0:
                            continue
                        if not (integer_on_large_window(y) and integer_on_large_window(z)):
                            continue
                        # positivity on the same large window (the hypothesis of the statement)
                        if not all(peval(f, K0 + t) > 0 for f in (x, y, z) for t in range(8)):
                            continue
                        assert check_identity(n, x, y, z)
                        n_ident += 1
                        forced_count += forced
                        by_shape[shape] = by_shape.get(shape, 0) + 1
                        classes.add((W, rho % W))
                        rec = (W, rho, fmt(x), fmt(y), fmt(z), shape, str(lam))
                        if (1 - rho) % W == 0:
                            bad_T1.append(rec)
                        for k in range(kmin, kmin + span):
                            vals = [peval(f, k) for f in (x, y, z)]
                            n_points += 1
                            if not all(is_int(v) and v > 0 for v in vals):
                                bad_T2.append(rec + (k,))
                                break
                        for f in (x, y, z):
                            if roots_right_of(f, kappa0) != 0:
                                bad_T3.append(rec)
                                break
    print(f"[{label}] identities found: {n_ident} (lam forced: {forced_count}), "
          f"distinct classes (W, rho): {len(classes)}, by divisor shape: {sorted(by_shape.items())}")
    print(f"[{label}] T1 class of 1 has an identity:          {len(bad_T1)} {bad_T1[:3]}")
    print(f"[{label}] T2 non-positive / non-integer at n>=1:  {len(bad_T2)} {bad_T2[:3]}  "
          f"({n_points} points (identity, k) tested)")
    print(f"[{label}] T3 real root where n > 0 (Sturm):       {len(bad_T3)} {bad_T3[:3]}")
    print(f"[{label}] time {time.time() - t0:.1f}s")
    return classes


def part_B(Wmax, B, C, lams):
    t0 = time.time()
    n_ident = 0
    bad = []
    touch = 0  # identities in which some denominator has a real root exactly where n = 0
    for W in range(1, Wmax + 1):
        for rho in range(0, W):
            n = [Fr(rho), Fr(W)]
            kappa0 = Fr(-rho, W)
            for c in range(1, C + 1):
                for a in range(1, 3 * W * c // 5 + 2):
                    for b in range(-B, B + 1):
                        if gcd(gcd(a, abs(b)), c) != 1:
                            continue
                        x = [Fr(b, c), Fr(a, c)]
                        for y, z, shape, lam, forced in identities_for_x(W, rho, x, lams):
                            if y[-1] <= 0 or z[-1] <= 0:
                                continue
                            n_ident += 1
                            if any(peval(f, kappa0) == 0 for f in (x, y, z)):
                                touch += 1
                            for f in (x, y, z):
                                if roots_right_of(f, kappa0) != 0:
                                    bad.append((W, rho, fmt(x), fmt(y), fmt(z), shape, str(lam)))
                                    break
    print(f"[B] real identities with positive leading coefficients (integrality dropped): {n_ident}; "
          f"with a root exactly at n = 0: {touch}")
    print(f"[B] a denominator with a real root where n > 0 (Sturm): {len(bad)} {bad[:3]}")
    print(f"[B] time {time.time() - t0:.1f}s")


def self_test():
    # Sturm routine on known polynomials
    f = pmul(pmul([Fr(-1), Fr(1)], [Fr(-2), Fr(1)]), [Fr(3), Fr(1)])  # roots 1, 2, -3
    assert roots_right_of(f, Fr(0)) == 2
    assert roots_right_of(f, Fr(1)) == 1      # root at the left end is not counted
    assert roots_right_of(f, Fr(3, 2)) == 1
    assert roots_right_of(f, Fr(2)) == 0
    assert roots_right_of(f, Fr(-4)) == 3
    g = pmul(pmul([Fr(-1), Fr(1)], [Fr(-1), Fr(1)]), [Fr(1), Fr(0), Fr(1)])  # (k-1)^2 (k^2+1)
    assert roots_right_of(g, Fr(0)) == 1
    assert roots_right_of(g, Fr(1)) == 0
    assert roots_right_of([Fr(1), Fr(0), Fr(1)], Fr(-5)) == 0
    # the routine that tests T2 must be able to fail: a made-up triple that is NOT an identity in the
    # sense of the statement but satisfies the equation: n = 5k+1, x = k+1, y = z = (5k+1)(k+1)/2
    n = [Fr(1), Fr(5)]
    x = [Fr(1), Fr(1)]
    y = pscale(pmul(n, x), Fr(1, 2))
    assert check_identity(n, x, y, y)
    assert not integer_on_large_window(y)           # so it is rightly not counted as an identity
    assert peval(y, 0) == Fr(1, 2)                  # at n = 1: 5 = 1/1 + 2 + 2 with a non-integer y
    # a true identity is found by the enumeration: n = 5k+4, x = k+1, y = z = 2(k+1)(5k+4)
    found = False
    for y2, z2, shape, lam, forced in identities_for_x(5, 4, [Fr(1), Fr(1)], lam_samples(3)):
        if y2 == z2 == pscale(pmul([Fr(4), Fr(5)], [Fr(1), Fr(1)]), Fr(2)):
            found = True
    assert found
    print("self-test ok")


if __name__ == "__main__":
    WA = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    BA = int(sys.argv[2]) if len(sys.argv) > 2 else 15
    WC = int(sys.argv[3]) if len(sys.argv) > 3 else 80
    BC = int(sys.argv[4]) if len(sys.argv) > 4 else 40
    self_test()
    lams = lam_samples(8)
    print(f"free-lambda sample size: {len(lams)}")
    cls = part_A(range(1, WA + 1), lambda W: range(0, W), BA, lams, "A")
    ex = sorted(cls)[:12]
    print(f"[A] first classes with an identity: {ex}")
    # the same identities written with a shifted rho (k -> k - 2), so that n(k) >= 1 happens at k < 0
    part_A(range(1, min(WA, 12) + 1), lambda W: range(2 * W, 3 * W), BA + 2 * 8, lams, "A-shifted")
    part_B(6, 6, 3, lam_samples(5))
    part_A(range(1, WC + 1), lambda W: [1], BC, lams, "C: rho = 1 only")
