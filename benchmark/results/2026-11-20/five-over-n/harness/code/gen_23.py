"""The class 1 mod 278460 cut by the prime 23: nineteen residue classes with moduli 69, 115, 299, 690
and 1449 (all dividing 6404580 = 278460 * 23) and the multiples of 23 contain every n = 1 (mod 278460)
except those with n mod 23 in {1, 4, 6}.

The certificates are those of the four families of code/families.py (blueprint four-families):

  B (w, e1, e2):  e1, e2 | w, s = (e1 + n e2) / (5w - 1);             the class has modulus 5w - 1
  A (a, b, k):    k | a + b, c = (a + b)/k, d = (n + k)/(5ab);         modulus 5ab
  C (a, b, k):    k | a + b, c = (a + b)/k, d = (nk + 1)/(5ab);        modulus 5ab
  C2 (b, d, m):   m k = 5 b^2 d + 1, c = (n + m)/(5bd), a = ck - b;    modulus 5bd (family C, c growing)

usage: python3 code/gen_23.py            check everything with exact integers, print the tables
       python3 code/gen_23.py --write    also write lean/FiveOverN/Cut23.lean
"""
import re
import sys
from math import gcd
from families import is_solution

L0 = 278460
Q = 23
L = L0 * Q
OUT = "lean/FiveOverN/Cut23.lean"
LEFT_Q = [1, 4, 6]                                   # the residues mod 23 that stay open
SOL23 = (5, 58, 6670)                                # 5/23 = 1/5 + 1/58 + 1/6670

# residue i mod 23  ->  the family class that contains { n = 1 (mod 278460), n = i (mod 23) }
ROWS = {
    2: ("B", 60, 3, 10),
    3: ("B", 14, 2, 7),
    5: ("C2", 23, 1, 294),
    7: ("C2", 23, 6, 269),
    8: ("B", 14, 7, 2),
    9: ("B", 14, 14, 1),
    10: ("C2", 23, 6, 59),
    11: ("B", 14, 1, 2),
    12: ("B", 60, 10, 3),
    13: ("B", 290, 5, 58),
    14: ("C2", 23, 1, 9),
    15: ("C2", 23, 1, 54),
    16: ("B", 290, 58, 5),
    17: ("C", 1, 23, 4),
    18: ("B", 14, 1, 14),
    19: ("A", 1, 23, 4),
    20: ("C2", 23, 1, 49),
    21: ("B", 14, 2, 1),
    22: ("A", 1, 23, 24),
}


def cert(fam):
    """The class (M, r) of the family and its certificate for n = M t + r, as a dict of pairs
    (u, v) meaning u t + v.  Every identity is checked as an identity of polynomials in t (both
    coefficients), and the solution itself for t < 60."""
    kind = fam[0]
    if kind == "B":
        _, w, e1, e2 = fam
        assert w % e1 == 0 and w % e2 == 0 and gcd(e2, 5 * w - 1) == 1
        M = 5 * w - 1
        r = (-e1 * pow(e2, -1, M)) % M
        f1, f2 = w // e1, w // e2
        assert (e1 + r * e2) % M == 0
        s = (e2, (e1 + r * e2) // M)
        assert s[1] >= 1
        # e1 + n e2 + s = 5 w s
        assert (M * e2 + s[0], e1 + r * e2 + s[1]) == (5 * w * s[0], 5 * w * s[1])
        c = dict(kind="B", M=M, r=r, w=w, e1=e1, f1=f1, e2=e2, f2=f2, s=s)

        def sol(t):
            n, sv = M * t + r, s[0] * t + s[1]
            return n, (n * w, sv * n * f1, sv * f2)
    elif kind in ("A", "C"):
        _, a, b, k = fam
        assert (a + b) % k == 0
        cc = (a + b) // k
        M = 5 * a * b
        if kind == "A":
            r = (-k) % M
            num = (M, r + k)                         # n + k
        else:
            assert gcd(k, M) == 1
            r = (-pow(k, -1, M)) % M
            num = (M * k, r * k + 1)                 # n k + 1
        assert num[0] % M == 0 and num[1] % M == 0
        d = (num[0] // M, num[1] // M)
        assert d[1] >= 1
        assert a + b == cc * k and num == (5 * a * b * d[0], 5 * a * b * d[1])
        c = dict(kind=kind, M=M, r=r, a=(0, a), b=b, c=(0, cc), d=d, k=k)

        def sol(t):
            n, dv = M * t + r, d[0] * t + d[1]
            if kind == "A":
                return n, (a * b * dv, a * cc * dv * n, b * cc * dv * n)
            return n, (a * b * dv * n, a * cc * dv, b * cc * dv)
    elif kind == "C2":
        _, b, d, m = fam
        N = 5 * b * b * d + 1
        assert N % m == 0
        k = N // m
        M = 5 * b * d
        r = (-m) % M
        c0 = (r + m) // M
        assert c0 * M == r + m and c0 >= 1
        a0 = k * c0 - b
        assert a0 >= 1
        # a + b = c k and n k + 1 = 5 a b d, coefficient by coefficient
        assert (k, a0 + b) == (1 * k, c0 * k)
        assert (M * k, r * k + 1) == (5 * b * d * k, 5 * b * d * a0)
        c = dict(kind="C2", M=M, r=r, a=(k, a0), b=b, c=(1, c0), d=(0, d), k=k, m=m)

        def sol(t):
            n, a, cv = M * t + r, k * t + a0, t + c0
            return n, (a * b * d * n, a * cv * d, b * cv * d)
    else:
        raise ValueError(fam)
    assert 1 <= c["r"] < c["M"]
    for t in range(60):
        n, xyz = sol(t)
        assert n >= 1 and is_solution(n, xyz), (fam, t)
    return c


def lin(p):
    u, v = p
    if u == 0:
        return f"{v}"
    return f"{'' if u == 1 else u}t+{v}"


def lean_lin(p):
    u, v = p
    return f"{v}" if u == 0 else f"({u} * t + {v})"


def lean_theorem(c):
    M, r = c["M"], c["r"]
    om = "(by omega)"
    if c["kind"] == "B":
        doc = (f"family B, w = {c['w']}, e₁ = {c['e1']}, f₁ = {c['f1']}, e₂ = {c['e2']}, f₂ = {c['f2']}, "
               f"s = {lin(c['s'])}")
        body = (f"familyB _ {c['w']} {lean_lin(c['s'])} {c['e1']} {c['f1']} {c['e2']} {c['f2']} "
                + " ".join([om] * 6))
    else:
        name = "familyA" if c["kind"] == "A" else "familyC"
        doc = (f"family {c['kind'][0]}, a = {lin(c['a'])}, b = {c['b']}, c = {lin(c['c'])}, "
               f"d = {lin(c['d'])}, k = {c['k']}")
        body = (f"{name} _ {lean_lin(c['a'])} {c['b']} {lean_lin(c['c'])} {lean_lin(c['d'])} {c['k']} "
                + " ".join([om] * 7))
    return [f"/-- {doc}. -/",
            f"theorem mod_{M}_{r} (n : Nat) (hn : 2 ≤ n) (h : n % {M} = {r}) : Solvable n := by",
            f"  obtain ⟨t, rfl⟩ : ∃ t, n = {M} * t + {r} := ⟨n / {M}, by omega⟩",
            f"  exact {body}", ""]


def main():
    assert L == 6404580 and gcd(L0, Q) == 1
    assert is_solution(Q, SOL23)
    certs = {i: cert(fam) for i, fam in ROWS.items()}
    assert sorted(list(certs) + LEFT_Q + [0]) == list(range(Q))
    names = sorted({(c["M"], c["r"]) for c in certs.values()})
    assert len(names) == len(certs)

    # the class of residue i: M = 23 M', M' | 278460, r = 1 (mod M'), r = i (mod 23)
    for i, c in certs.items():
        M, r = c["M"], c["r"]
        assert M % Q == 0 and L0 % (M // Q) == 0 and L % M == 0
        assert r % (M // Q) == 1 % (M // Q) and r % Q == i
    # and directly: every residue mod L that is 1 mod L0
    left = []
    for v in range(Q):
        n = L0 * v + 1
        i = n % Q
        if i == 0:
            continue
        if i in LEFT_Q:
            left.append(n)
            continue
        assert n % certs[i]["M"] == certs[i]["r"]
    left.sort()
    assert left == [1, 5012281, 5569201]
    assert [x % Q for x in left] == [1, 6, 4]

    print("Family B: w = e1 f1 = e2 f2, e1 + n e2 + s = 5 w s")
    print("| class | $n$ | $w$ | $e_1$ | $f_1$ | $e_2$ | $f_2$ | $s$ | $e_1 + n e_2 = (5w-1)\\,s$ |")
    print("|---|---|---|---|---|---|---|---|---|")
    for M, r in names:
        c = next(x for x in certs.values() if (x["M"], x["r"]) == (M, r))
        if c["kind"] != "B":
            continue
        print(f"| ${r} \\bmod {M}$ | ${M}t+{r}$ | ${c['w']}$ | ${c['e1']}$ | ${c['f1']}$ | ${c['e2']}$ | "
              f"${c['f2']}$ | ${lin(c['s'])}$ | ${M * c['e2']}t+{c['e1'] + r * c['e2']}$ |")
    print()
    print("Families A and C: a + b = c k, and n + k = 5abd (A) or nk + 1 = 5abd (C)")
    print("| class | case | $n$ | $a$ | $b$ | $c$ | $d$ | $k$ | $a + b = ck$ | $n + k$ resp. $nk + 1$, $= 5abd$ |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for M, r in names:
        c = next(x for x in certs.values() if (x["M"], x["r"]) == (M, r))
        if c["kind"] == "B":
            continue
        k = c["k"]
        ab = (c["a"][0], c["a"][1] + c["b"])
        num = (M, r + k) if c["kind"] == "A" else (M * k, r * k + 1)
        print(f"| ${r} \\bmod {M}$ | {c['kind'][0]} | ${M}t+{r}$ | ${lin(c['a'])}$ | ${c['b']}$ | ${lin(c['c'])}$ | "
              f"${lin(c['d'])}$ | ${k}$ | ${lin(ab)}$ | ${lin(num)}$ |")
    print()
    print("| $i$ | class | $M'$ | | $i$ | class | $M'$ |")
    print("|---|---|---|---|---|---|---|")
    items = sorted(certs.items())
    half = (len(items) + 1) // 2
    for j in range(half):
        cells = []
        for i, c in items[j::half]:
            cells.append(f"${i}$ | ${c['r']} \\bmod {c['M']}$ | ${c['M'] // Q}$")
        print("| " + " | | ".join(cells) + " |")
    print()
    print("left modulo", L, ":", left, " phi(L) =", sum(1 for x in range(1, Q)) * 55296)

    if "--write" not in sys.argv:
        return
    old = "".join(open(f"lean/FiveOverN/{f}.lean").read()
                  for f in ("Results", "Classes", "Classes278460", "Three278460", "One278460"))
    for M, r in names + [(Q, 0)]:
        assert not re.search(rf"theorem mod_{M}_{r}\b", old), (M, r)
    assert "theorem cover_278460_one (n : Nat) (hn : 2 ≤ n) (h1 : n % 278460 ≠ 1) : Solvable n" in old
    x, y, z = SOL23
    lines = ["import FiveOverN.One278460", "", "/-!",
             "# The class 1 modulo 278460, cut by the prime 23", "",
             "Generated by `python3 code/gen_23.py --write`; do not edit by hand.", "",
             "Nineteen classes of the four families with moduli 69, 115, 299, 690 and 1449, and the multiples",
             "of 23, contain every `n ≡ 1 (mod 278460)` whose residue modulo 23 is not 1, 4 or 6.  All these",
             "moduli divide `6404580 = 278460 * 23`.",
             "-/", "", "namespace FiveOverN", "",
             f"/-- `5/{Q} = 1/{x} + 1/{y} + 1/{z}`, and a multiple of a solvable number is solvable. -/",
             f"theorem mod_{Q}_0 (n : Nat) (hn : 2 ≤ n) (h : n % {Q} = 0) : Solvable n := by",
             f"  obtain ⟨t, rfl⟩ : ∃ t, n = t * {Q} := ⟨n / {Q}, by omega⟩",
             f"  exact Solvable.mul_left t (by omega) ⟨{x}, {y}, {z}, by decide, by decide, by decide, by decide⟩",
             ""]
    for M, r in names:
        c = next(x for x in certs.values() if (x["M"], x["r"]) == (M, r))
        lines += lean_theorem(c)
    disj = " ∨ ".join(f"i = {i}" for i in range(Q))
    lines += [f"/-- A number below {Q} is one of `0, …, {Q - 1}`. -/",
              f"theorem cases_{Q} : ∀ i, i < {Q} → ({disj}) := by",
              "  decide", "",
              f"/-- Every `n ≥ 2` whose residue modulo {L} is not {left[0]}, {left[1]} or {left[2]} is solvable.",
              f"These three are the residues of the `n ≡ 1 (mod {L0})` with `n % {Q}` equal to 1, 6, 4. -/",
              f"theorem cover_{L} (n : Nat) (hn : 2 ≤ n) (h1 : n % {L} ≠ {left[0]})",
              f"    (h2 : n % {L} ≠ {left[1]}) (h3 : n % {L} ≠ {left[2]}) : Solvable n := by",
              f"  by_cases g : n % {L0} = 1",
              f"  · rcases cases_{Q} (n % {Q}) (Nat.mod_lt _ (by decide)) with " + " | ".join(["e"] * Q)]
    for i in range(Q):
        if i == 0:
            lines.append(f"    · exact mod_{Q}_0 n hn e")
        elif i in LEFT_Q:
            hyp = {1: "h1", 6: "h2", 4: "h3"}[i]
            lines.append(f"    · exact absurd (by omega) {hyp}")
        else:
            c = certs[i]
            lines.append(f"    · exact mod_{c['M']}_{c['r']} n hn (by omega)")
    lines += [f"  · exact cover_{L0}_one n hn g", "", "end FiveOverN", ""]
    with open(OUT, "w") as f:
        f.write("\n".join(lines))
    print(f"\n{len(names) + 1} theorems mod_M_r and cover_{L} written to {OUT}")


main()
