"""The three classes left modulo 6404580, cut by a second factor 5: five residue classes with moduli 25,
3450, 12075 and 36225 (all dividing 32022900 = 6404580 * 5) contain 9 of the 15 residues modulo 32022900
that lie over 1, 5012281, 5569201 modulo 6404580.

Certificates (n = M t + r):
  C2 (b, d, m):      m k = 5 b^2 d + 1, c = (n + m)/(5bd), a = c k - b                 family C, modulus 5bd
  A2 (b, d, k):      a = (n + k)/(5bd), c = (a + b)/k                                  family A, modulus 5bdk
  C3 (c, d, m, b0):  b = m t + b0, k = (5 d b^2 + 1)/m, a = c k - b  (a, k quadratic)  family C, modulus 5cdm

usage: python3 code/gen_25.py            check everything with exact integers, print the certificates
       python3 code/gen_25.py --write    also write lean/FiveOverN/Cut25.lean
"""
import re
import sys
from cutlib import is_solution

L0 = 6404580
L = L0 * 5
BASES = [1, 5012281, 5569201]
OUT = "lean/FiveOverN/Cut25.lean"
ROWS = [("C2", 5, 1, 14), ("C2", 5, 1, 9), ("A2", 10, 1, 69), ("C3", 35, 1, 69, 43), ("C3", 5, 1, 1449, 877)]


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
    """Polynomials in t (coefficient lists, constant term first) for n, a, b, c, d, k, and the family."""
    kind = fam[0]
    if kind == "C2":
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
    M, r = P["n"][1], P["n"][0]
    assert 1 <= r < M and L % M == 0
    for key in "abcdk":
        assert all(x >= 0 for x in P[key]) and P[key][0] >= 1, (fam, key)       # positive for all t >= 0
    # a + b = c k and (A) n + k = 5abd, (C) n k + 1 = 5abd, as identities of polynomials in t
    assert peq(padd(P["a"], P["b"]), pmul(P["c"], P["k"]))
    rhs = pmul([5], pmul(P["a"], pmul(P["b"], P["d"])))
    lhs = padd(P["n"], P["k"]) if lean == "familyA" else padd(pmul(P["n"], P["k"]), [1])
    assert peq(lhs, rhs)
    for t in range(60):
        n, a, b, c, d = (pval(P[x], t) for x in "nabcd")
        xyz = (a * b * d, a * c * d * n, b * c * d * n) if lean == "familyA" else (a * b * d * n, a * c * d, b * c * d)
        assert n == M * t + r and is_solution(n, xyz)
    return dict(fam=fam, M=M, r=r, P=P, lean=lean)


def show(p):
    names = ["", "t", "t²"]
    return " + ".join(f"{c}{' ' if i else ''}{names[i]}".strip() if not (i and c == 1) else names[i]
                      for i, c in reversed(list(enumerate(p))) if c)


def lean_poly(p):
    terms = []
    for i, c in reversed(list(enumerate(p))):
        if c:
            terms.append([f"{c}", f"{c} * t", f"{c} * (t * t)"][i])
    s = " + ".join(terms)
    return s if len(terms) == 1 and len(p) == 1 else f"({s})"


def main():
    certs = [cert(f) for f in ROWS]
    by = {(c["M"], c["r"]): c for c in certs}
    assert len(by) == len(certs)
    left, table = [], []
    for base in BASES:
        for i in range(5):
            n = base + L0 * i
            assert n < L and n % 5 == 1
            hit = [key for key in by if n % key[0] == key[1]]
            if hit:
                table.append((base, n, n % 25, min(hit)))
            else:
                left.append(n)
    left.sort()
    assert left == [1, 5569201, 6404581, 24226021, 25618321, 31187521], left
    for c in certs:
        P = c["P"]
        print(f"{c['r']} mod {c['M']}  {c['fam']}  {c['lean']}: n = {show(P['n'])}, a = {show(P['a'])}, "
              f"b = {show(P['b'])}, c = {show(P['c'])}, d = {show(P['d'])}, k = {show(P['k'])}")
    for base, n, i, key in table:
        print(f"base {base}: n mod 25 = {i}: residue {n} mod {L} lies in {key[1]} mod {key[0]}")
    print("left modulo", L, ":", left, [(n % L0, n % 25) for n in left])

    if "--write" not in sys.argv:
        return
    old = "".join(open(f"lean/FiveOverN/{f}.lean").read()
                  for f in ("Results", "Classes", "Classes278460", "Three278460", "One278460", "Cut23"))
    for M, r in by:
        assert not re.search(rf"theorem mod_{M}_{r}\b", old), (M, r)
    assert "theorem cover_6404580 (n : Nat) (hn : 2 ≤ n) (h1 : n % 6404580 ≠ 1)" in old
    lines = ["import FiveOverN.Cut23", "", "/-!",
             "# The three classes left modulo 6404580, cut by a second factor 5", "",
             "Generated by `python3 code/gen_25.py --write`; do not edit by hand.", "",
             "Five classes with moduli 25, 3450, 12075 and 36225, all dividing `32022900 = 6404580 * 5`,",
             "contain 9 of the 15 residues modulo 32022900 over the residues 1, 5012281, 5569201 modulo 6404580.",
             "-/", "", "namespace FiveOverN", ""]
    for c in certs:
        P, M, r = c["P"], c["M"], c["r"]
        quad = any(len(P[x]) > 2 for x in "abcdk")
        lines += [f"/-- {c['lean']}: a = {show(P['a'])}, b = {show(P['b'])}, c = {show(P['c'])}, "
                  f"d = {show(P['d'])}, k = {show(P['k'])}. -/",
                  f"theorem mod_{M}_{r} (n : Nat) (hn : 2 ≤ n) (h : n % {M} = {r}) : Solvable n := by",
                  f"  obtain ⟨t, rfl⟩ : ∃ t, n = {M} * t + {r} := ⟨n / {M}, by omega⟩",
                  f"  exact {c['lean']} _ {lean_poly(P['a'])} {lean_poly(P['b'])} {lean_poly(P['c'])} "
                  f"{lean_poly(P['d'])} {lean_poly(P['k'])}",
                  "    " + " ".join(["(by omega)"] * 6) + (" (by grind)" if quad else " (by omega)"), ""]
    # Each arithmetic step is a lemma of its own, so that `omega` sees only the two hypotheses it needs
    # (inside `cover_...` it would also split on the six hypotheses `≠`, and times out).
    lines += ["/-- A number that is 1 modulo 5 is 1, 6, 11, 16 or 21 modulo 25. -/",
              "theorem cases_25 (n : Nat) (h : n % 5 = 1) :",
              "    n % 25 = 1 ∨ n % 25 = 6 ∨ n % 25 = 11 ∨ n % 25 = 16 ∨ n % 25 = 21 := by",
              "  omega", ""]
    body = []
    for base in BASES:
        lines += [f"theorem res5_{base} (n : Nat) (g : n % {L0} = {base}) : n % 5 = 1 := by", "  omega", ""]
        body += [f"  by_cases g{base} : n % {L0} = {base}",
                 f"  · rcases cases_25 n (res5_{base} n g{base}) with e | e | e | e | e"]
        for i in (1, 6, 11, 16, 21):
            n = next(base + L0 * v for v in range(5) if (base + L0 * v) % 25 == i)
            if i in (11, 16):
                assert (25, i) in by
                body.append(f"    · exact mod_25_{i} n hn e")
                continue
            if n in left:
                M, r = L, n
                body.append(f"    · exact absurd (lift_{base}_{i} n g{base} e) h{left.index(n) + 1}")
            else:
                M, r = min(key for key in by if n % key[0] == key[1])
                body.append(f"    · exact mod_{M}_{r} n hn (lift_{base}_{i} n g{base} e)")
            lines += [f"theorem lift_{base}_{i} (n : Nat) (g : n % {L0} = {base}) (e : n % 25 = {i}) : "
                      f"n % {M} = {r} := by", "  omega", ""]
    hyps = [f"(h{i + 1} : n % {L} ≠ {x})" for i, x in enumerate(left)]
    lines += [f"/-- Every `n ≥ 2` whose residue modulo {L} is not one of {', '.join(map(str, left[:3]))},",
              f"{', '.join(map(str, left[3:]))} is solvable. -/",
              f"theorem cover_{L} (n : Nat) (hn : 2 ≤ n)",
              f"    {' '.join(hyps[:3])}",
              f"    {' '.join(hyps[3:])} :",
              "    Solvable n := by"] + body
    lines += [f"  exact cover_{L0} n hn g{BASES[0]} g{BASES[1]} g{BASES[2]}", "", "end FiveOverN", ""]
    with open(OUT, "w") as f:
        f.write("\n".join(lines))
    print(f"\n{len(certs)} theorems mod_M_r and cover_{L} written to {OUT}")


main()
