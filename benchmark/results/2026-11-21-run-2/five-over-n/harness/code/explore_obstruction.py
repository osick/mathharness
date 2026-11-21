"""Try to break the statement `identity-obstruction` (exploration; nothing here is a proof).

Statement under test.  Let n = W*k + rho with W >= 1.  If polynomials satisfy the hypotheses of type one
(c1*t = c2 + s, n*t + 1 = 5*c2*q*s) or of type two (n*s + c1 + c2 = 5*c1*c2*q*s) identically in k and are
positive for all large k, then they are positive at EVERY k with n(k) >= 1; in particular rho is not
congruent to 1 modulo W (because 1 is not solvable).

Four searches, each looking for a counterexample:

  1. type two, all c1, c2, q, s = a*k + b in a box of integer coefficients (no pruning by degree);
  2. type one, all c1, c2, q, t = a*k + b in the same box, s = c1*t - c2 (so s has degree <= 2);
  3. type one with quadratic s and t over the rationals: c1, q constant, c2 = alpha*k + beta,
     e = 5*c1*c2*q - n constant, s = (n*c2 + c1)/e, t = (c2 + s)/c1  (checked at the real point n = 1);
  4. the candidates of code/famlib.py (the seven families) for many moduli: is there one with rho = 1 mod W
     whose identity holds with positive leading coefficients, whatever the signs of the constant terms?

Run:  python3 code/explore_obstruction.py [A B]     (box: leading coefficient 0..A, constant -B..B)
"""
import sys
from fractions import Fraction
from itertools import product

sys.path.insert(0, "code")
import famlib  # noqa: E402


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                out[i + j] += a * b
    return trim(out)


def scale(c, p):
    return trim([c * a for a in p])


def divide(p, d):
    """The quotient p/d over the rationals, or None if d does not divide p."""
    p = [Fraction(a) for a in trim(p)]
    d = trim(d)
    if d == [0]:
        return None
    quo = [Fraction(0)] * max(1, len(p) - len(d) + 1)
    while len(p) >= len(d) and trim(p) != [0]:
        p = trim(p)
        if len(p) < len(d):
            break
        f = p[-1] / d[-1]
        sh = len(p) - len(d)
        quo[sh] = f
        for i, b in enumerate(d):
            p[i + sh] -= f * b
        p = trim(p)
    if trim(p) != [0]:
        return None
    return trim(quo)


def ev(p, k):
    v = 0
    for a in reversed(p):
        v = v * k + a
    return v


def lead_pos(p):
    return trim(p)[-1] > 0


def box(A, B):
    """All a*k + b with 0 <= a <= A, -B <= b <= B that are positive for large k."""
    out = []
    for a in range(A + 1):
        for b in range(-B, B + 1):
            if a == 0 and b <= 0:
                continue
            out.append(trim([b, a]))
    return out


def linear_class(n):
    """(W, rho) if n = W*k + rho with integers W >= 1 and rho, else None."""
    n = trim(n)
    if len(n) != 2:
        return None
    rho, W = n
    if W.denominator != 1 or rho.denominator != 1 or W < 1:
        return None
    return int(W), int(rho)


def kmin(W, rho):
    """The least integer k with W*k + rho >= 1."""
    return -((rho - 1) // W)


def report(kind, W, rho, polys, found):
    """Check positivity at every integer k with 1 <= n(k), over 80 values of k; record what happens."""
    found["identities"] += 1
    k0 = kmin(W, rho)
    bad = [k for k in range(k0, k0 + 80) if any(ev(p, k) <= 0 for name, p in polys.items() if name != "t")
           or ("t" in polys and ev(polys["t"], k) < 0)]
    if bad:
        found["not positive"].append((kind, W, rho, polys, bad[:3]))
    if (rho - 1) % W == 0:
        found["class of 1"].append((kind, W, rho, polys))


def search_type_two(A, B, found):
    polys = box(A, B)
    for c1, c2, q, s in product(polys, repeat=4):
        if c1 > c2:
            continue                                  # the hypothesis is symmetric in c1, c2
        num = add(scale(5, mul(mul(c1, c2), mul(q, s))), scale(-1, add(c1, c2)))
        n = divide(num, s)
        if n is None:
            continue
        cls = linear_class(n)
        if cls is None:
            continue
        report("two", cls[0], cls[1], dict(c1=c1, c2=c2, q=q, s=s), found)


def search_type_one(A, B, found):
    polys = box(A, B)
    for c1, c2, q, t in product(polys, repeat=4):
        s = add(mul(c1, t), scale(-1, c2))
        if s == [0] or not lead_pos(s):
            continue
        num = add(scale(5, mul(mul(c2, q), s)), [-1])
        n = divide(num, t)
        if n is None:
            continue
        cls = linear_class(n)
        if cls is None:
            continue
        report("one", cls[0], cls[1], dict(c1=c1, c2=c2, q=q, s=s, t=t), found)


def search_quadratic(A, B, found):
    """Type one with e = 5*c1*c2*q - n constant: rational polynomials, checked where n = 1 and beyond."""
    for c1, q, alpha in product(range(1, B + 1), range(1, B + 1), range(1, A + 1)):
        for beta in range(-3 * B, 3 * B + 1):
            for e in range(1, 6 * B + 1):
                c2 = [Fraction(beta), Fraction(alpha)]
                n = add(scale(5 * c1 * q, c2), [Fraction(-e)])
                s = scale(Fraction(1, e), add(mul(n, c2), [Fraction(c1)]))
                t = scale(Fraction(1, c1), add(c2, s))
                assert mul([Fraction(c1)], t) == add(c2, s)
                assert add(mul(n, t), [1]) == scale(5 * q, mul(c2, s))
                found["identities"] += 1
                W, rho = n[1], n[0]
                x1 = (1 - rho) / W                    # the real point with n = 1
                for x in [x1 + Fraction(j, 7) for j in range(0, 60)]:
                    if not (ev(c2, x) > 0 and ev(s, x) > 0 and ev(t, x) > 0):
                        found["not positive"].append(("one, quadratic", W, rho, dict(c1=c1, q=q, c2=c2, e=e), x))
                        break


def identity_holds(typ, W, rho, P):
    n = [rho, W]
    for name, p in P.items():
        if not lead_pos(p):
            return False
    if typ == 1:
        if trim(mul(P["c1"], P["t"])) != add(P["c2"], P["s"]):
            return False
        return add(mul(n, P["t"]), [1]) == scale(5, mul(mul(P["c2"], P["q"]), P["s"]))
    lhs = add(add(mul(n, P["s"]), P["c1"]), P["c2"])
    return lhs == scale(5, mul(mul(P["c1"], P["c2"]), mul(P["q"], P["s"])))


def search_families(found, limit):
    """Every candidate of famlib with modulus W | M, for M = 5m, m <= limit, and some large moduli."""
    moduli = [5 * m for m in range(1, limit + 1)] + [278460, 278460 * 23, 278460 * 19, 278460 * 11,
                                                      278460 * 437, 5 * 2 ** 6 * 3 ** 4 * 7 * 11 * 13]
    seen = set()
    for M in moduli:
        for typ, W, rho, P, tag in famlib.families(M):
            key = (typ, W, rho, tag, tuple(tuple(v) for v in P.values()))
            if key in seen:
                continue
            seen.add(key)
            if not identity_holds(typ, W, rho, P):
                continue
            found["identities"] += 1
            if (rho - 1) % W == 0:
                found["class of 1"].append((tag, W, rho, P))
            k0 = kmin(W, rho)
            for k in range(k0, k0 + 6):
                vals = {name: ev(p, k) for name, p in P.items()}
                if any(v <= 0 for name, v in vals.items() if name != "t") or vals.get("t", 0) < 0:
                    found["not positive"].append((tag, W, rho, P, k))
                    break


def main():
    A = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    B = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
    total_bad = 0
    for name, fn in [("1. type two, box", lambda f: search_type_two(A, B, f)),
                     ("2. type one, box", lambda f: search_type_one(A, B, f)),
                     ("3. type one, quadratic s and t", lambda f: search_quadratic(A, B, f)),
                     ("4. the seven families of famlib", lambda f: search_families(f, limit))]:
        found = {"identities": 0, "not positive": [], "class of 1": []}
        fn(found)
        print("%s: %d identities; not positive at some k with n(k) >= 1: %d; class of 1: %d"
              % (name, found["identities"], len(found["not positive"]), len(found["class of 1"])))
        for item in found["not positive"][:5] + found["class of 1"][:5]:
            print("    COUNTEREXAMPLE?", item)
        total_bad += len(found["not positive"]) + len(found["class of 1"])
    print("box: leading coefficient 0..%d, constant -%d..%d; famlib moduli 5m for m <= %d" % (A, B, B, limit))
    print("no counterexample found" if total_bad == 0 else "COUNTEREXAMPLES: %d" % total_bad)


if __name__ == "__main__":
    main()
