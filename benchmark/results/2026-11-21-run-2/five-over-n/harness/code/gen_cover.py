"""Generate the Lean proof that every n >= 2 with n % 278460 != 1 is solvable.

Usage:  python3 code/gen_cover.py            writes lean/FiveOverN/Families.lean, lean/FiveOverN/Cover.lean
                                             and notes/cover-table.md
        python3 code/gen_cover.py --dry      prints the statistics only

What it does.
1. It enumerates *family classes*: residue classes rho mod W, W | 278460, on which the lemma
   `solvable_type_one` or `solvable_type_two` applies with parameters that are polynomials in k,
   where n = W*k + rho, k >= 0.  Seven one-parameter families are used (see FAMILIES below).
   Each candidate is checked here with exact polynomial arithmetic (the two hypotheses of the lemma
   as polynomial identities in k, all coefficients >= 0, constant terms of the positive parameters >= 1).
   Lean checks all of it again; this script decides nothing.
2. It builds a tree of case distinctions below the class 1 mod 60: a class r mod m is a leaf if one
   family class contains it, otherwise it is split by the residue modulo the next of 7, 13, 17, 9.
3. It writes one Lean theorem `mod_W_rho` per family class used, one theorem `mod_m_r` per inner
   node of the tree, and the theorems `not_mod_m_1` along the path of the class of 1.
"""
import itertools
import sys
from math import gcd

M = 278460
D = M // 5
BASE = 60


def divisors(n):
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i != n // i:
                ds.append(n // i)
        i += 1
    return sorted(ds)


# ---------------------------------------------------------------- polynomials in k (lists, low degree first)
def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def padd(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def pmul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def deg(p):
    return len(trim(p)) - 1


def lean_poly(p):
    """Expanded form with natural coefficients, e.g. 35 * (k * k) + 12 * k + 3."""
    p = trim(p)
    terms = []
    for d in range(len(p) - 1, -1, -1):
        a = p[d]
        if a == 0:
            continue
        if d == 0:
            terms.append(str(a))
        else:
            mono = "k" if d == 1 else "(" + " * ".join(["k"] * d) + ")"
            terms.append(mono if a == 1 else "%d * %s" % (a, mono))
    return " + ".join(terms) if terms else "0"


def arg(p):
    s = lean_poly(p)
    return s if s.isdigit() else "(" + s + ")"


# ---------------------------------------------------------------- the seven families
def families():
    """Yield candidates (type, W, rho, params) with params a dict of polynomials in k."""
    # A: type one, c2 = c, q, t fixed, u*t = 5c^2q + 1;  c1 runs;  n = 5cq*c1 - u
    for cq in divisors(D):
        for c in divisors(cq):
            q = cq // c
            w = 5 * c * c * q + 1
            W = 5 * cq
            for u in divisors(w):
                t = w // u
                rho = (-u) % W
                c10 = (rho + u) // W
                yield (1, W, rho, dict(c1=[c10, 1], c2=[c], q=[q], t=[t], s=[t * c10 - c, t]), "A")
    # A': type one, c1, c2 = c, t fixed, s = c1*t - c;  q runs;  n*t + 1 = 5*c*s*q
    for cs in divisors(D):
        for c in divisors(cs):
            s = cs // c
            W = 5 * cs
            for t in divisors(s + c):
                if gcd(t, W) != 1:
                    continue
                rho = (-pow(t, -1, W)) % W
                c1 = (s + c) // t
                q0 = (rho * t + 1) // W
                yield (1, W, rho, dict(c1=[c1], c2=[c], q=[q0, t], t=[t], s=[s]), "A'")
    for P in divisors(D):
        for e in divisors(D // P):
            W = 5 * P * e
            for c1 in divisors(P):
                o = P // c1
                # A'': type one, c1, q = o, e = 5*c1*c2*q - n fixed;  c2 = B + e*k with e | 1 + 5*B^2*q
                for beta in range(e):
                    if (1 + 5 * beta * beta * o) % e == 0:
                        base = 5 * P * beta - e
                        rho = base % W
                        B = beta + e * ((rho - base) // W)
                        t = [(1 + 5 * o * B * B) // e, 10 * o * B, 5 * o * e]
                        s = [c1 * t[0] - B, c1 * t[1] - e, c1 * t[2]]
                        yield (1, W, rho, dict(c1=[c1], c2=[B, e], q=[o], t=t, s=s), "A''")
                # A''': type one, c1, c2 = o, e fixed;  q = Q + e*k with e | 1 + 5*c2^2*Q
                for q0 in range(e):
                    if (1 + 5 * o * o * q0) % e == 0:
                        base = 5 * P * q0 - e
                        rho = base % W
                        Q = q0 + e * ((rho - base) // W)
                        t = [(1 + 5 * o * o * Q) // e, 5 * o * o]
                        s = [c1 * t[0] - o, c1 * t[1]]
                        yield (1, W, rho, dict(c1=[c1], c2=[o], q=[Q, e], t=t, s=s), "A'''")
                # B'': type two, c1, q = o, e fixed;  c2 = -c1 + e*s, s runs
                base = -5 * c1 * c1 * o - e
                rho = base % W
                j0 = (rho - base) // W
                yield (2, W, rho, dict(c1=[c1], c2=[e * j0 - c1, e], q=[o], s=[j0, 1]), "B''")
    # B: type two, c1, c2, s fixed, s | c1 + c2;  q runs;  n = 5*c1*c2*q - (c1+c2)/s
    for P in divisors(D):
        for c1 in divisors(P):
            c2 = P // c1
            if c2 < c1:
                continue
            W = 5 * P
            for s in divisors(c1 + c2):
                u = (c1 + c2) // s
                yield (2, W, (-u) % W, dict(c1=[c1], c2=[c2], q=[(u + (-u) % W) // W, 1], s=[s]), "B")
    # B': type two, c1, q, s fixed, W = 5*c1*q*s - 1;  c2 runs;  n*s + c1 = W*c2
    for W in divisors(M):
        if W % 5 != 4:
            continue
        P = (W + 1) // 5
        for c1 in divisors(P):
            for s in divisors(P // c1):
                q = P // (c1 * s)
                rho = (-c1 * pow(s, -1, W)) % W
                c20 = (rho * s + c1) // W
                yield (2, W, rho, dict(c1=[c1], c2=[c20, s], q=[q], s=[s]), "B'")


def valid(typ, W, rho, P):
    """Exact check of the hypotheses of solvable_type_one / solvable_type_two for n = W*k + rho, k >= 0."""
    n = [rho, W]
    names = ["c1", "c2", "q", "s"] + (["t"] if typ == 1 else [])
    for name in names:
        p = trim(P[name])
        if any(a < 0 for a in p):
            return False
        if name != "t" and p[0] < 1:
            return False
    if rho < 2:
        return False
    if typ == 1:
        if trim(pmul(P["c1"], P["t"])) != padd(P["c2"], P["s"]):
            return False
        return padd(pmul(n, P["t"]), [1]) == pmul(pmul(pmul([5], P["c2"]), P["q"]), P["s"])
    lhs = padd(padd(pmul(n, P["s"]), P["c1"]), P["c2"])
    return lhs == pmul(pmul(pmul(pmul([5], P["c1"]), P["c2"]), P["q"]), P["s"])


def cost(typ, P):
    d = max(deg(p) for p in P.values())
    return (d, typ, sum(sum(p) for p in P.values()))


def family_table():
    """(W, rho) -> best valid candidate, for the classes that meet 1 mod 60 in units."""
    best = {}
    for typ, W, rho, P, tag in families():
        if M % W or gcd(rho, W) != 1 or (rho - 1) % gcd(W, BASE):
            continue
        if not valid(typ, W, rho, P):
            continue
        key = (W, rho)
        c = cost(typ, P)
        if key not in best or c < best[key][0]:
            best[key] = (c, typ, P, tag)
    return best


# ---------------------------------------------------------------- the tree
def find_leaf(m, r, by_mod):
    """The family class (W, rho) with W | m containing r mod m, smallest W first; or None."""
    for W in by_mod:
        if m % W == 0 and (r % W) in by_mod[W]:
            return (W, r % W)
    return None


def build(order, by_mod):
    """Tree below 1 mod 60.  Returns (inner, used): inner maps (m, r) -> (p, [(a, child)]), where a child is
    ('zero', p) | ('one',) | ('leaf', W, rho) | ('node', m', r')."""
    inner = {}
    used = set()

    def children(m, r, depth):
        p = order[depth]
        kids = []
        if p == 9:
            for i in range(3):
                kids.append(((r + m * i) % 9, (m * 3, r + m * i)))
        else:
            for a in range(p):
                if a == 0:
                    kids.append((0, None))
                else:
                    # r' = r mod m, = a mod p
                    rr = next(x for x in range(r, m * p, m) if x % p == a)
                    kids.append((a, (m * p, rr)))
        return p, kids

    def go(m, r, depth):
        p, kids = children(m, r, depth)
        out = []
        for a, child in kids:
            if child is None:
                out.append((a, ("zero", p)))
                continue
            mm, rr = child
            if rr == 1:
                out.append((a, ("one",)))
                go(mm, rr, depth + 1) if depth + 1 < len(order) else None
                continue
            leaf = find_leaf(mm, rr, by_mod)
            if leaf is not None:
                used.add(leaf)
                out.append((a, ("leaf",) + leaf))
            else:
                if depth + 1 >= len(order):
                    raise SystemExit("class %d mod %d is not covered" % (rr, mm))
                out.append((a, ("node", mm, rr)))
                go(mm, rr, depth + 1)
        inner[(m, r)] = (p, out)

    go(BASE, 1, 0)
    return inner, used


# ---------------------------------------------------------------- Lean
HEADER_FAMILIES = '''import FiveOverN.Solvable
import FiveOverN.Basic

/-!
# Family classes

Generated by `python3 code/gen_cover.py`; do not edit by hand.

Every theorem `mod_W_r` here says that every `n ≥ 2` with `n % W = r` is solvable, and is proved by
writing `n = W * k + r` and giving the parameters of `solvable_type_one` or `solvable_type_two` as
polynomials in `k`.  The moduli divide `278460 = 2^2 * 3^2 * 5 * 7 * 13 * 17`.
-/

namespace FiveOverN

/-- Every multiple of 7 is solvable: `5/7 = 1/2 + 1/5 + 1/70`. -/
theorem mod_7_0 (n : Nat) (hn : 2 ≤ n) (h : n % 7 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 7 * k := ⟨n / 7, by omega⟩
  exact ⟨2 * k, 5 * k, 70 * k, by omega, by omega, by omega, by grind⟩

/-- Every multiple of 13 is solvable: `5/13 = 1/3 + 1/20 + 1/780`. -/
theorem mod_13_0 (n : Nat) (hn : 2 ≤ n) (h : n % 13 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 13 * k := ⟨n / 13, by omega⟩
  exact ⟨3 * k, 20 * k, 780 * k, by omega, by omega, by omega, by grind⟩

/-- Every multiple of 17 is solvable: `5/17 = 1/4 + 1/23 + 1/1564`. -/
theorem mod_17_0 (n : Nat) (hn : 2 ≤ n) (h : n % 17 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 17 * k := ⟨n / 17, by omega⟩
  exact ⟨4 * k, 23 * k, 1564 * k, by omega, by omega, by omega, by grind⟩
'''


def lean_family(W, rho, typ, P):
    def tac(linear):
        return "(by omega)" if linear else "(by grind)"

    const = lambda name: deg(P[name]) == 0
    lines = []
    if typ == 1:
        doc = "type one: c₁ = %s, c₂ = %s, q = %s, t = %s, s = %s" % tuple(
            lean_poly(P[x]) for x in ("c1", "c2", "q", "t", "s"))
        h1 = const("c1") or const("t")
        h2 = const("t") and sum(0 if const(x) else 1 for x in ("c2", "q", "s")) <= 1
        call = "solvable_type_one _ %s %s %s %s %s" % tuple(arg(P[x]) for x in ("c1", "c2", "q", "t", "s"))
        proofs = [tac(h1), tac(h2)]
    else:
        doc = "type two: c₁ = %s, c₂ = %s, q = %s, s = %s" % tuple(
            lean_poly(P[x]) for x in ("c1", "c2", "q", "s"))
        h = const("s") and sum(0 if const(x) else 1 for x in ("c1", "c2", "q")) <= 1
        call = "solvable_type_two _ %s %s %s %s" % tuple(arg(P[x]) for x in ("c1", "c2", "q", "s"))
        proofs = [tac(h)]
    lines.append("/-- `n = %d * k + %d`, %s. -/" % (W, rho, doc))
    lines.append("theorem mod_%d_%d (n : Nat) (hn : 2 ≤ n) (h : n %% %d = %d) : Solvable n := by" % (W, rho, W, rho))
    lines.append("  obtain ⟨k, rfl⟩ : ∃ k, n = %d * k + %d := ⟨n / %d, by omega⟩" % (W, rho, W))
    lines.append("  exact %s" % call)
    lines.append("    (by omega) (by omega) (by omega) (by omega) (by omega) " + " ".join(proofs))
    return "\n".join(lines)


HEADER_COVER = '''import FiveOverN.Solvable
import FiveOverN.Results
import FiveOverN.Families

/-!
# Every `n ≥ 2` with `n % 278460 ≠ 1` is solvable

Generated by `python3 code/gen_cover.py`; do not edit by hand.

For each `p` of 7, 13, 17, 9 there is a theorem `solvable_of_mod_p_ne_one`: an `n ≥ 2` that is `1`
modulo some of 4, 3, 5, 7 and is not `1` modulo `p` is solvable, because every residue of `n` modulo `p`
other than `1` puts `n` into a family class of `FiveOverN/Families.lean`.  With `not_mod_60_1` this leaves
only the `n` that are `1` modulo 60, 7, 13, 17 and 9, that is modulo `278460`.

`omega` is slow when several congruences with a large least common multiple are in the context, so
every call here sees small moduli only, and the Chinese remainder step is done with `Nat.lcm_dvd`.
-/

namespace FiveOverN

/-- If `n % m = 1` then `m ∣ n - 1`. -/
theorem dvd_pred_of_mod_eq_one (n m : Nat) (h : n % m = 1) : m ∣ n - 1 :=
  ⟨n / m, by have := Nat.div_add_mod n m; omega⟩

/-- If `m ∣ n - 1` with `n ≥ 2` and `m ≥ 2`, then `n % m = 1`. -/
theorem mod_eq_one_of_dvd_pred (n m : Nat) (hn : 2 ≤ n) (hm : 2 ≤ m) (h : m ∣ n - 1) : n % m = 1 := by
  obtain ⟨c, hc⟩ := h
  have hn' : n = m * c + 1 := by omega
  rw [hn', Nat.mul_add_mod]
  exact Nat.mod_eq_of_lt hm

/-- The parts of `n ≡ 1 (mod 60)`. -/
theorem mod_60_parts (n : Nat) (h : n % 60 = 1) : n % 4 = 1 ∧ n % 3 = 1 ∧ n % 5 = 1 := by
  omega
'''

# the hypotheses a theorem solvable_of_mod_p_ne_one may have: name -> modulus
SMALL = {"h4": 4, "h3": 3, "h5": 5, "h7": 7, "h13": 13, "h17": 17}


def lean_cover(order, inner):
    out = [HEADER_COVER]
    if any(r != 1 for (_, r) in inner):
        raise SystemExit("the tree has inner nodes off the class of 1: not supported by this generator")
    calls = []
    prev = BASE
    before = ["h4", "h3", "h5"]
    for p in order:
        _, kids = inner[(prev, 1)]
        q = 3 if p == 9 else p
        res = [a for a, _ in kids]
        leaves = [c for _, c in kids if c[0] == "leaf"]
        # which of the congruences n = 1 mod 4, 3, 5, ... the leaves need
        need = [hname for hname in before
                if any(gcd(W // gcd(W, p), SMALL[hname]) > 1 for (_, W, _) in leaves)]
        if p == 9 and "h3" not in need:
            need.append("h3")
        hyps = " ".join("(%s : n %% %d = 1)" % (hname, SMALL[hname]) for hname in need)
        out.append("/-- An `n ≥ 2` that is `1` modulo %s and not `1` modulo %d is solvable. -/"
                   % (", ".join(str(SMALL[x]) for x in need) if need else "nothing", p))
        out.append("theorem solvable_of_mod_%d_ne_one (n : Nat) (hn : 2 ≤ n) %s" % (p, hyps))
        out.append("    (h : n %% %d ≠ 1) : Solvable n := by" % p)
        alts = " ∨ ".join("n %% %d = %d" % (p, a) for a in res)
        out.append("  have hp : %s := by" % alts)
        out.append("    clear %s" % " ".join(["h"] + [x for x in need if not (p == 9 and x == "h3")]))
        out.append("    omega")
        out.append("  rcases hp with %s" % " | ".join(["hp"] * len(res)))
        for a, child in kids:
            if child[0] == "zero":
                out.append("  · exact mod_%d_0 n hn hp" % p)
            elif child[0] == "one":
                out.append("  · exact absurd hp h")
            else:
                _, W, rho = child
                if W == p:
                    out.append("  · exact mod_%d_%d n hn hp" % (W, rho))
                    continue
                drop = ["h"] + [x for x in need if gcd(W // gcd(W, p), SMALL[x]) == 1]
                out.append("  · exact mod_%d_%d n hn (by clear %s; omega)" % (W, rho, " ".join(drop)))
        out.append("")
        calls.append((p, need))
        prev *= q
        if p != 9:
            before.append("h%d" % p)
    # the Chinese remainder step
    mods = [BASE] + list(order)
    hs = ["h60"] + ["h%d" % p for p in order]
    lcm_expr = "60"
    proof = "dvd_pred_of_mod_eq_one n 60 h60"
    for p in order:
        lcm_expr = "Nat.lcm (%s) %d" % (lcm_expr, p) if " " in lcm_expr else "Nat.lcm %s %d" % (lcm_expr, p)
        proof = "Nat.lcm_dvd (%s)\n      (dvd_pred_of_mod_eq_one n %d h%d)" % (proof, p, p)
    out.append("/-- The Chinese remainder theorem for the class of `1`. -/")
    out.append("theorem mod_%d_eq_one (n : Nat) (hn : 2 ≤ n) %s :" % (
        M, " ".join("(%s : n %% %d = 1)" % (h, m) for h, m in zip(hs, mods))))
    out.append("    n %% %d = 1 := by" % M)
    out.append("  have hd : %s ∣ n - 1 :=" % lcm_expr)
    out.append("    " + proof)
    out.append("  exact mod_eq_one_of_dvd_pred n %d hn (by decide) hd" % M)
    out.append("")
    out.append("/-- Every `n ≥ 2` with `n ≢ 1 (mod %d)` is solvable. -/" % M)
    out.append("theorem not_mod_%d_1 (n : Nat) (hn : 2 ≤ n) (h : n %% %d ≠ 1) : Solvable n := by" % (M, M))
    out.append("  by_cases h60 : n % 60 = 1")
    out.append("  · obtain ⟨h4, h3, h5⟩ := mod_60_parts n h60")
    tail = []
    indent = "    "
    for p, need in calls:
        out.append("%sby_cases h%d : n %% %d = 1" % (indent, p, p))
        tail.append("%s· exact solvable_of_mod_%d_ne_one n hn %s" % (
            indent, p, " ".join(need + ["h%d" % p])))
        indent += "  "
        out[-1] = out[-1] if len(tail) == 1 else out[-1]
        out[-1] = out[-1].replace(indent[:-2] + "by_cases", indent[:-4] + "· by_cases") if len(tail) > 1 else out[-1]
    out.append("%s· exact absurd (mod_%d_eq_one n hn %s) h" % (indent[:-2], M, " ".join(hs)))
    out.extend(reversed(tail))
    out.append("  · exact not_mod_60_1 n hn h60")
    out.append("")
    out.append("end FiveOverN")
    return "\n".join(out) + "\n"


def main():
    dry = "--dry" in sys.argv
    table = family_table()
    by_mod = {}
    for (W, rho) in table:
        by_mod.setdefault(W, set()).add(rho)
    by_mod = dict(sorted(by_mod.items()))
    best = None
    for order in itertools.permutations([7, 13, 17, 9]):
        inner, used = build(order, by_mod)
        size = len(inner) + len(used)
        if best is None or size < best[0]:
            best = (size, order, inner, used)
    size, order, inner, used = best
    print("valid family classes meeting 1 mod 60:", len(table))
    print("order of the splits:", order)
    print("family classes used:", len(used), " inner nodes:", len(inner))
    print("largest modulus used:", max(W for W, _ in used))
    tags = {}
    for key in used:
        tags[table[key][3]] = tags.get(table[key][3], 0) + 1
    print("by family:", sorted(tags.items()))
    if dry:
        return
    fam = [HEADER_FAMILIES]
    for (W, rho) in sorted(used):
        _, typ, P, tag = table[(W, rho)]
        fam.append(lean_family(W, rho, typ, P))
        fam.append("")
    fam.append("end FiveOverN")
    # the table in the order of the proof: for each p, the residues of n modulo p
    tex = lambda p: lean_poly(p).replace(" * (k * k)", "k^2").replace(" * k", "k").replace("(k * k)", "k^2")
    rows = ["# The family classes used in `lean/FiveOverN/Families.lean`", "",
            "Generated by `python3 code/gen_cover.py`. In each row $n = Wk + \\rho$ with $k \\ge 0$.", ""]
    prev = BASE
    for p in order:
        rows += ["**Residues modulo %d.**" % p, "",
                 "| $n \\bmod %d$ | $W$ | $\\rho$ | type | $c_1$ | $c_2$ | $q$ | $t$ | $s$ |" % p,
                 "|---|---|---|---|---|---|---|---|---|"]
        for a, child in inner[(prev, 1)][1]:
            if child[0] != "leaf":
                continue
            _, W, rho = child
            _, typ, P, tag = table[(W, rho)]
            rows.append("| %d | %d | %d | %s | $%s$ | $%s$ | $%s$ | %s | $%s$ |" % (
                a, W, rho, "one" if typ == 1 else "two", tex(P["c1"]), tex(P["c2"]), tex(P["q"]),
                "$%s$" % tex(P["t"]) if typ == 1 else "", tex(P["s"])))
        rows.append("")
        prev *= 3 if p == 9 else p
    with open("lean/FiveOverN/Families.lean", "w") as f:
        f.write("\n".join(fam) + "\n")
    with open("lean/FiveOverN/Cover.lean", "w") as f:
        f.write(lean_cover(order, inner))
    with open("notes/cover-table.md", "w") as f:
        f.write("\n".join(rows) + "\n")
    print("written: lean/FiveOverN/Families.lean, lean/FiveOverN/Cover.lean, notes/cover-table.md")


if __name__ == "__main__":
    main()
