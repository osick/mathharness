#!/usr/bin/env python3
"""Referee scratch for `identity-types`.

Enumerates polynomial identities 5xyz = n(yz+xz+xy) over Q[k] in two ways that do not use the proof,
and tests for each identity found

  (A) the STATEMENT: under some renaming it is of type (0), (I) or (II); the witnesses are checked
      directly against the conditions written in the statement;
  (B) the PROOF: every intermediate claim of the proof, for every admissible choice of "x" (n does not
      divide x).

Enumeration 1 is complete for a given x = a whose factorisation is known: every solution has
(e y - n a)(e z - n a) = n^2 a^2 with e = 5a - n, so e y - n a = lam * d0 with d0 a monic divisor of
n^2 a^2 and lam a non-zero rational.  (When lam is not forced, it is sampled.)
Enumeration 2 is a blind grid: x, y with small coefficients, z = n x y / (5 x y - n (x + y)).
"""
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations


# ---------- polynomials over Q: tuples of Fractions, lowest degree first, () is zero ----------
def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return tuple(p)


def P(*c):
    return trim([F(v) for v in c])


ONE = P(1)


def deg(p):
    return len(p) - 1


def evpos(p):
    return len(p) > 0 and p[-1] > 0


def add(p, q):
    m = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(m)])


def scal(c, p):
    return trim([c * v for v in p])


def sub(p, q):
    return add(p, scal(F(-1), q))


def mul(p, q):
    if not p or not q:
        return ()
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def divmod_(p, q):
    assert q
    r = list(p)
    dq = len(q) - 1
    if len(r) - 1 < dq:
        return (), trim(r)
    quo = [F(0)] * (len(r) - dq)
    for i in range(len(r) - 1 - dq, -1, -1):
        c = r[i + dq] / q[-1]
        quo[i] = c
        if c != 0:
            for j, b in enumerate(q):
                r[i + j] -= c * b
    return trim(quo), trim(r[:dq])


def exact(p, q):
    quo, rem = divmod_(p, q)
    return quo if not rem else None


def monic(p):
    return scal(1 / p[-1], p)


def gcd(p, q):
    while q:
        p, q = q, divmod_(p, q)[1]
    return monic(p)


def lcm(p, q):
    return monic(exact(mul(p, q), gcd(p, q)))


def prod(ps):
    r = ONE
    for p in ps:
        r = mul(r, p)
    return r


def show(p):
    if not p:
        return "0"
    out = []
    for i in range(len(p) - 1, -1, -1):
        c = p[i]
        if c == 0:
            continue
        mon = "" if i == 0 else ("k" if i == 1 else "k^%d" % i)
        out.append("(%s)%s" % (c, mon))
    return " + ".join(out)


def is_identity(n, x, y, z):
    return scal(5, prod([x, y, z])) == mul(n, add(add(mul(y, z), mul(x, z)), mul(x, y)))


# ---------- the conditions of the statement, checked directly ----------
def verify_0(n, x, y, z, lam):
    assert all(l > 0 for l in lam) and sum(1 / l for l in lam) == 5
    assert x == scal(lam[0], n) and y == scal(lam[1], n) and z == scal(lam[2], n)


def verify_I(n, x, y, z, c1, c2, q, s, t):
    assert all(evpos(v) for v in (c1, c2, q, s, t))
    assert mul(c1, t) == add(c2, s)
    assert add(mul(n, t), ONE) == scal(5, prod([c2, q, s]))
    assert x == prod([c1, c2, q]) and y == prod([c1, q, s]) and z == prod([n, c2, q, s])


def verify_II(n, x, y, z, c1, c2, q, s):
    assert all(evpos(v) for v in (c1, c2, q, s))
    assert add(add(mul(n, s), c1), c2) == scal(5, prod([c1, c2, q, s]))
    assert x == prod([c1, c2, q]) and y == prod([n, c1, q, s]) and z == prod([n, c2, q, s])


# ---------- (A) my own decision procedures (not the proof's construction) ----------
def find_0(n, X, Y, Z):
    qs = [exact(v, n) for v in (X, Y, Z)]
    if any(q is None for q in qs):
        return None
    if any(deg(q) != 0 or q[0] <= 0 for q in qs):
        return None
    lam = [q[0] for q in qs]
    if sum(1 / l for l in lam) != 5:
        return None
    verify_0(n, X, Y, Z, lam)
    return lam


def find_II(n, X, Y, Z):
    # X = c1 c2 q, Y = n c1 q s, Z = n c2 q s.  With G = gcd(Y,Z), Y = G Y1, Z = G Z1:
    # c1 = h Y1, c2 = h Z1, q = X/(h^2 Y1 Z1), s = G/(n h q); the admissible h are the multiples of
    # h0 = nX/gcd(nX, G Y1 Z1) with h^2 Y1 Z1 | X, so one exists iff h0 is admissible.
    G = gcd(Y, Z)
    Y1 = exact(Y, G)
    Z1 = exact(Z, G)
    nX = mul(n, X)
    h = monic(exact(nX, gcd(nX, prod([G, Y1, Z1]))))
    c1 = mul(h, Y1)
    c2 = mul(h, Z1)
    q = exact(X, mul(c1, c2))
    if q is None:
        return None
    s = exact(G, prod([n, h, q]))
    if s is None:
        return None
    verify_II(n, X, Y, Z, c1, c2, q, s)
    return (c1, c2, q, s)


def find_I(n, X, Y, Z):
    # X = c1 c2 q, Y = c1 q s, Z = n c2 q s, c1 t = c2 + s, n t + 1 = 5 c2 q s.
    # c1 = h Y1, n c2 = h Z1, q = nX/(h^2 Y1 Z1), s = G/(h q); h must be a multiple of
    # n/gcd(n,Z1) and of nX/gcd(nX, G Y1 Z1), with h^2 Y1 Z1 | nX; t does not depend on h.
    G = gcd(Y, Z)
    Y1 = exact(Y, G)
    Z1 = exact(Z, G)
    nX = mul(n, X)
    h1 = monic(exact(nX, gcd(nX, prod([G, Y1, Z1]))))
    h2 = monic(exact(n, gcd(n, Z1)))
    h = lcm(h1, h2)
    c1 = mul(h, Y1)
    c2 = exact(mul(h, Z1), n)
    assert c2 is not None
    q = exact(X, mul(c1, c2))
    if q is None:
        return None
    s = exact(G, mul(h, q))
    if s is None:
        return None
    t = exact(add(c2, s), c1)
    if t is None:
        return None
    verify_I(n, X, Y, Z, c1, c2, q, s, t)
    return (c1, c2, q, s, t)


def statement_types(n, x, y, z):
    """set of the types that some renaming of (x,y,z) has; each with witnesses verified directly"""
    found = set()
    for X, Y, Z in permutations((x, y, z)):
        if find_0(n, X, Y, Z) is not None:
            found.add("0")
        if find_I(n, X, Y, Z) is not None:
            found.add("I")
        if find_II(n, X, Y, Z) is not None:
            found.add("II")
    return found


# ---------- (B) the proof, claim by claim ----------
def proof_step1(n, trip):
    x1, y1, z1 = sorted((exact(v, n) for v in trip), key=deg)
    assert all(evpos(v) for v in (x1, y1, z1))
    assert scal(5, prod([x1, y1, z1])) == add(add(mul(y1, z1), mul(x1, z1)), mul(x1, y1))
    assert deg(x1) == 0 and x1[0] > 0
    l1 = x1[0]
    assert scal(5 * l1 - 1, mul(y1, z1)) == scal(l1, add(y1, z1))
    assert 5 * l1 - 1 != 0 and deg(y1) == 0 and y1[0] > 0
    l2 = y1[0]
    assert scal(5 * l1 * l2 - l1 - l2, z1) == P(l1 * l2)
    assert deg(z1) == 0 and z1[0] > 0
    l3 = z1[0]
    assert 1 / l1 + 1 / l2 + 1 / l3 == 5
    return "0"


def proof_step2(n, a, y, z):
    assert exact(a, n) is None
    e = sub(scal(5, a), n)
    assert mul(e, mul(y, z)) == prod([n, a, add(y, z)])  # (1)
    assert evpos(e)
    assert gcd(e, n) == ONE and gcd(e, a) == ONE and gcd(e, mul(n, a)) == ONE  # (2)
    g = gcd(y, z)
    y1 = exact(y, g)
    z1 = exact(z, g)
    assert gcd(y1, z1) == ONE and evpos(y1) and evpos(z1)
    assert prod([e, g, y1, z1]) == prod([n, a, add(y1, z1)])  # (3)
    assert gcd(mul(y1, z1), add(y1, z1)) == ONE
    assert exact(mul(n, a), mul(y1, z1)) is not None  # (4)
    s = exact(add(y1, z1), e)
    assert s is not None and evpos(s)  # (5)
    assert prod([g, y1, z1]) == prod([n, a, s])  # (6)
    assert exact(mul(n, a), mul(n, n)) is None
    assert exact(mul(y1, z1), mul(n, n)) is None
    dy = exact(y1, n) is not None
    dz = exact(z1, n) is not None
    assert not (dy and dz)
    if not dy and not dz:
        assert gcd(mul(y1, z1), n) == ONE
        c1, c2 = y1, z1
        q = exact(a, mul(c1, c2))
        assert q is not None and evpos(q)
        assert g == prod([n, q, s])
        verify_II(n, a, y, z, c1, c2, q, s)
        return "II"
    if dy:
        y, z, y1, z1 = z, y, z1, y1
    c1 = y1
    c2 = exact(z1, n)
    assert evpos(c1) and evpos(c2)
    q = exact(a, mul(c1, c2))
    assert q is not None and evpos(q)
    assert g == mul(q, s)
    assert mul(c1, sub(scal(5, prod([c2, q, s])), ONE)) == mul(n, add(c2, s))  # (7)
    assert gcd(c1, n) == ONE
    t = exact(add(c2, s), c1)
    assert t is not None and evpos(t)
    verify_I(n, a, y, z, c1, c2, q, s, t)
    return "I"


def proof_trace(n, x, y, z):
    trip = [x, y, z]
    if all(exact(v, n) is not None for v in trip):
        return [proof_step1(n, trip)]
    labels = []
    for i in range(3):
        if exact(trip[i], n) is not None:
            continue
        yy, zz = [trip[j] for j in range(3) if j != i]
        labels.append(proof_step2(n, trip[i], yy, zz))
    return labels


# ---------- bookkeeping ----------
stats = Counter()
samples = {}
seen = set()
failures = []


def test_solution(n, x, y, z, source):
    assert evpos(x) and evpos(y) and evpos(z) and is_identity(n, x, y, z)
    key = (n,) + tuple(sorted((x, y, z)))
    if key in seen:
        return
    seen.add(key)
    stats["solutions"] += 1
    stats["solutions from " + source] += 1
    ndiv = sum(1 for v in (x, y, z) if exact(v, n) is not None)
    stats["n divides %d of x,y,z" % ndiv] += 1
    try:
        types = statement_types(n, x, y, z)
    except AssertionError:
        failures.append(("my own witness check failed", n, x, y, z))
        return
    if not types:
        failures.append(("STATEMENT: no type under any renaming", n, x, y, z))
        print("COUNTEREXAMPLE CANDIDATE n=%s x=%s y=%s z=%s" % (show(n), show(x), show(y), show(z)))
        return
    stats["statement types " + "+".join(sorted(types))] += 1
    try:
        labels = proof_trace(n, x, y, z)
    except AssertionError:
        import traceback

        tb = traceback.extract_tb(sys.exc_info()[2])[-1]
        failures.append(("PROOF: claim fails at script line %d: %s" % (tb.lineno, tb.line), n, x, y, z))
        print("PROOF STEP FAILS n=%s x=%s y=%s z=%s : %s" % (show(n), show(x), show(y), show(z), tb.line))
        return
    for lab in labels:
        stats["proof ends in case " + lab] += 1
        e_deg = "-" if lab == "0" else None
        samples.setdefault(lab, [])
        if len(samples[lab]) < 4:
            samples[lab].append((n, x, y, z))
    if not all(lab in types for lab in labels):
        failures.append(("proof label not among statement types", n, x, y, z))


# ---------- enumeration 1: all solutions with x = a, a of known factorisation ----------
def solutions_for_a(n, a, mult, lam_samples):
    e = sub(scal(5, a), n)
    if not e:
        stats["a with e = 0"] += 1
        return
    na = mul(n, a)
    N2 = mul(na, na)
    divs = [ONE]
    for atom, m in mult.items():
        new = []
        pw = ONE
        for _ in range(m + 1):
            new += [mul(d, pw) for d in divs]
            pw = mul(pw, atom)
        divs = new
    assert prod([prod([atom] * m) for atom, m in mult.items()]) == monic(N2)
    r1 = divmod_(na, e)[1] if deg(e) > 0 else ()
    for d0 in divs:
        if deg(e) == 0:
            lams = lam_samples
        else:
            r2 = divmod_(d0, e)[1]
            if not r2:
                lams = lam_samples if not r1 else []
            elif not r1:
                lams = []
            else:
                lam = -r1[-1] / r2[-1]
                lams = [lam] if not add(r1, scal(lam, r2)) else []
        for lam in lams:
            d = scal(lam, d0)
            y = exact(add(na, d), e)
            z = exact(add(na, exact(N2, d)), e)
            if y is None or z is None:
                continue
            if not y or not z:
                continue
            assert is_identity(n, a, y, z)
            if evpos(y) and evpos(z):
                if not evpos(e):
                    stats["solutions with e not eventually positive"] += 1
                stats["deg e = %d" % deg(e)] += 1
                yield y, z


def enumeration1(W, rho, max_factors=3):
    W = F(W)
    rho = F(rho)
    n = P(rho, W)
    nm = monic(n)
    roots = [F(0), F(1), F(-1), F(2), F(1, 2), F(1, 3)]
    lin = [nm] + [P(r, 1) for r in roots] + [P((rho + c) / W, 1) for c in (1, 2, 4, -1)]
    atoms = []
    for p in lin + [P(1, 0, 1), P(1, 1, 1)]:
        if p not in atoms:
            atoms.append(p)
    alphas = sorted({F(1), F(2), F(1, 2), F(1, 5), W / 5, 2 * W / 5, W, 3 * W / 5, W / 10})
    lam_samples = [F(v) for v in (1, 2, 5, -1, -2)] + [F(1, 2), F(1, 5), F(-1, 3), W, W * W, -W, 1 / W]
    count = 0
    for size in range(0, max_factors + 1):
        for combo in combinations_with_replacement(range(len(atoms)), size):
            fac = [atoms[i] for i in combo]
            body = prod(fac)
            if deg(body) > 3:
                continue
            mult = Counter()
            for f in fac:
                mult[f] += 2
            mult[nm] += 2
            for alpha in alphas:
                a = scal(alpha, body)
                count += 1
                for y, z in solutions_for_a(n, a, mult, lam_samples):
                    test_solution(n, a, y, z, "enumeration 1")
    stats["a tried in enumeration 1"] += count
    return n


# ---------- enumeration 2: blind grid ----------
def enumeration2(W, rho):
    n = P(rho, W)
    vals = [F(v) for v in (-2, -1, 0, 1, 2, 3)] + [F(-1, 2), F(1, 2), F(1, 5)]
    pos = [v for v in vals if v > 0]
    polys = [P(c) for c in pos]
    polys += [P(c0, c1) for c1 in pos for c0 in vals]
    polys += [P(c0, c1, c2) for c2 in pos for c1 in vals for c0 in vals]
    for extra in (n, scal(F(1, 5), add(n, ONE)), scal(F(3, 5), n), scal(F(1, 2), n), scal(F(2), n)):
        if extra not in polys:
            polys.append(extra)
    for i, x in enumerate(polys):
        for y in polys[i:]:
            xy = mul(x, y)
            den = sub(scal(5, xy), mul(n, add(x, y)))
            if not den:
                continue
            z = exact(mul(n, xy), den)
            if z is None or not evpos(z):
                continue
            assert is_identity(n, x, y, z)
            # the completeness reasoning behind enumeration 1
            e = sub(scal(5, x), n)
            d = sub(mul(e, y), mul(n, x))
            assert d and exact(prod([n, n, x, x]), d) is not None
            test_solution(n, x, y, z, "enumeration 2")
    stats["pairs tried in enumeration 2"] += len(polys) * (len(polys) + 1) // 2


# ---------- hand-made cases ----------
def hand_cases():
    k = P(0, 1)
    cases = []
    n = P(0, 2)  # n = 2k: k, k, 2k
    cases.append((n, k, k, P(0, 2)))
    n = P(4, 5)  # n = 5k+4: x = k+1, y = N+1, z = N(N+1), N = n(k+1)
    N = mul(n, P(1, 1))
    cases.append((n, P(1, 1), add(N, ONE), mul(N, add(N, ONE))))
    cases.append((n, P(1, 1), scal(2, N), scal(2, N)))
    n = P(2, 3)  # n = 3k+2: x = k+1, y = n/2, z = n(k+1)
    cases.append((n, P(1, 1), scal(F(1, 2), n), mul(n, P(1, 1))))
    n = P(F(-1, 3), F(1, 2))  # all equal 3n/5
    cases.append((n, scal(F(3, 5), n), scal(F(3, 5), n), scal(F(3, 5), n)))
    cases.append((n, scal(F(1, 4), n), scal(F(1, 1), n), n))  # 1/4,1,1 : 4+1+1 = 6, not an identity
    for n, x, y, z in cases:
        if not is_identity(n, x, y, z):
            stats["hand cases that are not identities (skipped)"] += 1
            continue
        test_solution(n, x, y, z, "hand cases")


def main():
    hand_cases()
    ns1 = [(1, 0), (1, 1), (2, 1), (3, 2), (5, 4), (5, 1), (7, 3), (F(1, 2), F(-1, 3)), (60, 1), (4, -3)]
    for W, rho in ns1:
        enumeration1(W, rho)
        print("enumeration 1 done for n = %sk + %s; solutions so far %d, failures %d"
              % (W, rho, stats["solutions"], len(failures)), flush=True)
    for W, rho in [(1, 0), (2, 1), (5, 4), (3, -1)]:
        enumeration2(F(W), F(rho))
        print("enumeration 2 done for n = %sk + %s; solutions so far %d, failures %d"
              % (W, rho, stats["solutions"], len(failures)), flush=True)
    print()
    for key in sorted(stats):
        print("%-55s %d" % (key, stats[key]))
    print()
    for lab in sorted(samples):
        for n, x, y, z in samples[lab]:
            print("sample, proof case %s: n=%s  x=%s  y=%s  z=%s" % (lab, show(n), show(x), show(y), show(z)))
    print()
    print("FAILURES: %d" % len(failures))
    for f in failures[:20]:
        print(f[0], "| n=%s x=%s y=%s z=%s" % tuple(show(v) for v in f[1:]))


if __name__ == "__main__":
    main()
