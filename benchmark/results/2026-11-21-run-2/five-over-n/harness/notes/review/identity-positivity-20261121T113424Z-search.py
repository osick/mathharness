#!/usr/bin/env python3
"""Referee scratch for `identity-positivity`.

Exhaustive search for polynomial identities of type two / type one over a
coefficient grid, written so that it does NOT use the degree analysis of the
proof under review.

Type two:  n s + c1 + c2 = 5 c1 c2 q s.
  For every (n, c1, c2) on the grid ALL pairs (q, s) in Q[k]^2 that satisfy
  the identity are produced:  e := 5 c1 c2 q - n must satisfy e s = c1 + c2,
  so e = lam * d with d a monic divisor of c1 + c2 in Q[k] and lam a non-zero
  rational, and then c1 c2 | n + lam d, which is a linear condition on lam.

Type one:  c1 t = c2 + s,  n t + 1 = 5 c2 q s.
  For every (n, c2, s) on the grid ALL triples (c1, q, t) are produced:
  c1 = lam * d with d a monic divisor of c2 + s, t = m / lam (m the cofactor),
  and then c2 s | n m + lam, again a linear condition on lam.

For every identity found whose polynomials satisfy the hypotheses (eventually
positive) the claim is tested exactly: each polynomial must be > 0 on the
whole open half-line {kappa real : n(kappa) > 0}.  Positivity on a half-line
is decided exactly with a Sturm sequence over Q and cross-checked.

Usage: python3 <this file> two|one [small]
"""
import sys
from fractions import Fraction as F
from collections import Counter


# ---------- polynomials over Q: tuples of Fractions, low degree first ----------

def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return tuple(p)


def add(a, b):
    m = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(m)])


def scal(c, a):
    return trim([c * x for x in a])


def sub(a, b):
    return add(a, scal(-1, b))


def mul(a, b):
    if not a or not b:
        return ()
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            r[i + j] += x * y
    return trim(r)


def divmod_(a, b):
    assert b, "division by the zero polynomial"
    a = list(a)
    db = len(b) - 1
    lb = b[-1]
    q = [F(0)] * max(len(a) - db, 0)
    while a and len(a) - 1 >= db:
        c = a[-1] / lb
        sh = len(a) - 1 - db
        q[sh] = c
        for i, y in enumerate(b):
            a[sh + i] -= c * y
        assert a[-1] == 0
        a.pop()
        while a and a[-1] == 0:
            a.pop()
    return trim(q), trim(a)


def rem(a, b):
    return divmod_(a, b)[1]


def deg(p):
    return len(p) - 1


def ep(p):
    """eventually positive: non-zero with positive leading coefficient"""
    return len(p) > 0 and p[-1] > 0


def ev(p, x):
    r = F(0)
    for c in reversed(p):
        r = r * x + c
    return r


def deriv(p):
    return trim([i * p[i] for i in range(1, len(p))])


def shift(p, a):
    """p(x + a)"""
    r = ()
    lin = (a, F(1))
    for c in reversed(p):
        r = add(mul(r, lin), (c,))
    return r


def monic(p):
    return scal(1 / p[-1], p)


def pgcd(a, b):
    while b:
        a, b = b, rem(a, b)
    return monic(a)


# ---------- exact positivity on a half-line ----------

def variations(signs):
    s = [x for x in signs if x != 0]
    return sum(1 for i in range(1, len(s)) if s[i] != s[i - 1])


def sgn(x):
    return (x > 0) - (x < 0)


def count_roots_pos(g):
    """number of distinct real roots of the non-zero polynomial g in (0, +oo)"""
    if deg(g) == 0:
        return 0
    h = divmod_(g, pgcd(g, deriv(g)))[0]  # squarefree part
    chain = [h, deriv(h)]
    while chain[-1]:
        chain.append(scal(-1, rem(chain[-2], chain[-1])))
    chain.pop()
    v0 = variations([sgn(p[0]) for p in chain])
    vinf = variations([sgn(p[-1]) for p in chain])
    return v0 - vinf


SAMPLES = [F(1, 10 ** 9), F(1, 10 ** 6), F(1, 1000), F(1, 100), F(1, 10), F(1, 3), F(1, 2), F(1),
           F(3, 2), F(2), F(3), F(5), F(10), F(100), F(10 ** 4), F(10 ** 8)]


def pos_on(p, k0):
    """True iff p(kappa) > 0 for every real kappa > k0 (exact), with cross-checks"""
    if not p:
        return False
    g = shift(p, k0)
    res = g[-1] > 0 and count_roots_pos(g) == 0
    # cross-check 1: sampled values
    vals = [ev(g, x) for x in SAMPLES]
    if res:
        assert all(v > 0 for v in vals), ("Sturm says positive but a sample is not", p, k0)
    # cross-check 2: closed form for degree <= 2
    d = deg(g)
    if d == 0:
        exp = g[0] > 0
    elif d == 1:
        exp = g[1] > 0 and g[0] >= 0
    elif d == 2:
        a, b, c = g[2], g[1], g[0]
        exp = a > 0 and (b * b - 4 * a * c < 0 or (b >= 0 and c >= 0))
    else:
        exp = res
    assert exp == res, ("Sturm and closed form disagree", p, k0, res, exp)
    return res


# ---------- monic divisors in Q[k] of a polynomial of degree <= 3 ----------

def int_divisors(n):
    n = abs(n)
    return [d for d in range(1, n + 1) if n % d == 0]


def lcm(a, b):
    from math import gcd
    return a * b // gcd(a, b)


def factor_small(f):
    g = monic(f)
    roots = []
    m0 = 0
    while g[0] == 0:
        g = g[1:]
        m0 += 1
    if m0:
        roots.append((F(0), m0))
    if deg(g) >= 1:
        L = 1
        for c in g:
            L = lcm(L, c.denominator)
        ints = [int(c * L) for c in g]
        cands = set()
        for p in int_divisors(ints[0]):
            for q in int_divisors(ints[-1]):
                cands.add(F(p, q))
                cands.add(F(-p, q))
        for r in sorted(cands):
            m = 0
            while deg(g) >= 1 and ev(g, r) == 0:
                g, rr = divmod_(g, (-r, F(1)))
                assert not rr
                m += 1
            if m:
                roots.append((r, m))
    # what is left is monic without rational root; irreducible iff degree <= 3
    assert deg(g) in (0, 2, 3), g
    return roots, g


def monic_divisors(f):
    roots, left = factor_small(f)
    divs = [(F(1),)]
    for r, m in roots:
        lin = (-r, F(1))
        new = []
        for d in divs:
            cur = d
            for _ in range(m + 1):
                new.append(cur)
                cur = mul(cur, lin)
        divs = new
    if deg(left) >= 1:
        divs = divs + [mul(d, left) for d in divs]
    # sanity: every one divides f, all distinct
    assert len(set(divs)) == len(divs)
    for d in divs:
        assert not rem(f, d)
    return divs


def solve_lam(r0, r1):
    """all rational lam with r0 + lam * r1 = 0: a list, or 'free'"""
    if not r1:
        return 'free' if not r0 else []
    i = next(i for i, x in enumerate(r1) if x != 0)
    lam = -(r0[i] if i < len(r0) else F(0)) / r1[i]
    return [lam] if not add(r0, scal(lam, r1)) else []


FREE = [F(1, 1000), F(1, 7), F(1, 2), F(1), F(2), F(7), F(1000), F(-1, 1000), F(-1, 2), F(-1), F(-3), F(-1000)]


def show(p):
    return "[" + ", ".join(str(c) for c in p) + "]"


# ---------- grids ----------

def grids(small):
    if small:
        NL = [F(-1), F(0), F(1)]
        LEAD = [F(1, 5), F(1)]
        NS = [(rho, W) for W in (F(1), F(5)) for rho in (F(-1), F(0), F(1), F(4))]
    else:
        NL = [F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(2)]
        LEAD = [F(1, 5), F(1, 2), F(1), F(2)]
        NS = [(rho, W) for W in (F(1, 2), F(1), F(5))
              for rho in (F(-3), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(4))]
    polys = [(a,) for a in LEAD]
    polys += [(b, a) for a in LEAD for b in NL]
    polys += [(c, b, a) for a in LEAD for b in NL for c in NL]
    tri = (F(-1), F(0), F(1))
    polys += [(d, c, b, F(1)) for b in tri for c in tri for d in tri]
    return polys, NS


# ---------- type two ----------

def search_two(small):
    polys, NS = grids(small)
    found = Counter()       # degree patterns of identities satisfying the hypotheses
    nonhyp = 0              # identities where q or s is not eventually positive
    nonhyp_bad = 0          # ... among them: an EVENTUALLY POSITIVE one of the four is <= 0 somewhere on n > 0
    nonhyp_example = None
    bad = []
    combos = 0
    for i, c1 in enumerate(polys):
        for c2 in polys[i:]:
            sm = add(c1, c2)
            P = mul(c1, c2)
            divs = monic_divisors(sm)
            rds = [rem(d, P) for d in divs]
            for n in NS:
                combos += 1
                k0 = -n[0] / n[1]
                rn = rem(n, P)
                for d, rd in zip(divs, rds):
                    lams = solve_lam(rn, rd)
                    if lams == 'free':
                        lams = FREE
                    for lam in lams:
                        if lam == 0:
                            continue
                        e = scal(lam, d)
                        q, r1 = divmod_(add(n, e), scal(5, P))
                        s, r2 = divmod_(sm, e)
                        assert not r1 and not r2
                        # the identity itself, checked directly
                        assert add(add(mul(n, s), c1), c2) == scal(5, mul(mul(mul(c1, c2), q), s))
                        allp = (c1, c2, q, s)
                        if all(ep(p) for p in allp):
                            found[tuple(deg(p) for p in allp)] += 1
                            if not all(pos_on(p, k0) for p in allp):
                                bad.append((n, c1, c2, q, s))
                        else:
                            nonhyp += 1
                            if any(ep(p) and not pos_on(p, k0) for p in allp):
                                nonhyp_bad += 1
                                if nonhyp_example is None:
                                    nonhyp_example = (n, c1, c2, q, s)
    print("TYPE TWO  grid polynomials:", len(polys), " n's:", len(NS), " (n,c1,c2) combinations:", combos)
    print("identities satisfying the hypotheses:", sum(found.values()))
    for pat, cnt in sorted(found.items()):
        print("   degrees (c1,c2,q,s) =", pat, ":", cnt)
    print("identities with q or s NOT eventually positive (a hypothesis dropped):", nonhyp)
    print("   of these, with an eventually positive polynomial that is <= 0 somewhere on n>0:", nonhyp_bad)
    if nonhyp_example:
        print("   first such: n,c1,c2,q,s =", *map(show, nonhyp_example))
    print("COUNTEREXAMPLES to the claim:", len(bad))
    for b in bad[:20]:
        print("   n,c1,c2,q,s =", *map(show, b))


# ---------- type one ----------

def search_one(small):
    polys, NS = grids(small)
    found = Counter()
    nonhyp = 0
    nonhyp_bad = 0
    nonhyp_example = None
    bad = []
    combos = 0
    one = (F(1),)
    for i, c2 in enumerate(polys):
        for s in polys[i:]:
            sm = add(c2, s)
            P = mul(c2, s)
            divs = monic_divisors(sm)
            cof = [divmod_(sm, d)[0] for d in divs]
            r_one = rem(one, P)
            for n in NS:
                combos += 1
                k0 = -n[0] / n[1]
                for d, m in zip(divs, cof):
                    # c1 = lam d, t = m / lam, need 5 c2 s | n m / lam + 1  <=>  c2 s | n m + lam
                    lams = solve_lam(rem(mul(n, m), P), r_one)
                    if lams == 'free':
                        lams = FREE
                    for lam in lams:
                        if lam == 0:
                            continue
                        c1 = scal(lam, d)
                        t = scal(1 / lam, m)
                        q, r1 = divmod_(add(mul(n, t), one), scal(5, P))
                        assert not r1
                        # both identities, checked directly
                        assert mul(c1, t) == add(c2, s)
                        assert add(mul(n, t), one) == scal(5, mul(mul(c2, q), s))
                        allp = (c1, c2, q, s, t)
                        if all(ep(p) for p in (c1, c2, q, s)):   # t is NOT assumed eventually positive
                            found[tuple(deg(p) for p in allp)] += 1
                            if not all(pos_on(p, k0) for p in allp):
                                bad.append((n, c1, c2, q, s, t))
                        else:
                            nonhyp += 1
                            if any(ep(p) and not pos_on(p, k0) for p in allp):
                                nonhyp_bad += 1
                                if nonhyp_example is None:
                                    nonhyp_example = (n, c1, c2, q, s, t)
    print("TYPE ONE  grid polynomials:", len(polys), " n's:", len(NS), " (n,c2,s) combinations:", combos)
    print("identities satisfying the hypotheses:", sum(found.values()))
    for pat, cnt in sorted(found.items()):
        print("   degrees (c1,c2,q,s,t) =", pat, ":", cnt)
    print("identities with c1 or q NOT eventually positive (a hypothesis dropped):", nonhyp)
    print("   of these, with an eventually positive polynomial that is <= 0 somewhere on n>0:", nonhyp_bad)
    if nonhyp_example:
        print("   first such: n,c1,c2,q,s,t =", *map(show, nonhyp_example))
    print("COUNTEREXAMPLES to the claim:", len(bad))
    for b in bad[:20]:
        print("   n,c1,c2,q,s,t =", *map(show, b))


def selftest():
    # positivity routine on hand-made cases
    assert pos_on((F(0), F(1)), F(0))             # k > 0 on k > 0
    assert not pos_on((F(-1), F(1)), F(0))        # k - 1 on k > 0
    assert pos_on((F(1), F(0), F(1)), F(-5))      # k^2 + 1
    assert not pos_on((F(1), F(-2), F(1)), F(0))  # (k-1)^2 vanishes at 1
    assert pos_on((F(1), F(2), F(1)), F(-1))      # (k+1)^2 on k > -1
    assert not pos_on((F(0), F(-1), F(0), F(1)), F(0))   # k^3 - k
    assert pos_on((F(0), F(1), F(0), F(1)), F(0))        # k^3 + k
    assert not pos_on((F(-2), F(0), F(0), F(1)), F(0))   # k^3 - 2 (irrational root)
    # divisors
    f = mul((F(-1), F(1)), mul((F(-1), F(1)), (F(2), F(1))))  # (k-1)^2 (k+2)
    assert len(monic_divisors(f)) == 6
    assert len(monic_divisors((F(1), F(0), F(1)))) == 2      # k^2+1
    assert len(monic_divisors((F(3),))) == 1
    assert len(monic_divisors((F(0), F(0), F(2)))) == 3      # 2k^2
    # a known type-two identity: n = 5k+4, c1 = 1, c2 = k+1, q = 1, s = k+2
    n, c1, c2, q, s = (F(4), F(5)), (F(1),), (F(1), F(1)), (F(1),), (F(2), F(1))
    assert add(add(mul(n, s), c1), c2) == scal(5, mul(mul(mul(c1, c2), q), s))
    print("selftest ok")


if __name__ == "__main__":
    selftest()
    which = sys.argv[1]
    small = len(sys.argv) > 2 and sys.argv[2] == "small"
    if which == "two":
        search_two(small)
    else:
        search_one(small)
