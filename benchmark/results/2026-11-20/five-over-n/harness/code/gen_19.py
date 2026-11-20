"""The six classes left modulo 32022900, cut by the prime 19: twenty-three residue classes with moduli
19, 95, 190, 380, 399, 950, 3325, 4370, 15295 and 91770 (all dividing 608435100 = 32022900 * 19) and the
multiples of 19 contain 99 of the 114 residues modulo 608435100 that lie over the six residues
1, 5569201, 6404581, 24226021, 25618321, 31187521 modulo 32022900.  Fifteen are left.

Certificates (n = M t + r; all letters positive integers, polynomials in t with coefficients >= 0):
  B  (w, e1, e2):    e1 f1 = e2 f2 = w, s = (e1 + n e2)/(5w - 1)                      family B, modulus 5w - 1
  A  (a, b, k):      c = (a + b)/k, d = (n + k)/(5ab)                                 family A, modulus 5ab
  C  (a, b, k):      c = (a + b)/k, d = (nk + 1)/(5ab)                                family C, modulus 5ab
  C2 (b, d, m):      m k = 5 b^2 d + 1, c = (n + m)/(5bd), a = c k - b                family C, modulus 5bd
  A2 (b, d, k):      a = (n + k)/(5bd), c = (a + b)/k                                 family A, modulus 5bdk
  C3 (c, d, m, b0):  b = m t + b0, k = (5 d b^2 + 1)/m, a = c k - b (a, k quadratic)  family C, modulus 5cdm
  D  (m, e1, e2):    x = (n + m)/5 = e1 f1 = e2 f2, s = (e1 + n e2)/m                 family D, modulus 5 e1 e2 m

usage: python3 code/gen_19.py            check everything with exact integers, print the tables
       python3 code/gen_19.py --write    also write lean/FiveOverN/Cut19.lean
"""
import re
import sys
from math import gcd
from cutlib import is_solution

L0 = 32022900
Q = 19
L = L0 * Q
BASES = [1, 5569201, 6404581, 24226021, 25618321, 31187521]
OUT = "lean/FiveOverN/Cut19.lean"
SOLQ = (4, 77, 5852)                                 # 5/19 = 1/4 + 1/77 + 1/5852
ROWS = [
    ("B", 4, 1, 1), ("B", 4, 1, 2), ("B", 4, 1, 4), ("B", 4, 2, 1), ("B", 4, 4, 1),
    ("B", 80, 5, 16), ("B", 80, 16, 5),
    ("C2", 19, 1, 14), ("C2", 19, 1, 129),
    ("C3", 1, 2, 19, 6), ("C3", 1, 2, 19, 13), ("C3", 2, 2, 19, 6), ("C3", 2, 2, 19, 13),
    ("C", 5, 133, 69), ("A", 5, 133, 69),
    ("C2", 35, 19, 104), ("C2", 35, 19, 1119),
    ("C2", 161, 19, 454), ("C2", 161, 19, 5424),
    ("A2", 23, 2, 19), ("A2", 266, 1, 69),
    ("D", 19, 1, 46), ("D", 19, 2, 5),
]
LEFT = [1, 95233321, 121687021, 224160301, 256183201, 262587781, 280409221, 377870221, 384274801,
        421866901, 448320601, 486748081, 543553921, 570007621, 581981401]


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
    assert 1 <= r < M and L % M == 0, fam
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
    return [f"/-- {doc}. -/",
            f"theorem mod_{M}_{r} (n : Nat) (hn : 2 ≤ n) (h : n % {M} = {r}) : Solvable n := by",
            f"  obtain ⟨t, rfl⟩ : ∃ t, n = {M} * t + {r} := ⟨n / {M}, by omega⟩",
            f"  exact {body}",
            f"    {proofs}", ""]


def main():
    assert L == 608435100 and L0 % Q != 0
    assert is_solution(Q, SOLQ)
    certs = [cert(f) for f in ROWS]
    by = {(c["M"], c["r"]): c for c in certs}
    assert len(by) == len(certs)
    assert all(b % 420 == 1 for b in BASES)

    # residues i mod 19 settled for all six bases at once: the class has modulus 19 M' with M' | 420
    uniform = {}
    for (M, r), c in sorted(by.items()):
        if M % Q == 0 and 420 % (M // Q) == 0:
            assert r % (M // Q) == 1 % (M // Q)
            assert r % Q not in uniform
            uniform[r % Q] = (M, r)
    rest = [i for i in range(1, Q) if i not in uniform]
    assert sorted(uniform) == [3, 4, 5, 6, 8, 9, 12, 13, 14, 15, 16, 17, 18] and rest == [1, 2, 7, 10, 11]

    # every residue mod L over the six bases
    where, left = {}, []
    for base in BASES:
        for v in range(Q):
            n = base + L0 * v
            i = n % Q
            assert n < L and n % L0 == base
            if i == 0:
                where[base, i] = (v, n, "zero")
            elif i in uniform:
                M, r = uniform[i]
                assert n % M == r
                where[base, i] = (v, n, (M, r))
            else:
                hit = sorted(key for key in by if n % key[0] == key[1])
                if hit:
                    where[base, i] = (v, n, hit[0])
                else:
                    where[base, i] = (v, n, None)
                    left.append(n)
    left.sort()
    assert left == LEFT and len(where) == 6 * Q
    used = {w[2] for w in where.values() if isinstance(w[2], tuple)}
    assert used == set(by), set(by) - used                    # every class of ROWS is needed

    print("B rows")
    print("| class | $n$ | $w$ | $e_1$ | $f_1$ | $e_2$ | $f_2$ | $s$ | $e_1 + n e_2 = (5w-1)\\,s$ |")
    print("|---|---|---|---|---|---|---|---|---|")
    for (M, r), c in sorted(by.items()):
        P = c["P"]
        if c["lean"] == "familyB":
            print(f"| ${r} \\bmod {M}$ | ${show(P['n'])}$ | " + " | ".join(f"${show(P[x])}$" for x in
                  ("w", "e1", "f1", "e2", "f2", "s")) + f" | ${show(pmul([M], P['s']))}$ |")
    print()
    print("A and C rows")
    print("| class | case | $n$ | $a$ | $b$ | $c$ | $d$ | $k$ | $a + b = ck$ | $n + k$ resp. $nk + 1$, $= 5abd$ |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for (M, r), c in sorted(by.items()):
        P = c["P"]
        if c["lean"] in ("familyA", "familyC"):
            print(f"| ${r} \\bmod {M}$ | {c['lean'][-1]} | ${show(P['n'])}$ | " + " | ".join(f"${show(P[x])}$" for x in
                  "abcdk") + f" | ${show(P['ab'])}$ | ${show(P['rhs'])}$ |")
    print()
    print("D rows")
    print("| class | $n$ | $m$ | $x$ | $e_1$ | $f_1$ | $e_2$ | $f_2$ | $s$ | $5x = n + m$ | $e_1 + n e_2 = ms$ |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for (M, r), c in sorted(by.items()):
        P = c["P"]
        if c["lean"] == "familyD":
            print(f"| ${r} \\bmod {M}$ | ${show(P['n'])}$ | " + " | ".join(f"${show(P[x])}$" for x in
                  ("m", "x", "e1", "f1", "e2", "f2", "s")) + f" | ${show(pmul([5], P['x']))}$ | "
                  f"${show(pmul(P['m'], P['s']))}$ |")
    print()
    print("bases: " + ", ".join(f"{b} = 420 * {(b - 1) // 420} + 1" for b in BASES))
    print()
    print("| $i$ | class | $M'$ | $r = M'q + 1$ | $r = 19q' + i$ |")
    print("|---|---|---|---|---|")
    for i in sorted(uniform):
        M, r = uniform[i]
        Mp = M // Q
        print(f"| ${i}$ | ${r} \\bmod {M}$ | ${Mp}$ | ${Mp} \\cdot {(r - 1) // Mp} + 1$ | ${Q} \\cdot {r // Q} + {i}$ |")
    print()
    print("| $\\beta$ | $i$ | $v$ | $\\rho = \\beta + 32022900\\,v$ | $\\rho = 19q + i$ | |")
    print("|---|---|---|---|---|---|")
    for base in BASES:
        for i in rest:
            v, n, key = where[base, i]
            assert n == base + L0 * v == Q * (n // Q) + i
            tail = "excluded" if key is None else (f"${key[1]} \\bmod {key[0]}$: "
                                                   f"$\\rho = {key[0]} \\cdot {n // key[0]} + {key[1]}$")
            print(f"| ${base}$ | ${i}$ | ${v}$ | ${n}$ | ${Q} \\cdot {n // Q} + {i}$ | {tail} |")
    print()
    print("moduli:", sorted({M for M, _ in by}))
    print("left modulo", L, ":", left)
    print("as (n mod 23, n mod 25, n mod 19):", [(n % 23, n % 25, n % Q) for n in left])
    print("phi(L) =", 6082560 * (Q - 1))

    if "--write" not in sys.argv:
        return
    old = "".join(open(f"lean/FiveOverN/{f}.lean").read()
                  for f in ("Results", "Classes", "Classes278460", "Three278460", "One278460", "Cut23", "Cut25"))
    for M, r in list(by) + [(Q, 0)]:
        assert not re.search(rf"theorem mod_{M}_{r}\b", old), (M, r)
    assert "theorem cover_32022900 (n : Nat) (hn : 2 ≤ n)" in old
    x, y, z = SOLQ
    lines = ["import FiveOverN.Cut25", "", "/-!",
             "# The six classes left modulo 32022900, cut by the prime 19", "",
             "Generated by `python3 code/gen_19.py --write`; do not edit by hand.", "",
             "Twenty-three classes with moduli 19, 95, 190, 380, 399, 950, 3325, 4370, 15295 and 91770, all",
             "dividing `608435100 = 32022900 * 19`, and the multiples of 19 contain 99 of the 114 residues modulo",
             "608435100 over the six residues modulo 32022900 that `cover_32022900` leaves.",
             "-/", "", "namespace FiveOverN", "",
             f"/-- `5/{Q} = 1/{x} + 1/{y} + 1/{z}`, and a multiple of a solvable number is solvable. -/",
             f"theorem mod_{Q}_0 (n : Nat) (hn : 2 ≤ n) (h : n % {Q} = 0) : Solvable n := by",
             f"  obtain ⟨t, rfl⟩ : ∃ t, n = t * {Q} := ⟨n / {Q}, by omega⟩",
             f"  exact Solvable.mul_left t (by omega) ⟨{x}, {y}, {z}, by decide, by decide, by decide, by decide⟩",
             ""]
    for key in sorted(by):
        lines += lean_theorem(by[key])
    disj = " ∨ ".join(f"i = {i}" for i in range(Q))
    lines += [f"/-- A number below {Q} is one of `0, …, {Q - 1}`. -/",
              f"theorem cases_{Q} : ∀ i, i < {Q} → ({disj}) := by",
              "  decide", ""]
    # Each arithmetic step is a lemma of its own, so that `omega` sees only the two hypotheses it needs.
    body = []
    for base in BASES:
        body += [f"  by_cases g{base} : n % {L0} = {base}",
                 f"  · rcases cases_{Q} (n % {Q}) (Nat.mod_lt _ (by decide)) with " + " | ".join(["e"] * Q)]
        for i in range(Q):
            v, n, key = where[base, i]
            if key == "zero":
                body.append(f"    · exact mod_{Q}_0 n hn e")
                continue
            if isinstance(key, tuple) and key[0] == Q:
                body.append(f"    · exact mod_{Q}_{key[1]} n hn e")
                continue
            if key is None:
                M, r = L, n
                body.append(f"    · exact absurd (lift19_{base}_{i} n g{base} e) h{left.index(n) + 1}")
            else:
                M, r = key
                body.append(f"    · exact mod_{M}_{r} n hn (lift19_{base}_{i} n g{base} e)")
            lines += [f"theorem lift19_{base}_{i} (n : Nat) (g : n % {L0} = {base}) (e : n % {Q} = {i}) : "
                      f"n % {M} = {r} := by", "  omega", ""]
    hyps = [f"(h{i + 1} : n % {L} ≠ {x})" for i, x in enumerate(left)]
    lines += [f"/-- Every `n ≥ 2` whose residue modulo {L} is not one of the fifteen numbers",
              f"{', '.join(map(str, left[:8]))},",
              f"{', '.join(map(str, left[8:]))} is solvable. -/",
              f"theorem cover_{L} (n : Nat) (hn : 2 ≤ n)"]
    for j in range(0, len(hyps), 3):
        lines.append("    " + " ".join(hyps[j:j + 3]) + (" :" if j + 3 >= len(hyps) else ""))
    lines += ["    Solvable n := by"] + body
    lines += [f"  exact cover_{L0} n hn " + " ".join(f"g{b}" for b in BASES), "", "end FiveOverN", ""]
    with open(OUT, "w") as f:
        f.write("\n".join(lines))
    print(f"\n{len(by) + 1} theorems mod_M_r and cover_{L} written to {OUT}")


main()
