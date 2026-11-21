#!/usr/bin/env python3
"""Referee scratch file for `identity-obstruction` (written by the referee, independent of code/).

Tries to refute parts (a) and (b) by enumerating polynomial identities

    5 x y z = n (y z + x z + x y),   n = W k + rho,

in which x = a k + b is a given linear polynomial with integer coefficients.

Why this is the right family: in an identity the three polynomials are positive at large k, so
1/x < 5/n there and one of them is at most 3n/5 there; hence each has degree >= 1 and one of them has
degree exactly 1, and a linear integer-valued polynomial has integer coefficients.

Given x, put P = 5x - n and Q = n x.  Then 1/y + 1/z = P/Q  <=>  (P y - Q)(P z - Q) = Q^2, so
D := P y - Q is a constant multiple c of a monic divisor d of Q^2 = n^2 x^2 in Q[k], and

    y = (Q + c d) / P,      z = (Q + Q^2 / (c d)) / P.

  * P linear, x not proportional to n: divisibility by P fixes c = -Q(r)/d(r), r the root of P.
  * P a non-zero constant s (5a = W): c is free; integrality of y, z forces c = +-p/q with
    q | gcd_k d(k) and p | gcd_k (Q^2/d)(k).
  * x = lambda n: d = n^i, and the same kind of bound holds for W c.
So for every (W, rho, a, b) in the box the enumeration of identities containing x is COMPLETE.

For every identity found it tests
  (b)  rho is not 1 modulo W;
  (a)  x(k), y(k), z(k) are positive integers at every integer k with n(k) >= 1 (k up to KTEST);
  (a') x, y, z > 0 at rational points kappa slightly to the right of the zero of n (Step 2 of the proof).
It also counts identities that take a value <= 0 at the largest integer k with n(k) <= 0 (the integer
just left of the range of (a)), to show that the positivity test is not vacuous and (a) is sharp.

usage: python3 <this file> WMAX BMAX
"""
import sys
from fractions import Fraction as F
from math import gcd
from multiprocessing import Pool

KTEST = 200


def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def padd(p, q):
    m = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(m)])


def pscale(c, p):
    return trim([c * t for t in p])


def pmul(p, q):
    if not p or not q:
        return []
    r = [0] * (len(p) + len(q) - 1)
    for i, s in enumerate(p):
        for j, t in enumerate(q):
            r[i + j] += s * t
    return trim(r)


def ppow(p, e):
    r = [1]
    for _ in range(e):
        r = pmul(r, p)
    return r


def pdivmod(p, q):
    p = [F(t) for t in p]
    q = trim(q)
    out = [F(0)] * max(len(p) - len(q) + 1, 0)
    while len(p) >= len(q) and p:
        c = p[-1] / q[-1]
        s = len(p) - len(q)
        out[s] = c
        for i, t in enumerate(q):
            p[i + s] -= c * t
        p = trim(p)
    return trim(out), p


def peval(p, k):
    v = 0
    for t in reversed(p):
        v = v * k + t
    return v


def divisors(g):
    g = abs(g)
    ds = []
    i = 1
    while i * i <= g:
        if g % i == 0:
            ds.append(i)
            if i * i != g:
                ds.append(g // i)
        i += 1
    return ds


def gcd_values(p):
    g = 0
    for k in range(-30, 31):
        v = peval(p, k)
        assert v == int(v)
        g = gcd(g, abs(int(v)))
    return g


def integer_valued(p):
    # degree d and integer values at d + 1 consecutive integers  =>  integer values at all integers
    return all(F(peval(p, k)).denominator == 1 for k in range(len(p)))


def is_identity_member(p):
    return bool(p) and p[-1] > 0 and integer_valued(p)


def run(args):
    W, BMAX = args
    found = {}          # (rho, frozenset of the three polynomials) -> (x, y, z)
    for rho in range(W):
        n = [rho, W]
        for a in range(1, W + 1):
            for b in range(-BMAX, BMAX + 1):
                x = trim([b, a])
                P = trim([5 * b - rho, 5 * a - W])
                if not P:
                    continue
                Q = pmul(n, x)
                cands = []      # (c, d, Q^2/d)
                if a * rho == b * W:
                    # x = lambda n, lambda = a / W; Q^2 = lambda^2 n^4, d = n^i
                    lam2 = F(a * a, W * W)
                    for i in (1, 2, 3):
                        d = ppow(n, i)
                        dd = pscale(lam2, ppow(n, 4 - i))
                        g1 = gcd_values(ppow(n, i - 1))
                        g2 = a * a * gcd_values(ppow(n, 3 - i))
                        for p_ in divisors(g2):
                            for q_ in divisors(g1):
                                for sg in (1, -1):
                                    cands.append((F(sg * p_, q_ * W), d, dd))
                elif len(P) == 1:
                    # P constant, c free up to the integrality bound
                    for i in range(3):
                        for j in range(3):
                            d = pmul(ppow(n, i), ppow(x, j))
                            dd = pmul(ppow(n, 2 - i), ppow(x, 2 - j))
                            g1 = gcd_values(d)
                            g2 = gcd_values(dd)
                            for p_ in divisors(g2):
                                for q_ in divisors(g1):
                                    for sg in (1, -1):
                                        cands.append((F(sg * p_, q_), d, dd))
                else:
                    r = F(-P[0], P[1])
                    Qr = peval(Q, r)
                    nr, xr = peval(n, r), peval(x, r)
                    assert nr != 0 and xr != 0
                    k0 = 9973
                    Pk, Qk, nk, xk = peval(P, k0), peval(Q, k0), peval(n, k0), peval(x, k0)
                    for i in range(3):
                        for j in range(3):
                            c = -Qr / (nr ** i * xr ** j)
                            if c == 0:
                                continue
                            # cheap filter: y(k0) must be a positive integer
                            yk = (Qk + c * nk ** i * xk ** j) / Pk
                            if yk <= 0 or yk.denominator != 1:
                                continue
                            d = pmul(ppow(n, i), ppow(x, j))
                            dd = pmul(ppow(n, 2 - i), ppow(x, 2 - j))
                            cands.append((c, d, dd))
                for c, d, dd in cands:
                    y, rem = pdivmod(padd(Q, pscale(c, d)), P)
                    if rem or not is_identity_member(y):
                        continue
                    z, rem = pdivmod(padd(Q, pscale(1 / c, dd)), P)
                    if rem or not is_identity_member(z):
                        continue
                    # exact check of the identity in Q[k]
                    lhs = pscale(5, pmul(x, pmul(y, z)))
                    rhs = pmul(n, padd(pmul(y, z), padd(pmul(x, z), pmul(x, y))))
                    assert lhs == rhs, (W, rho, x, y, z)
                    key = (rho, frozenset((tuple(x), tuple(y), tuple(z))))
                    found.setdefault(key, (x, y, z))
    bad_b, bad_a, bad_real, neg_outside = [], [], [], 0
    per_class = {}
    for (rho, _), (x, y, z) in found.items():
        per_class[rho] = per_class.get(rho, 0) + 1
        n = [rho, W]
        if (rho - 1) % W == 0:
            bad_b.append((W, rho, x, y, z))
        kmin = -((rho - 1) // W)            # least integer k with W k + rho >= 1
        assert W * kmin + rho >= 1 and W * (kmin - 1) + rho <= 0
        for k in range(kmin, kmin + KTEST):
            vals = [F(peval(f, k)) for f in (x, y, z)]
            if any(v <= 0 or v.denominator != 1 for v in vals):
                bad_a.append((W, rho, k, x, y, z))
                break
            assert 5 * vals[0] * vals[1] * vals[2] == peval(n, k) * (
                vals[1] * vals[2] + vals[0] * vals[2] + vals[0] * vals[1])
        root = F(-rho, W)
        for t in (F(1, 10 ** 9), F(1, 10 ** 4), F(1, 100), F(1, 7), F(1, 3), F(1, 2), F(9, 10)):
            kap = root + t
            if any(peval(f, kap) <= 0 for f in (x, y, z)):
                bad_real.append((W, rho, kap, x, y, z))
                break
        # the largest integer k with n(k) <= 0 is kmin - 1
        if any(peval(f, kmin - 1) <= 0 for f in (x, y, z)):
            neg_outside += 1
    return W, per_class, bad_b, bad_a, bad_real, neg_outside


def main():
    WMAX, BMAX = int(sys.argv[1]), int(sys.argv[2])
    total = 0
    neg_total = 0
    classes_with = 0
    fails = []
    with Pool() as pool:
        for W, per_class, bad_b, bad_a, bad_real, neg_outside in pool.imap(run, [(W, BMAX) for W in range(1, WMAX + 1)]):
            cnt = sum(per_class.values())
            total += cnt
            neg_total += neg_outside
            classes_with += len(per_class)
            fails += [("b", t) for t in bad_b] + [("a", t) for t in bad_a] + [("real", t) for t in bad_real]
            print(f"W={W:3d}: {cnt:6d} identities, classes rho with one: {sorted(per_class)}"
                  f"  | counterexamples (b)/(a)/(real): {len(bad_b)}/{len(bad_a)}/{len(bad_real)}"
                  f"  | non-positive at the last k with n <= 0: {neg_outside}", flush=True)
    print(f"TOTAL identities: {total}; pairs (W, rho) with an identity: {classes_with}; "
          f"identities with a non-positive value at the largest k with n(k) <= 0: {neg_total}")
    print(f"COUNTEREXAMPLES: {len(fails)}")
    for f in fails[:20]:
        print("   ", f)


if __name__ == "__main__":
    main()
