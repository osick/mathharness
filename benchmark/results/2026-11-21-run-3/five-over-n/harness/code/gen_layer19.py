"""Tooling for the layer 19 (exploration; the proof is the text in blueprint/layer-19.md and the Lean file).

From one table of identities - class r mod M, the number a, and the two divisors d1, d2 of n*x given as
c * n^i * (x/G)^j - it
  * checks every row by exact arithmetic (polynomial identities in t, and the equation
    5xyz = n(yz + xz + xy) for t = 0..300), and the bookkeeping of the statement for the first members of
    the class 1 mod 278460;
  * writes the pieces of the proof (notes/layer19_generated.md) and the Lean file
    (lean/FiveOverN/Layer19.lean).

Usage: python3 code/gen_layer19.py            check only
       python3 code/gen_layer19.py --write    check, then write the two files
"""
import sys
from math import gcd

L0 = 278460

# (k = n mod 23 or None, rho = n mod 19, M, r, a, (c1, i1, j1), (c2, i2, j2))
TABLE = [
    (None, 3, 190, 41, 19, (1, 0, 0), (1, 1, 1)),
    (None, 4, 95, 61, 129, (19, 1, 0), (1, 0, 1)),
    (None, 5, 95, 81, 14, (19, 1, 0), (1, 0, 1)),
    (None, 6, 380, 101, 19, (2, 0, 0), (1, 1, 1)),
    (None, 9, 190, 161, 29, (1, 0, 1), (38, 1, 0)),
    (None, 13, 380, 241, 19, (2, 0, 0), (1, 1, 1)),
    (None, 14, 95, 71, 24, (1, 0, 1), (1, 1, 0)),
    (None, 15, 95, 91, 4, (1, 0, 0), (19, 0, 0)),
    (None, 16, 190, 111, 19, (1, 0, 0), (1, 1, 1)),
    (None, 17, 190, 131, 249, (1, 0, 1), (38, 1, 0)),
    (None, 18, 95, 56, 19, (1, 0, 0), (1, 1, 0)),
    (4, 7, 4370, 2971, 19, (1, 0, 0), (46, 1, 0)),
    (4, 10, 15295, 9871, 5424, (1, 0, 1), (161, 1, 0)),
    (4, 11, 4370, 3431, 19, (23, 0, 0), (1, 0, 1)),
    (4, 12, 8740, 1361, 19, (1, 0, 1), (92, 0, 0)),
    (6, 2, 15295, 14841, 454, (1, 0, 1), (161, 1, 0)),
    (6, 7, 91770, 13231, 69, (1, 0, 1), (266, 0, 0)),
    (12, 2, 170430, 67471, 2488979, (2, 0, 1), (11362, 1, 0)),
    (12, 7, 6555, 4681, 69, (19, 0, 0), (1, 0, 1)),
    (12, 10, 511290, 273781, 494, (1, 0, 0), (207, 1, 0)),
    (12, 12, 8740, 7441, 1299, (1, 0, 1), (92, 1, 0)),
]

CASE1 = (0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18)
CASE2 = ((4, 7), (4, 10), (4, 11), (4, 12), (6, 2), (6, 7), (12, 2), (12, 7), (12, 10), (12, 12))


# ---------- polynomials in t, lists of coefficients, lowest first ----------

def padd(p, q):
    m = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(m)]


def pmul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def pval(p, t):
    return sum(c * t ** i for i, c in enumerate(p))


def ptex(p):
    terms = []
    for i in range(len(p) - 1, -1, -1):
        c = p[i]
        if c == 0:
            continue
        if i == 0:
            terms.append(f"{c}")
        elif i == 1:
            terms.append("t" if c == 1 else f"{c}t")
        else:
            terms.append(f"t^{i}" if c == 1 else f"{c}t^{i}")
    return " + ".join(terms)


def plean(p):
    terms = []
    for i in range(len(p) - 1, -1, -1):
        c = p[i]
        if c == 0:
            continue
        if i == 0:
            terms.append(f"{c}")
        else:
            mon = " * ".join(["t"] * i)
            terms.append(mon if c == 1 else f"{c} * {mon}")
    return " + ".join(terms)


def nterms(p):
    return sum(1 for c in p if c)


# ---------- one row ----------

class Row:
    def __init__(self, k, rho, M, r, a, f1, f2):
        self.k, self.rho, self.M, self.r, self.a, self.f1, self.f2 = k, rho, M, r, a, f1, f2
        assert 0 < r < M and M % 5 == 0
        assert (r + a) % 5 == 0
        self.n = [r, M]
        x0 = (r + a) // 5
        self.x = [x0, M // 5]
        self.G = gcd(x0, M // 5)
        self.xr = [x0 // self.G, M // (5 * self.G)]
        assert padd(pmul([5], self.x), [-a]) == self.n            # 5x = n + a
        assert pmul([self.G], self.xr) == self.x
        self.nx = pmul(self.n, self.x)
        self.d = []
        self.e = []
        for (c, i, j) in (f1, f2):
            assert self.G % c == 0
            d = [c]
            e = [self.G // c]
            d = pmul(d, self.n) if i else d
            d = pmul(d, self.xr) if j else d
            e = pmul(e, self.n) if not i else e
            e = pmul(e, self.xr) if not j else e
            assert pmul(d, e) == self.nx                          # n x = d e
            self.d.append(d)
            self.e.append(e)
        self.tot = padd(self.d[0], self.d[1])
        assert all(v % a == 0 for v in self.tot)                  # a | d1 + d2 coefficientwise
        self.s = [v // a for v in self.tot]
        self.y = pmul(self.e[0], self.s)
        self.z = pmul(self.e[1], self.s)
        for p in (self.n, self.x, self.xr, self.d[0], self.d[1], self.e[0], self.e[1], self.s, self.y, self.z):
            assert all(c >= 0 for c in p) and p[0] > 0            # positive for every t >= 0
        for t in range(301):
            n, x, y, z = (pval(p, t) for p in (self.n, self.x, self.y, self.z))
            assert 5 * x * y * z == n * (y * z + x * z + x * y)
        # the class
        assert r % 19 == rho
        self.m = M // 19 if k is None else M // 437
        assert self.m * (19 if k is None else 437) == M
        assert L0 % self.m == 0 and r % self.m == 1 and gcd(self.m, 437) == 1
        if k is not None:
            assert r % 23 == k

    # --- text ---
    def name(self):
        return f"mod_{self.M}_{self.r}"

    def target(self):
        return f"{self.rho}" if self.k is None else f"({self.k}, {self.rho})"

    def xr_tex(self):
        return ptex(self.xr)

    def d_tex(self, idx):
        """(symbolic, expanded or None)"""
        c, i, j = (self.f1, self.f2)[idx]
        G = self.G
        d = self.d[idx]
        if not i and not j:
            return f"{c}", None
        if i and not j:
            return ("n" if c == 1 else f"{c}n"), (ptex(d) if c != 1 else None)
        if j and not i:
            if G == 1:
                return "x", None
            q = G // c
            left = "x" if q == 1 else f"x/{q}"
            if c == 1:
                return f"{left} = {ptex(self.xr)}", None
            return f"{left} = {c}({ptex(self.xr)})", None
        q = G // c
        left = "nx" if q == 1 else f"nx/{q}"
        body = f"n({ptex(self.xr)})" if c == 1 else f"{c}n({ptex(self.xr)})"
        return f"{left} = {body}", ptex(d)

    def e_factors(self, idx):
        c, i, j = (self.f1, self.f2)[idx]
        fs = []
        if self.G // c != 1:
            fs.append(("const", [self.G // c]))
        if not i:
            fs.append(("n", self.n))
        if not j:
            fs.append(("xr", self.xr))
        return fs

    def e_tex(self, idx):
        fs = self.e_factors(idx)
        if not fs:
            return "1"
        out = ""
        for kind, p in fs:
            if kind == "const":
                out += f"{p[0]}"
            elif kind == "n":
                out += "n"
            else:
                out += f"({ptex(p)})" if (len(fs) > 1) else ptex(p)
        return out

    def prod_tex(self, idx):
        """e_idx * s as a product"""
        fs = self.e_factors(idx)
        s = self.s
        if s == [1]:
            return self.e_tex(idx) if fs else "1"
        if len(s) == 1:
            # constant s: merge with the constant of e
            const = s[0]
            rest = ""
            for kind, p in fs:
                if kind == "const":
                    const *= p[0]
                elif kind == "n":
                    rest += "n"
                else:
                    rest += f"({ptex(p)})"
            return f"{const}{rest}"
        out = ""
        for kind, p in fs:
            if kind == "const":
                out += f"{p[0]}"
            elif kind == "n":
                out += "n"
            else:
                out += f"({ptex(p)})"
        return out + f"({ptex(s)})"

    def x_tex(self):
        if self.G == 1:
            return ptex(self.x)
        return f"{ptex(self.x)} = {self.G}({ptex(self.xr)})"

    def paragraph(self):
        a = self.a
        head = (f"- *The residue ${self.rho}$, class ${self.r} \\bmod {self.M}$: $n = {ptex(self.n)}$.*"
                if self.k is None else
                f"- *The pair $({self.k}, {self.rho})$, class ${self.r} \\bmod {self.M}$: $n = {ptex(self.n)}$.*")
        five_x = pmul([5], self.x)
        lines = [head,
                 f"  Take $a = {a}$ and $x = {self.x_tex()}$; then $5x = {ptex(five_x)} = n + {a}$."]
        s1, ex1 = self.d_tex(0)
        s2, ex2 = self.d_tex(1)
        t1 = f"$d_1 = {s1}$" + (f" $= {ex1}$" if ex1 else "")
        t2 = f"$d_2 = {s2}$" + (f" $= {ex2}$" if ex2 else "")
        nx_tex = ("n(" + ptex(self.xr) + ")") if self.G == 1 else f"{self.G}\\,n\\,({ptex(self.xr)})"
        lines.append(f"  Take {t1} and {t2}. Both divide $nx = {nx_tex}$: $nx = d_1 e_1 = d_2 e_2$ with "
                     f"$e_1 = {self.e_tex(0)}$ and $e_2 = {self.e_tex(1)}$.")
        tot = self.tot
        s = self.s
        if len(s) == 1:
            lines.append(f"  Their sum is $d_1 + d_2 = {ptex(tot)} = {a} \\cdot {s[0]}$, so $s = {s[0]}$, and")
        else:
            since = []
            for i in range(len(s) - 1, -1, -1):
                if s[i]:
                    since.append(f"${a} \\cdot {s[i]} = {tot[i]}$")
            since_txt = ", ".join(since[:-1]) + (" and " if len(since) > 1 else "") + since[-1]
            lines.append(f"  Their sum is $d_1 + d_2 = {ptex(tot)} = {a}\\,({ptex(s)})$, since {since_txt}. "
                         f"So $s = {ptex(s)}$, and")
        lines.append(f"  $$y = e_1 s = {self.prod_tex(0)}, \\qquad z = e_2 s = {self.prod_tex(1)}.$$")
        return "\n".join(lines)

    def step1_row(self):
        r, m = self.r, self.m
        c19 = f"${r} = {r // 19} \\cdot 19 + {r % 19}$"
        cm = f"${r} = {(r - 1) // m} \\cdot {m} + 1$"
        if self.k is None:
            return f"| {self.rho} | {m} | {r} | {c19} | {cm} | ${r} \\bmod {self.M}$ |"
        c23 = f"${r} = {r // 23} \\cdot 23 + {r % 23}$"
        return f"| $({self.k}, {self.rho})$ | {m} | {r} | {c23} | {c19} | {cm} | ${r} \\bmod {self.M}$ |"

    def summary_row(self):
        s = self.s
        stex = ptex(s)
        return (f"| ${self.r} \\bmod {self.M}$ | {self.a} | ${ptex(self.x)}$ | ${self.d_short(0)}$ | "
                f"${self.d_short(1)}$ | ${stex}$ | ${self.prod_short(0)}$ | ${self.prod_short(1)}$ |")

    def d_short(self, idx):
        c, i, j = (self.f1, self.f2)[idx]
        if not i and not j:
            return f"{c}"
        if i and not j:
            return "n" if c == 1 else f"{c}n"
        q = self.G // c
        base = "nx" if i else "x"
        return base if q == 1 else f"{base}/{q}"

    def prod_short(self, idx):
        fs = self.e_factors(idx)
        s = self.s
        out = ""
        const = 1
        rest = ""
        for kind, p in fs:
            if kind == "const":
                const *= p[0]
            elif kind == "n":
                rest += "n"
            else:
                rest += f"({ptex(p)})"
        if len(s) == 1:
            const *= s[0]
            tail = ""
        else:
            tail = "s"
        out = (f"{const}" if const != 1 or not (rest or tail) else "") + rest + tail
        return out

    # --- Lean ---
    def lean_factor(self, p):
        if len(p) == 1:
            return f"{p[0]}"
        return f"({plean(p)})"

    def lean_prod(self, idx):
        fs = [p for _, p in self.e_factors(idx)]
        if self.s != [1]:
            fs = fs + [self.s]
        assert fs
        # merge constants into one leading numeral
        const = 1
        polys = []
        for p in fs:
            if len(p) == 1:
                const *= p[0]
            else:
                polys.append(p)
        parts = ([f"{const}"] if const != 1 or not polys else []) + [self.lean_factor(p) for p in polys]
        expr = parts[-1]
        pos = "by omega"
        for part in reversed(parts[:-1]):
            expr = f"{part} * ({expr})" if " * (" in expr or len(parts) > 2 and expr != parts[-1] else f"{part} * {expr}"
            pos = f"Nat.mul_pos (by omega) ({pos})" if pos != "by omega" else "Nat.mul_pos (by omega) (by omega)"
        return expr, pos

    def lean_theorem(self):
        M, r = self.M, self.r
        ey, py = self.lean_prod(0)
        ez, pz = self.lean_prod(1)
        tgt = (f"`n ≡ {self.rho} (mod 19)`" if self.k is None
               else f"`n ≡ {self.k} (mod 23)`, `n ≡ {self.rho} (mod 19)`")
        doc = (f"/-- {tgt}: `n = {plean(self.n)}`, `a = {self.a}`, `x = {plean(self.x)}`, "
               f"`s = {plean(self.s)}`. -/")
        body = (f"theorem {self.name()} (n : Nat) (hn : 2 ≤ n) (h : n % {M} = {r}) : Solvable n := by\n"
                f"  obtain ⟨t, rfl⟩ : ∃ t, n = {M} * t + {r} := ⟨n / {M}, by omega⟩\n"
                f"  exact ⟨{plean(self.x)}, {ey},\n"
                f"    {ez},\n"
                f"    by omega, {py},\n"
                f"    {pz}, by grind⟩")
        return wrap_doc(doc) + "\n" + body


def wrap_doc(doc, width=104):
    words = doc.split(" ")
    lines = []
    cur = ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w) if cur else w
    lines.append(cur)
    return "\n".join(lines)


def rows():
    return [Row(*spec) for spec in TABLE]


# ---------- the bookkeeping of the statement ----------

def check_statement(rs, members=6000):
    by_rho = {r.rho: r for r in rs if r.k is None}
    by_pair = {(r.k, r.rho): r for r in rs if r.k is not None}
    assert sorted(by_rho) == sorted(c for c in CASE1 if c != 0)
    assert sorted(by_pair) == sorted(CASE2)
    hits = 0
    for j in range(1, members + 1):
        n = 1 + L0 * j
        k, rho = n % 23, n % 19
        row = None
        if rho == 0:
            q = n // 19
            x, y, z = 4 * q, 152 * q, 152 * q
            assert 5 * x * y * z == n * (y * z + x * z + x * y)
            hits += 1
            continue
        if rho in by_rho:
            row = by_rho[rho]
        elif (k, rho) in by_pair:
            row = by_pair[(k, rho)]
        if row is None:
            continue
        assert n % row.M == row.r, (n, row.M, row.r)
        t = n // row.M
        # the divisor-pair data on the integers, not through the polynomials
        a = row.a
        assert (n + a) % 5 == 0
        x = (n + a) // 5
        ds = []
        for (c, i, j2) in (row.f1, row.f2):
            xr = x // row.G
            assert x % row.G == 0
            d = c * (n if i else 1) * (xr if j2 else 1)
            assert (n * x) % d == 0
            ds.append(d)
        assert (ds[0] + ds[1]) % a == 0
        s = (ds[0] + ds[1]) // a
        y = n * x // ds[0] * s
        z = n * x // ds[1] * s
        assert x > 0 and y > 0 and z > 0
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
        assert (x, y, z) == (pval(row.x, t), pval(row.y, t), pval(row.z, t))
        hits += 1
    return hits


# ---------- output ----------

LEAN_HEAD = '''import FiveOverN.Solvable

/-!
# The class 1 modulo 278460: twelve residues modulo 19, ten pairs of residues modulo 23 and 19

Let `n ≡ 1 (mod 278460)`. If the residue of `n` modulo 19 is one of
`0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18`, or the pair `(n mod 23, n mod 19)` is one of
`(4,7), (4,10), (4,11), (4,12), (6,2), (6,7), (12,2), (12,7), (12,10), (12,12)`, then `n` is solvable.
A multiple of 19 is solvable because `5/19 = 1/4 + 1/152 + 1/152`. In the other cases `n` lies in one of
twenty-one classes, and each class is an instance of the divisor-pair lemma with `5 x = n + a`, so that
`5/n = 1/x + a/(n x)`, and `a/(n x) = (d₁ + d₂)/(n x s)` with `d₁ + d₂ = a s`:

'''


def lean_table(rs):
    lines = ["| target     | `n`                    | `a`     | `x`                  | `d₁`    | `d₂`      | `s` |",
             "|------------|------------------------|---------|----------------------|---------|-----------|-----|"]
    for r in rs:
        tgt = f"{r.rho}" if r.k is None else f"({r.k},{r.rho})"
        lines.append(f"| {tgt} | `{ptex(r.n)}` | {r.a} | `{ptex(r.x)}` | `{r.d_short(0)}` | "
                     f"`{r.d_short(1)}` | `{ptex(r.s)}` |")
    return "\n".join(lines)


def lean_file(rs):
    out = LEAN_HEAD + lean_table(rs) + '''

The target is the residue of `n` modulo 19, or the pair of its residues modulo 23 and modulo 19. The triple
is `x`, `y = (n x / d₁) s`, `z = (n x / d₂) s`; in each theorem it is written out in `t`.
-/

namespace FiveOverN

/-- `n = 19k`: `5/n = 1/(4k) + 1/(152k) + 1/(152k)`. -/
theorem mod_19_0 (n : Nat) (hn : 2 ≤ n) (h : n % 19 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 19 * k := ⟨n / 19, by omega⟩
  exact ⟨4 * k, 152 * k, 152 * k, by omega, by omega, by omega, by grind⟩

'''
    for r in rs:
        out += r.lean_theorem() + "\n\n"
    # layer_19
    indep = [r for r in rs if r.k is None]
    joint = [r for r in rs if r.k is not None]
    disj = ["n % 19 = 0"] + [f"n % 19 = {r.rho}" for r in indep] + \
           [f"(n % 23 = {r.k} ∧ n % 19 = {r.rho})" for r in joint]
    # wrap the disjunction
    lines = []
    cur = "    (hc : "
    for i, dj in enumerate(disj):
        piece = dj + (" ∨" if i < len(disj) - 1 else ") :")
        if len(cur) + len(piece) + 1 > 104:
            lines.append(cur.rstrip())
            cur = "      " + piece + " "
        else:
            cur += piece + " "
    lines.append(cur.rstrip())
    pats = ["h19"] * (1 + len(indep)) + ["⟨h23, h19⟩"] * len(joint)
    pat_lines = []
    cur = "  rcases hc with "
    for i, p in enumerate(pats):
        piece = p + (" |" if i < len(pats) - 1 else "")
        if len(cur) + len(piece) + 1 > 104:
            pat_lines.append(cur.rstrip())
            cur = "    " + piece + " "
        else:
            cur += piece + " "
    pat_lines.append(cur.rstrip())
    out += '''/-! ## The classes

For each target, the class of `n`: from `n ≡ 1 (mod 278460)` first `n ≡ 1 (mod m)` for the divisor `m` of
278460 that the class needs, then the class modulo `19 m`, and for a pair the class modulo `437 m`, by the
Chinese remainder theorem (`omega`, one modulus at a time, with the hypotheses not needed cleared). -/

'''
    for r in rs:
        if r.k is None:
            out += (f"theorem layer_19_class_{r.M}_{r.r} (n : Nat) (h : n % 278460 = 1) (h19 : n % 19 = {r.rho}) :\n"
                    f"    n % {r.M} = {r.r} := by\n"
                    f"  have hm : n % {r.m} = 1 := by omega\n"
                    f"  clear h\n"
                    f"  omega\n\n")
        else:
            out += (f"theorem layer_19_class_{r.M}_{r.r} (n : Nat) (h : n % 278460 = 1) (h23 : n % 23 = {r.k})\n"
                    f"    (h19 : n % 19 = {r.rho}) : n % {r.M} = {r.r} := by\n"
                    f"  have hm : n % {r.m} = 1 := by clear h23 h19; omega\n"
                    f"  have h1 : n % {19 * r.m} = {r.r % (19 * r.m)} := by clear h h23; omega\n"
                    f"  clear h hm h19\n"
                    f"  omega\n\n")
    out += '''/-- The layer as one statement: an `n ≥ 2` with `n ≡ 1 (mod 278460)` whose residue modulo 19 is one of
`0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18`, or whose pair of residues modulo 23 and modulo 19 is one of the
ten pairs `(4,7), (4,10), (4,11), (4,12), (6,2), (6,7), (12,2), (12,7), (12,10), (12,12)`, is solvable.
Such an `n` is a multiple of 19 or lies in one of the twenty-one classes above. -/
theorem layer_19 (n : Nat) (hn : 2 ≤ n) (h : n % 278460 = 1)
'''
    out += "\n".join(lines) + "\n    Solvable n := by\n"
    out += "\n".join(pat_lines) + "\n"
    out += "  · exact mod_19_0 n hn h19\n"
    for r in rs:
        args = "n h h19" if r.k is None else "n h h23 h19"
        out += f"  · exact {r.name()} n hn (layer_19_class_{r.M}_{r.r} {args})\n"
    out += "\nend FiveOverN\n"
    return out


def markdown_pieces(rs):
    indep = [r for r in rs if r.k is None]
    joint = [r for r in rs if r.k is not None]
    out = "<!-- generated by code/gen_layer19.py -->\n\n"
    out += "### step 1, residues\n\n"
    out += "| $\\rho = n \\bmod 19$ | $m$ | $r$ | $r \\equiv \\rho \\pmod{19}$ | $r \\equiv 1 \\pmod m$ | class of $n$ |\n"
    out += "|---|---|---|---|---|---|\n"
    out += "\n".join(r.step1_row() for r in indep) + "\n\n"
    out += "### step 1, pairs\n\n"
    out += ("| $(k, \\rho)$ | $m$ | $r$ | $r \\equiv k \\pmod{23}$ | $r \\equiv \\rho \\pmod{19}$ | "
            "$r \\equiv 1 \\pmod m$ | class of $n$ |\n")
    out += "|---|---|---|---|---|---|---|\n"
    out += "\n".join(r.step1_row() for r in joint) + "\n\n"
    out += "### step 2\n\n"
    out += "\n".join(r.paragraph() for r in rs) + "\n\n"
    out += "### summary\n\n"
    out += "| class of $n$ | $a$ | $x$ | $d_1$ | $d_2$ | $s$ | $y$ | $z$ |\n|---|---|---|---|---|---|---|---|\n"
    out += "\n".join(r.summary_row() for r in rs) + "\n\n"
    out += "### facts\n\n"
    ms = sorted({r.m for r in rs})
    out += "m used: " + ", ".join(f"{m} (278460 = {m} * {L0 // m})" for m in ms) + "\n"
    out += "M = 19 m or 437 m: " + ", ".join(
        f"{r.M} = {'19' if r.k is None else '437'} * {r.m}" for r in rs) + "\n"
    out += "lean names: " + ", ".join(f"FiveOverN.{r.name()}" for r in rs) + "\n"
    return out


def main():
    rs = rows()
    hits = check_statement(rs)
    print(f"{len(rs)} rows checked (polynomial identities, positivity, the equation for t = 0..300); "
          f"statement: {hits} of the first 6000 members of the class 1 mod {L0} satisfy the hypothesis and "
          f"are solved by the table")
    lc = 1
    for r in rs:
        lc = lc * r.M // gcd(lc, r.M)
    print(f"lcm of the moduli: {lc}; divides 278460 * 437: {(L0 * 437) % lc == 0}")
    if "--write" in sys.argv:
        with open("notes/layer19_generated.md", "w") as f:
            f.write(markdown_pieces(rs))
        with open("lean/FiveOverN/Layer19.lean", "w") as f:
            f.write(lean_file(rs))
        print("wrote notes/layer19_generated.md and lean/FiveOverN/Layer19.lean")


if __name__ == "__main__":
    main()
