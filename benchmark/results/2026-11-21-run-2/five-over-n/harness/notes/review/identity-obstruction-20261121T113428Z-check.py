#!/usr/bin/env python3
"""Referee scratch for `identity-obstruction` (written by the referee, independent of code/).

Three attempts to break the statement.

Part 0  n = 1 is not solvable (bounded brute force; the proof of (b) gives it for all X, Y, Z).

Part A  Enumerate polynomial identities WITHOUT the type-one / type-two classification.
        Every identity has a member of degree exactly 1 (compare degrees in
        5xyz = n(yz+xz+xy); positive leading coefficients cannot cancel), and the
        linear member with the smallest leading coefficient alpha has W/5 <= alpha <= 3W/5.
        For x = alpha*k + beta linear put A/B = 5/n - 1/x in lowest terms in Q[k]. All
        polynomial solutions of 1/y + 1/z = A/B are
            y = (u+v) B / (A v),   z = (u+v) B / (A u),
        u, v coprime, u v | B, A | u+v   (u = U monic divisor, v = c*V, c in Q*).
        For every eventually positive solution found:
          (real)  x, y, z must have no real root kappa with n(kappa) > 0   [Sturm, exact]
        and for every integer-valued one:
          (a)     x(k), y(k), z(k) positive integers at every integer k with n(k) >= 1
                  (checked from the first such k up to a Cauchy root bound)
          (b)     rho != 1 mod W.

Part C  Blind numeric test for the class of 1 mod W: for linear x = alpha*k + beta, is
        5/(Wk+1) - 1/x(k) a sum of two unit fractions for every k of a window?  A
        polynomial identity would give a candidate that never fails.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, ceil, floor
import sys
import time


# ---------------- polynomials over Q: lists of Fractions, low degree first ----------------
def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    m = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else F(0)) + (q[i] if i < len(q) else F(0)) for i in range(m)])


def scal(c, p):
    return trim([c * a for a in p])


def sub(p, q):
    return add(p, scal(F(-1), q))


def mul(p, q):
    if not p or not q:
        return []
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def pdivmod(p, q):
    p = trim(p)
    q = trim(q)
    assert q
    out = [F(0)] * max(len(p) - len(q) + 1, 1)
    while p and len(p) >= len(q):
        c = p[-1] / q[-1]
        d = len(p) - len(q)
        out[d] = c
        for i, b in enumerate(q):
            p[i + d] -= c * b
        p = trim(p)
    return trim(out), p


def ev(p, k):
    r = F(0)
    for a in reversed(p):
        r = r * k + a
    return r


def monic(p):
    return scal(1 / p[-1], p)


def deriv(p):
    return trim([i * p[i] for i in range(1, len(p))])


def pgcd(p, q):
    p, q = trim(p), trim(q)
    while q:
        _, r = pdivmod(p, q)
        p, q = q, r
    return monic(p) if p else p


def sign(v):
    return (v > 0) - (v < 0)


def variations(signs):
    s = [v for v in signs if v != 0]
    return sum(1 for i in range(len(s) - 1) if s[i] * s[i + 1] < 0)


def roots_right_of(p, a):
    """Number of distinct real roots of p in the open half line (a, +infinity). Exact (Sturm)."""
    p = trim(p)
    assert p
    g = pgcd(p, deriv(p))
    if len(g) > 1:
        p, r = pdivmod(p, g)
        assert not r
    chain = [p, deriv(p)]
    while chain[-1]:
        _, r = pdivmod(chain[-2], chain[-1])
        chain.append(scal(F(-1), r))
    chain.pop()
    va = variations([sign(ev(q, a)) for q in chain])
    vinf = variations([sign(q[-1]) for q in chain])
    return va - vinf


def cauchy_bound(p):
    """All real roots r of p satisfy |r| < this."""
    lead = p[-1]
    if len(p) == 1:
        return F(0)
    return 1 + max(abs(a / lead) for a in p[:-1])


def integer_valued(p):
    """A polynomial of degree d is integer-valued on Z iff it is at d+1 consecutive integers."""
    return all(ev(p, F(k)).denominator == 1 for k in range(len(p)))


def selftest():
    p = mul([F(-1), F(1)], [F(-3), F(1)])           # (k-1)(k-3)
    assert roots_right_of(p, F(0)) == 2
    assert roots_right_of(p, F(1)) == 1
    assert roots_right_of(p, F(2)) == 1
    assert roots_right_of(p, F(3)) == 0
    p2 = mul(p, [F(-1), F(1)])                       # (k-1)^2 (k-3)
    assert roots_right_of(p2, F(0)) == 2
    assert roots_right_of([F(1), F(0), F(1)], F(-100)) == 0   # k^2 + 1
    q, r = pdivmod(p, [F(-1), F(1)])
    assert q == [F(-3), F(1)] and not r
    assert integer_valued([F(0), F(1, 2), F(1, 2)])           # k(k+1)/2
    assert not integer_valued([F(0), F(1, 2)])
    print("selftest ok")


# ---------------- Part 0 ----------------
def part0(bound=120):
    hits = []
    for X in range(1, bound + 1):
        for Y in range(X, bound + 1):
            for Z in range(Y, bound + 1):
                if 5 * X * Y * Z == Y * Z + X * Z + X * Y:
                    hits.append((X, Y, Z))
    print("Part 0: positive solutions of 5XYZ = YZ+XZ+XY with X<=Y<=Z<=%d: %s" % (bound, hits))
    # with signs allowed (nonzero integers), small box: 1/X+1/Y+1/Z = 5 ?
    hits2 = []
    rng = [v for v in range(-40, 41) if v != 0]
    for X in rng:
        for Y in rng:
            for Z in rng:
                if 5 * X * Y * Z == Y * Z + X * Z + X * Y:
                    hits2.append((X, Y, Z))
    print("Part 0: nonzero integer solutions (signs allowed) in [-40,40]^3: %s" % (hits2,))


# ---------------- Part A ----------------
def part_a(WMAX, BM, CM, tmax):
    t0 = time.time()
    cs_all = sorted({F(s * p, q) for p in range(1, CM + 1) for q in range(1, CM + 1) for s in (1, -1)})
    n_cand = 0
    n_evpos = 0
    n_int = 0
    bad_real = []
    bad_a = []
    bad_b = []
    capped = 0
    classes = {}
    samples = {}
    stopped = None
    for W in range(1, WMAX + 1):
        if time.time() - t0 > tmax:
            stopped = W
            break
        for rho in range(0, W):
            n = [F(rho), F(W)]
            r0 = F(-rho, W)
            alphas = set(F(a) for a in range(ceil(F(W, 5)), floor(F(3 * W, 5)) + 1))
            alphas |= set(F(W * j, 10) for j in range(2, 7))    # rational alphas: the 'real' test only
            for alpha in sorted(alphas):
                for beta in range(-BM, BM + 1):
                    x = [F(beta), alpha]
                    A = sub(scal(F(5), x), n)
                    if not A:
                        continue
                    if x[0] * n[1] == x[1] * n[0]:          # x = lam * n
                        lam = alpha / W
                        A = [5 * lam - 1]
                        B = scal(lam, n)
                        facs = [monic(n)]
                    else:
                        B = mul(n, x)
                        facs = [monic(n), monic(x)]
                        assert len(pgcd(A, B)) == 1
                    if len(A) == 1 and A[0] < 0:
                        continue                              # A/B eventually negative
                    for assign in product((0, 1, 2), repeat=len(facs)):
                        U = [F(1)]
                        V = [F(1)]
                        for f, a in zip(facs, assign):
                            if a == 1:
                                U = mul(U, f)
                            elif a == 2:
                                V = mul(V, f)
                        if len(A) == 1:
                            cs = cs_all
                        else:
                            r = -A[0] / A[1]
                            ur, vr = ev(U, r), ev(V, r)
                            if ur == 0 or vr == 0:
                                continue
                            cs = [-ur / vr]
                        BU, rem = pdivmod(B, U)
                        assert not rem
                        BV, rem = pdivmod(B, V)
                        assert not rem
                        for c in cs:
                            n_cand += 1
                            num = add(U, scal(c, V))
                            if not num:
                                continue
                            h, rem = pdivmod(num, A)
                            if rem:
                                continue
                            y = mul(h, scal(1 / c, BV))
                            z = mul(h, BU)
                            if not (y and z and y[-1] > 0 and z[-1] > 0 and x[-1] > 0):
                                continue
                            # the identity, as polynomials
                            lhs = scal(F(5), mul(x, mul(y, z)))
                            rhs = mul(n, add(mul(y, z), add(mul(x, z), mul(x, y))))
                            assert lhs == rhs, (W, rho, x, y, z)
                            n_evpos += 1
                            # (real) no real root where n > 0
                            for p in (x, y, z):
                                if roots_right_of(p, r0) != 0:
                                    bad_real.append((W, rho, x, y, z))
                                    break
                            if not (integer_valued(x) and integer_valued(y) and integer_valued(z)):
                                continue
                            n_int += 1
                            classes.setdefault(W, set()).add(rho)
                            samples.setdefault((W, rho), (x, y, z))
                            if (rho - 1) % W == 0:
                                bad_b.append((W, rho, x, y, z))
                            kmin = ceil(F(1 - rho, W))
                            kmax = max(kmin + 40, ceil(max(cauchy_bound(p) for p in (x, y, z))))
                            if kmax - kmin > 4000:
                                kmax = kmin + 4000
                                capped += 1
                            for k in range(kmin, kmax + 1):
                                vals = [ev(p, F(k)) for p in (x, y, z)]
                                nv = W * k + rho
                                ok = all(v.denominator == 1 and v > 0 for v in vals)
                                if ok:
                                    X, Y, Z = (int(v) for v in vals)
                                    ok = 5 * X * Y * Z == nv * (Y * Z + X * Z + X * Y)
                                if not ok:
                                    bad_a.append((W, rho, k, x, y, z))
                                    break
    print("Part A: W <= %d%s, |beta| <= %d, c = +-p/q with p,q <= %d" % (
        WMAX, "" if stopped is None else " (time limit: stopped before W = %d)" % stopped, BM, CM))
    print("  candidates tried:                          %d" % n_cand)
    print("  eventually positive polynomial identities: %d" % n_evpos)
    print("  ... with a real root where n > 0:          %d" % len(bad_real))
    print("  integer-valued identities:                 %d" % n_int)
    print("  ... for a class with rho = 1 mod W:        %d" % len(bad_b))
    print("  ... not positive integers at some k with n(k) >= 1: %d  (range capped for %d)" % (len(bad_a), capped))
    for W in sorted(classes):
        if W <= 12:
            print("  W = %2d: classes with an integer-valued identity: %s" % (W, sorted(classes[W])))
    w1 = [W for W in sorted(classes) if 1 % W in classes[W]]
    print("  moduli W whose class of 1 has an identity: %s" % w1)
    for key in [(5, 2), (5, 3), (5, 4), (2, 0), (3, 0), (3, 2)]:
        if key in samples:
            x, y, z = samples[key]
            print("  sample for n = %dk + %d: x = %s, y = %s, z = %s" % (
                key[0], key[1], [str(a) for a in x], [str(a) for a in y], [str(a) for a in z]))
    for b in (bad_real[:5] + bad_a[:5] + bad_b[:5]):
        print("  COUNTEREXAMPLE CANDIDATE:", b)
    print("  time: %.0f s" % (time.time() - t0))


# ---------------- Part C ----------------
def factorize(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def two_unit_fractions(A, B, facB):
    """Is A/B = 1/y + 1/z with positive integers y, z?  (facB: factorization of B.)
    Equivalent: some divisor d of B'^2 has d = -B' mod A', for the reduced fraction A'/B'."""
    g = gcd(A, B)
    A //= g
    fac = dict(facB)
    if g > 1:
        for p, e in factorize(g).items():
            fac[p] -= e
    B //= g
    if A == 1:
        return True
    divs = [1]
    for p, e in fac.items():
        if e == 0:
            continue
        new = []
        pe = 1
        for _ in range(2 * e + 1):
            new.extend(d * pe for d in divs)
            pe *= p
        divs = new
    target = (-B) % A
    return any(d % A == target for d in divs)


def part_c(WMAX, BM, k0, k1):
    survivors = []
    longest = (0, None)
    ncand = 0
    for W in range(2, WMAX + 1):
        for alpha in range(ceil(F(W, 5)), floor(F(3 * W, 5)) + 1):
            for beta in range(-BM, BM + 1):
                ncand += 1
                fail = None
                for k in range(k0, k1 + 1):
                    nv = W * k + 1
                    xv = alpha * k + beta
                    A = 5 * xv - nv
                    if xv <= 0 or A <= 0:
                        fail = k
                        break
                    fb = factorize(nv)
                    for p, e in factorize(xv).items():
                        fb[p] = fb.get(p, 0) + e
                    if not two_unit_fractions(A, nv * xv, fb):
                        fail = k
                        break
                if fail is None:
                    survivors.append((W, alpha, beta))
                elif fail - k0 > longest[0]:
                    longest = (fail - k0, (W, alpha, beta, fail))
    print("Part C: class of 1 mod W, W <= %d, x = alpha*k+beta, |beta| <= %d, window k = %d..%d" % (
        WMAX, BM, k0, k1))
    print("  candidates (W, alpha, beta): %d" % ncand)
    print("  candidates with 5/n(k) - 1/x(k) a sum of two unit fractions for EVERY k of the window: %d %s" % (
        len(survivors), survivors[:20]))
    print("  longest run before the first failure: %d consecutive k, at (W, alpha, beta, first failing k) = %s" % longest)


if __name__ == "__main__":
    selftest()
    part0()
    sys.stdout.flush()
    part_c(40, 20, 40, 400)
    sys.stdout.flush()
    WMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    BM = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    CM = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    tmax = float(sys.argv[4]) if len(sys.argv) > 4 else 420.0
    part_a(WMAX, BM, CM, tmax)
