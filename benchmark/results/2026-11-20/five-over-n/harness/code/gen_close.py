"""Whole residue classes modulo 608435100 among the fifteen that `cover_608435100` leaves, closed with
auxiliary moduli: a class r mod L (L = 608435100) is split into its sub-classes modulo L*p1, the sub-classes
that lie in no class of an identity family are split again by p2, and so on, until every piece lies in a
class of one of the seven kinds of identity families (or consists of multiples of a prime p_i).  The family
classes have moduli that do not divide L; they are auxiliary lemmas `aux_M_r`, not results `mod_M_r`, so
the least common multiple of the moduli of the results stays L.  The results are `mod_608435100_r`.

Certificates (n = M t + r; all letters positive integers, polynomials in t with coefficients >= 0):
  B  (w, e1, e2):    e1 f1 = e2 f2 = w, s = (e1 + n e2)/(5w - 1)                      family B, modulus 5w - 1
  A  (a, b, k):      c = (a + b)/k, d = (n + k)/(5ab)                                 family A, modulus 5ab
  C  (a, b, k):      c = (a + b)/k, d = (nk + 1)/(5ab)                                family C, modulus 5ab
  C2 (b, d, m):      m k = 5 b^2 d + 1, c = (n + m)/(5bd), a = c k - b                family C, modulus 5bd
  A2 (b, d, k):      a = (n + k)/(5bd), c = (a + b)/k                                 family A, modulus 5bdk
  C3 (c, d, m, b0):  b = m t + b0, k = (5 d b^2 + 1)/m, a = c k - b (a, k quadratic)  family C, modulus 5cdm
  D  (m, e1, e2):    x = (n + m)/5 = e1 f1 = e2 f2, s = (e1 + n e2)/m                 family D, modulus 5 e1 e2 m

usage: python3 code/gen_close.py            check everything with exact integers, print the tables
       python3 code/gen_close.py --write    also write lean/FiveOverN/Closed.lean
"""
import re
import sys
from math import gcd
from cutlib import is_solution

L = 608435100
LEFT = [1, 95233321, 121687021, 224160301, 256183201, 262587781, 280409221, 377870221, 384274801,
        421866901, 448320601, 486748081, 543553921, 570007621, 581981401]
OUT = "lean/FiveOverN/Closed.lean"
# closed class -> the primes by which it is split, in this order
CLOSED = {
    377870221: (5,),
}
# the identity families used (kinds as in the docstring)
ROWS = [
    ("C2", 25, 2, 329), ("C2", 15, 5, 29), ("C2", 50, 6, 179), ("C2", 325, 1, 129), ("C2", 950, 1, 12229),
]
# a solution of 5/p = 1/x + 1/y + 1/z for each prime p used for "multiples of p"
SOLP = {}


def pmul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def padd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def peq(p, q):
    n = max(len(p), len(q))
    return all((p[i] if i < len(p) else 0) == (q[i] if i < len(q) else 0) for i in range(n))


def pval(p, t):
    return sum(c * t ** i for i, c in enumerate(p))


def cert(fam):
    """The class (M, r) of the family and its certificate: polynomials in t (coefficient lists, constant
    term first).  Every identity is checked as an identity of polynomials, the solution itself for t < 60."""
    kind = fam[0]
    if kind == "B":
        _, w, e1, e2 = fam
        M = 5 * w - 1
        assert w % e1 == 0 and w % e2 == 0 and gcd(e2, M) == 1
        r = (-e1 * pow(e2, -1, M)) % M
        assert (e1 + r * e2) % M == 0
        P = dict(n=[r, M], w=[w], e1=[e1], f1=[w // e1], e2=[e2], f2=[w // e2], s=[(e1 + r * e2) // M, e2])
        lean, pos = "familyB", "s"
        # w = e1 f1 = e2 f2 and e1 + n e2 + s = 5 w s
        assert w == e1 * (w // e1) == e2 * (w // e2)
        assert peq(padd(padd([e1], pmul(P["n"], [e2])), P["s"]), pmul([5 * w], P["s"]))

        def sol(t):
            n, s = pval(P["n"], t), pval(P["s"], t)
            return n, (n * w, s * n * (w // e1), s * (w // e2))
    elif kind == "D":
        _, m, e1, e2 = fam
        m0 = 5 * e1 * e2
        assert gcd(e1, e2) == 1 and gcd(m0, m) == 1
        M = m0 * m
        c1, c2 = (-m) % m0, (-e1 * pow(e2, -1, m)) % m
        r = (c1 + m0 * ((c2 - c1) * pow(m0, -1, m) % m)) % M
        assert (r + m) % m0 == 0 and (e1 + r * e2) % m == 0
        P = dict(n=[r, M], x=[(r + m) // 5, e1 * e2 * m], m=[m], e1=[e1], f1=[(r + m) // (5 * e1), e2 * m],
                 e2=[e2], f2=[(r + m) // (5 * e2), e1 * m], s=[(e1 + r * e2) // m, 5 * e1 * e2 * e2])
        lean, pos = "familyD", ("x", "f1", "f2", "s")
        # 5 x = n + m, x = e1 f1 = e2 f2, e1 + n e2 = m s
        assert peq(pmul([5], P["x"]), padd(P["n"], [m]))
        assert peq(P["x"], pmul([e1], P["f1"])) and peq(P["x"], pmul([e2], P["f2"]))
        assert peq(padd([e1], pmul(P["n"], [e2])), pmul([m], P["s"]))

        def sol(t):
            n, x, s, f1, f2 = (pval(P[key], t) for key in ("n", "x", "s", "f1", "f2"))
            return n, (x, s * n * f1, s * f2)
    else:
        if kind in ("A", "C"):
            _, a, b, k = fam
            assert (a + b) % k == 0
            M = 5 * a * b
            if kind == "A":
                r = (-k) % M
                dp = [(r + k) // M, 1]
            else:
                assert gcd(k, M) == 1
                r = (-pow(k, -1, M)) % M
                dp = [(r * k + 1) // M, k]
            P = dict(n=[r, M], a=[a], b=[b], c=[(a + b) // k], d=dp, k=[k])
            lean = "familyA" if kind == "A" else "familyC"
        elif kind == "C2":
            _, b, d, m = fam
            assert (5 * b * b * d + 1) % m == 0
            k = (5 * b * b * d + 1) // m
            M = 5 * b * d
            r = (-m) % M
            c0 = (r + m) // M
            assert c0 * M == r + m
            P = dict(n=[r, M], a=[k * c0 - b, k], b=[b], c=[c0, 1], d=[d], k=[k])
            lean = "familyC"
        elif kind == "A2":
            _, b, d, k = fam
            M = 5 * b * d * k
            r = (-k - 5 * b * b * d) % M
            assert (r + k) % (5 * b * d) == 0
            a0 = (r + k) // (5 * b * d)
            assert (a0 + b) % k == 0
            P = dict(n=[r, M], a=[a0, k], b=[b], c=[(a0 + b) // k, 1], d=[d], k=[k])
            lean = "familyA"
        elif kind == "C3":
            _, c, d, m, b0 = fam
            assert 0 < b0 < m and (5 * d * b0 * b0 + 1) % m == 0
            M = 5 * c * d * m
            r = 5 * c * d * b0 - m
            bp = [b0, m]
            num = padd(pmul([5 * d], pmul(bp, bp)), [1])
            assert all(x % m == 0 for x in num)
            kp = [x // m for x in num]
            ap = padd(pmul([c], kp), [-x for x in bp])
            P = dict(n=[r, M], a=ap, b=bp, c=[c], d=[d], k=kp)
            lean = "familyC"
        else:
            raise ValueError(fam)
        pos = "abcdk"
        # a + b = c k and (A) n + k = 5abd, (C) n k + 1 = 5abd, as identities of polynomials in t
        P["ab"] = padd(P["a"], P["b"])
        assert peq(P["ab"], pmul(P["c"], P["k"]))
        P["rhs"] = pmul([5], pmul(P["a"], pmul(P["b"], P["d"])))
        lhs = padd(P["n"], P["k"]) if lean == "familyA" else padd(pmul(P["n"], P["k"]), [1])
        assert peq(lhs, P["rhs"])

        def sol(t):
            n, a, b, c, d = (pval(P[x], t) for x in "nabcd")
            if lean == "familyA":
                return n, (a * b * d, a * c * d * n, b * c * d * n)
            return n, (a * b * d * n, a * c * d, b * c * d)
    M, r = P["n"][1], P["n"][0]
    assert 1 <= r < M, fam
    for key in pos:
        assert all(x >= 0 for x in P[key]) and P[key][0] >= 1, (fam, key)       # positive for all t >= 0
    for t in range(60):
        n, xyz = sol(t)
        assert n == M * t + r and is_solution(n, xyz), (fam, t)
    return dict(fam=fam, M=M, r=r, P=P, lean=lean)


def show(p):
    """A polynomial as TeX."""
    names = ["", "t", "t^2", "t^3"]
    terms = []
    for i, c in reversed(list(enumerate(p))):
        if c:
            terms.append(names[i] if (i and c == 1) else f"{c}{names[i]}")
    return "+".join(terms)


def lean_poly(p):
    terms = []
    for i, c in reversed(list(enumerate(p))):
        if c:
            terms.append([f"{c}", f"{c} * t", f"{c} * (t * t)"][i])
    s = " + ".join(terms)
    return s if len(p) == 1 else f"({s})"


def lean_theorem(c):
    P, M, r = c["P"], c["M"], c["r"]
    om = "(by omega)"
    if c["lean"] == "familyB":
        doc = "family B: " + ", ".join(f"{x} = {show(P[y])}" for x, y in
                                       (("w", "w"), ("e₁", "e1"), ("f₁", "f1"), ("e₂", "e2"), ("f₂", "f2"), ("s", "s")))
        body = "familyB _ " + " ".join(lean_poly(P[x]) for x in ("w", "s", "e1", "f1", "e2", "f2"))
        proofs = " ".join([om] * 6)
    elif c["lean"] == "familyD":
        doc = "family D: " + ", ".join(f"{x} = {show(P[y])}" for x, y in
                                       (("x", "x"), ("m", "m"), ("e₁", "e1"), ("f₁", "f1"), ("e₂", "e2"),
                                        ("f₂", "f2"), ("s", "s")))
        body = "familyD _ " + " ".join(lean_poly(P[x]) for x in ("x", "m", "s", "e1", "f1", "e2", "f2"))
        proofs = " ".join([om] * 7)
    else:
        quad = any(len(P[x]) > 2 for x in "abcdk")
        doc = f"family {c['lean'][-1]}: " + ", ".join(f"{x} = {show(P[x])}" for x in "abcdk")
        body = f"{c['lean']} _ " + " ".join(lean_poly(P[x]) for x in "abcdk")
        proofs = " ".join([om] * 6) + (" (by grind)" if quad else f" {om}")
    return [f"/-- {doc}. Auxiliary: the modulus {M} does not divide {L}. -/",
            f"theorem aux_{M}_{r} (n : Nat) (hn : 2 ≤ n) (h : n % {M} = {r}) : Solvable n := by",
            f"  obtain ⟨t, rfl⟩ : ∃ t, n = {M} * t + {r} := ⟨n / {M}, by omega⟩",
            f"  exact {body}",
            f"    {proofs}", ""]


def ppart(n, p):
    q = 1
    while n % (q * p) == 0:
        q *= p
    return q


def build(base, primes, by):
    """The tree for the class base mod L.  A node is a dict: x (a residue), mod (x is taken modulo it),
    path (the residues (q_i, i_i) fixed so far), and either leaf = (M, r) / ("mult", p), or p, q, children."""
    def node(x, Lc, depth, path):
        hit = sorted(key for key in by if Lc % key[0] == 0 and x % key[0] == key[1])
        if depth and L % primes[depth - 1] and x % primes[depth - 1] == 0:
            return dict(x=x, mod=Lc, path=path, leaf=("mult", primes[depth - 1]))
        if hit:
            return dict(x=x, mod=Lc, path=path, leaf=hit[0])
        assert depth < len(primes), (base, x, Lc, "is not covered")
        p = primes[depth]
        q = ppart(Lc * p, p)
        kids = [node(x + Lc * v, Lc * p, depth + 1, path + [(q, (x + Lc * v) % q)]) for v in range(p)]
        kids.sort(key=lambda k: k["path"][-1][1])
        assert [k["path"][-1][1] for k in kids] == [x % (q // p) + (q // p) * v for v in range(p)]
        return dict(x=x, mod=Lc, path=path, p=p, q=q, children=kids)
    return node(base, L, 0, [])


def leaves(nd):
    if "leaf" in nd:
        return [nd]
    return [lf for k in nd["children"] for lf in leaves(k)]


def inner(nd):
    if "leaf" in nd:
        return []
    return [nd] + [x for k in nd["children"] for x in inner(k)]


def name(base, nd):
    return f"{base}" + "".join(f"_{q}_{i}" for q, i in nd["path"])


def hyps(base, nd):
    return f"(h : n % {L} = {base})" + "".join(f" (e{j + 1} : n % {q} = {i})" for j, (q, i) in enumerate(nd["path"]))


def args(nd):
    return "h" + "".join(f" e{j + 1}" for j in range(len(nd["path"])))


def main():
    certs = [cert(f) for f in ROWS]
    by = {(c["M"], c["r"]): c for c in certs}
    assert len(by) == len(certs)
    for p, xyz in SOLP.items():
        assert is_solution(p, xyz)
    trees = {base: build(base, primes, by) for base, primes in sorted(CLOSED.items())}
    used, usedp = set(), set()
    for base, tree in trees.items():
        assert base in LEFT and base != 1
        j = 1
        for p in CLOSED[base]:
            j *= p
        # independent of the tree: every residue modulo L*j over the base lies in a family class or is a
        # multiple of a new prime
        for v in range(j):
            x = base + L * v
            assert any(x % M == r for M, r in by) or any(L % p and x % p == 0 for p in CLOSED[base]), (base, x)
        for lf in leaves(tree):
            if lf["leaf"][0] == "mult":
                usedp.add(lf["leaf"][1])
            else:
                used.add(lf["leaf"])
                assert (L * j) % lf["leaf"][0] == 0
    assert used == set(by), set(by) - used                      # every class of ROWS is needed
    assert usedp == set(SOLP), (usedp, set(SOLP))
    for M, r in by:
        assert L % M != 0                                       # auxiliary: none of them is a class modulo a divisor of L
    left = [x for x in LEFT if x not in CLOSED]

    print("A and C rows")
    print("| class | case | $n$ | $a$ | $b$ | $c$ | $d$ | $k$ | $a + b = ck$ | $n + k$ resp. $nk + 1$, $= 5abd$ |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for (M, r), c in sorted(by.items()):
        P = c["P"]
        if c["lean"] in ("familyA", "familyC"):
            print(f"| ${r} \\bmod {M}$ | {c['lean'][-1]} | ${show(P['n'])}$ | " + " | ".join(f"${show(P[x])}$" for x in
                  "abcdk") + f" | ${show(P['ab'])}$ | ${show(P['rhs'])}$ |")
    print()
    print("B rows")
    for (M, r), c in sorted(by.items()):
        P = c["P"]
        if c["lean"] == "familyB":
            print(f"| ${r} \\bmod {M}$ | ${show(P['n'])}$ | " + " | ".join(f"${show(P[x])}$" for x in
                  ("w", "e1", "f1", "e2", "f2", "s")) + f" | ${show(pmul([M], P['s']))}$ |")
    print()
    print("D rows")
    for (M, r), c in sorted(by.items()):
        P = c["P"]
        if c["lean"] == "familyD":
            print(f"| ${r} \\bmod {M}$ | ${show(P['n'])}$ | " + " | ".join(f"${show(P[x])}$" for x in
                  ("m", "x", "e1", "f1", "e2", "f2", "s")) + f" | ${show(pmul([5], P['x']))}$ | "
                  f"${show(pmul(P['m'], P['s']))}$ |")
    print()
    for base, tree in trees.items():
        print(f"class {base} mod {L}: (n mod 23, n mod 25, n mod 19) = {(base % 23, base % 25, base % 19)}, "
              f"primes {CLOSED[base]}")
        for lf in leaves(tree):
            x, mod = lf["x"], lf["mod"]
            where = " and ".join(f"n mod {q} = {i}" for q, i in lf["path"])
            if lf["leaf"][0] == "mult":
                print(f"  {where}: rho = {x} mod {mod}; multiple of {lf['leaf'][1]}")
            else:
                M, r = lf["leaf"]
                print(f"  {where}: rho = {x} mod {mod}; rho = {M} * {x // M} + {r}; "
                      f"{mod} = {M} * {mod // M}; class {r} mod {M} {by[M, r]['fam']}")
    print()
    print("left modulo", L, ":", left)
    print("as (n mod 23, n mod 25, n mod 19):", [(n % 23, n % 25, n % 19) for n in left])

    if "--write" not in sys.argv:
        return
    old = "".join(open(f"lean/FiveOverN/{f}.lean").read()
                  for f in ("Results", "Classes", "Classes278460", "Three278460", "One278460", "Cut23", "Cut25",
                            "Cut19"))
    for base in CLOSED:
        assert not re.search(rf"theorem mod_{L}_{base}\b", old)
    assert "theorem cover_608435100 (n : Nat) (hn : 2 ≤ n)" in old
    lines = ["import FiveOverN.Cut19", "", "/-!",
             "# Whole classes modulo 608435100, closed with auxiliary moduli", "",
             "Generated by `python3 code/gen_close.py --write`; do not edit by hand.", "",
             "A class `r` modulo `608435100` is split into sub-classes modulo multiples of `608435100`, until",
             "every piece lies in a class of an identity family.  Those classes have moduli that do not divide",
             "`608435100`; they are the auxiliary lemmas `aux_M_r`.  The results are the theorems",
             "`mod_608435100_r`, so the least common multiple of the moduli of the results does not grow.",
             "-/", "", "namespace FiveOverN", ""]
    for p, (x, y, z) in sorted(SOLP.items()):
        lines += [f"/-- `5/{p} = 1/{x} + 1/{y} + 1/{z}`, and a multiple of a solvable number is solvable. -/",
                  f"theorem aux_mult_{p} (n : Nat) (hn : 2 ≤ n) (h : n % {p} = 0) : Solvable n := by",
                  f"  obtain ⟨t, rfl⟩ : ∃ t, n = t * {p} := ⟨n / {p}, by omega⟩",
                  f"  exact Solvable.mul_left t (by omega) ⟨{x}, {y}, {z}, by decide, by decide, by decide, "
                  "by decide⟩", ""]
        disj = " ∨ ".join(f"i = {i}" for i in range(p))
        lines += [f"/-- A number below {p} is one of `0, …, {p - 1}`. -/",
                  f"theorem aux_cases_{p} : ∀ i, i < {p} → ({disj}) := by",
                  "  decide", ""]
    for key in sorted(by):
        lines += lean_theorem(by[key])
    # Each arithmetic step is a lemma of its own, and the large modulus L occurs only in the lemmas `red_`
    # (from n mod L to n mod a divisor of L); `omega` times out when L is mixed with a modulus that is not
    # coprime to it.
    reds = set()

    def red(base, g):
        """a proof term of n % g = base % g, for a divisor g of L"""
        assert L % g == 0 and g > 1
        if (base, g) not in reds:
            reds.add((base, g))
            lines.extend([f"theorem red_{base}_{g} (n : Nat) (h : n % {L} = {base}) : n % {g} = {base % g} := by",
                          "  omega", ""])
        return f"(red_{base}_{g} n h)"

    for base, tree in trees.items():
        primes = CLOSED[base]
        nodes = inner(tree)
        for nd in reversed(nodes):                              # children before parents
            nm = name(base, nd)
            p, q, depth = nd["p"], nd["q"], len(nd["path"])
            new = f"e{depth + 1}"
            if q != p:
                # n mod q/p is known: from an earlier split by p, or from n mod L
                prev = [j for j in range(depth) if primes[j] == p]
                if prev:
                    assert nd["path"][prev[-1]][0] == q // p
                    known = f"e{prev[-1] + 1}"
                else:
                    known = red(base, q // p)
                disj = " ∨ ".join(f"n % {q} = {k['path'][-1][1]}" for k in nd["children"])
                lines += [f"theorem split_{nm} (n : Nat) (c : n % {q // p} = {nd['x'] % (q // p)}) :",
                          f"    {disj} := by", "  omega", ""]
                split = f"split_{nm} n {known}"
            else:
                split = f"aux_cases_{p} (n % {p}) (Nat.mod_lt _ (by decide))"
            body = []
            for k in nd["children"]:
                kn = name(base, k)
                if "leaf" not in k:
                    body.append(f"  · exact node_{kn} n hn {args(nd)} {new}")
                elif k["leaf"][0] == "mult":
                    body.append(f"  · exact aux_mult_{p} n hn {new}")
                else:
                    M, r = k["leaf"]
                    # M = M0 * M1, M1 the part of M at the primes of the path, M0 | L
                    deepest = {primes[j]: j for j in range(depth + 1)}
                    M0, need = M, []
                    for pp, j in sorted(deepest.items()):
                        part = ppart(M, pp)
                        if part > 1:
                            assert k["path"][j][0] % part == 0
                            M0 //= part
                            need.append(j)
                    assert L % M0 == 0 and all(M0 % pp for pp in deepest)
                    hy = "".join(f" (e{j + 1} : n % {k['path'][j][0]} = {k['path'][j][1]})" for j in need)
                    ar = "".join(f" e{j + 1}" for j in need)
                    if M0 > 1:
                        hy = f" (c : n % {M0} = {base % M0})" + hy
                        ar = " " + red(base, M0) + ar
                    lines += [f"theorem lift_{kn} (n : Nat){hy} :",
                              f"    n % {M} = {r} := by", "  omega", ""]
                    body.append(f"  · exact aux_{M}_{r} n hn (lift_{kn} n{ar})")
            if nd is tree:
                lines += [f"/-- Every `n ≥ 2` with `n ≡ {base} (mod {L})` is solvable. -/",
                          f"theorem mod_{L}_{base} (n : Nat) (hn : 2 ≤ n) (h : n % {L} = {base}) : Solvable n := by"]
            else:
                lines += [f"theorem node_{nm} (n : Nat) (hn : 2 ≤ n) {hyps(base, nd)} :",
                          "    Solvable n := by"]
            lines += [f"  rcases {split} with " + " | ".join([new] * p)] + body + [""]
    hs = [f"(h{i + 1} : n % {L} ≠ {x})" for i, x in enumerate(left)]
    words = {14: "fourteen", 13: "thirteen", 12: "twelve", 11: "eleven", 10: "ten", 9: "nine", 8: "eight",
             7: "seven", 6: "six", 5: "five", 4: "four", 3: "three", 2: "two"}[len(left)]
    lines += [f"/-- Every `n ≥ 2` whose residue modulo {L} is not one of the {words} numbers",
              f"{', '.join(map(str, left[:7]))},",
              f"{', '.join(map(str, left[7:]))} is solvable. -/",
              f"theorem cover_{L}_{words} (n : Nat) (hn : 2 ≤ n)"]
    for j in range(0, len(hs), 3):
        lines.append("    " + " ".join(hs[j:j + 3]) + (" :" if j + 3 >= len(hs) else ""))
    lines += ["    Solvable n := by"]
    for base in sorted(CLOSED):
        lines += [f"  by_cases g{base} : n % {L} = {base}",
                  f"  · exact mod_{L}_{base} n hn g{base}"]
    call = " ".join(f"g{x}" if x in CLOSED else f"h{left.index(x) + 1}" for x in LEFT)
    lines += [f"  exact cover_{L} n hn {call}", "", "end FiveOverN", ""]
    with open(OUT, "w") as f:
        f.write("\n".join(lines))
    print(f"\n{len(CLOSED)} theorems mod_{L}_r, {len(by)} auxiliary classes and cover_{L}_{words} written to {OUT}")


main()
