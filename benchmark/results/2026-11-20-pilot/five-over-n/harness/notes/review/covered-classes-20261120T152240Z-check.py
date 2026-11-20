"""Referee's own check of `covered-classes` (scratch; reads only, writes nothing).

Usage: python3 -I covered-classes-20261120T152240Z-check.py <blueprint/covered-classes.md> <lean/FiveOverN>

1. Parses the 31 pairs of the statement and the 31 rows of the table in the proof (from the Markdown).
2. Parses the witnesses of the 31 Lean theorems (Results.lean, Classes.lean).
3. Checks: pairs == table rows == Lean theorem names; table polynomials == Lean polynomials;
   n-column == M*q + r; 2 <= r < M when r != 0; all coefficients >= 0, constant terms > 0 (r != 0);
   the identity 5xyz = n(yz+xz+xy) coefficient by coefficient (own polynomial arithmetic with dicts);
   and numerically for q (or k) in a range, with fractions: 5/n == 1/x + 1/y + 1/z.
4. Refutation attempt: for every n in 2..N in one of the 31 classes, an independent brute-force search for
   x <= y <= z with 5/n = 1/x + 1/y + 1/z (does not use the table).
"""
import re
import sys
from fractions import Fraction
from math import gcd

md_path, lean_dir = sys.argv[1], sys.argv[2]
md = open(md_path, encoding="utf-8").read()


# ---------- polynomials as {degree: coeff} ----------
def padd(a, b):
    r = dict(a)
    for d, c in b.items():
        r[d] = r.get(d, 0) + c
    return {d: c for d, c in r.items() if c != 0}


def pmul(a, b):
    r = {}
    for d1, c1 in a.items():
        for d2, c2 in b.items():
            r[d1 + d2] = r.get(d1 + d2, 0) + c1 * c2
    return {d: c for d, c in r.items() if c != 0}


def pscale(k, a):
    return {d: k * c for d, c in a.items() if k * c != 0}


def peval(a, v):
    return sum(c * v ** d for d, c in a.items())


def parse_tex(s, var):
    """'10q^2 + 9q + 2' -> {2:10, 1:9, 0:2}; 'k' -> {1:1}."""
    s = s.strip().strip("$").replace(" ", "")
    assert "-" not in s, s
    p = {}
    for t in s.split("+"):
        m = re.fullmatch(r"(\d*)(?:(%s)(?:\^(\d+))?)?" % var, t)
        assert m and t, (s, t)
        c = int(m.group(1)) if m.group(1) else 1
        d = 0 if not m.group(2) else (int(m.group(3)) if m.group(3) else 1)
        assert d not in p, s
        p[d] = c
    return p


def parse_lean(s, var):
    """'2 + 9 * q + 10 * (q * q)' -> {0:2, 1:9, 2:10}; '2 * k' -> {1:2}."""
    s = s.strip().rstrip(",").replace(" ", "")
    assert "-" not in s and "/" not in s and "%" not in s, s
    p = {}
    # split on + at top level (parentheses contain only products of the variable)
    for t in s.split("+"):
        m = re.fullmatch(r"(\d+)(?:\*(?:\(?((?:%s\*)*%s)\)?))?" % (var, var), t)
        assert m, (s, t)
        c = int(m.group(1))
        d = 0 if not m.group(2) else m.group(2).count(var)
        assert d not in p, s
        p[d] = c
    return p


# ---------- 1. statement pairs and table ----------
head = md.split("## Proof")[0]
pairs = [(int(a), int(b)) for a, b in re.findall(r"\$\((\d+),\s*(\d+)\)\$", head)]
assert len(pairs) == 31 and len(set(pairs)) == 31, len(pairs)

table = {}
order = []
for line in md.splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 6 and re.fullmatch(r"\d+", cells[0]) and re.fullmatch(r"\d+", cells[1]):
        M, r = int(cells[0]), int(cells[1])
        var = "k" if r == 0 else "q"
        n, x, y, z = (parse_tex(c, var) for c in cells[2:])
        assert (M, r) not in table
        table[(M, r)] = (n, x, y, z)
        order.append((M, r))
assert len(table) == 31
assert order == pairs, "table rows are not the pairs of the statement, in order"

# ---------- 2. Lean theorems ----------
lean = {}
for fn in ("Results.lean", "Classes.lean"):
    src = open(lean_dir + "/" + fn, encoding="utf-8").read()
    for bad in ("sorry", "native_decide", "axiom", "unsafe", "implemented_by", "set_option", "macro",
                "notation", "instance", "local ", "open ", "attribute"):
        assert bad not in src, (fn, bad)
    found = 0
    for m in re.finditer(
        r"theorem mod_(\d+)_(\d+) \(n : Nat\) \(hn : 2 ≤ n\) \(h : n % (\d+) = (\d+)\) : Solvable n := by\n"
        r"  obtain ⟨(\w), rfl⟩ : ∃ \w, n = ([^:]*?) := ⟨([^,]*), by omega⟩\n"
        r"  exact ⟨([^⟩]*?)by omega, by omega, by omega, by grind⟩\n",
        src,
    ):
        found += 1
        M, r, M2, r2, var, nexpr, wit, body = m.groups()
        M, r, M2, r2 = int(M), int(r), int(M2), int(r2)
        assert (M, r) == (M2, r2), "name and hypothesis disagree: %s" % m.group(0)
        parts = [p for p in body.replace("\n", " ").split(",") if p.strip()]
        assert len(parts) == 3, parts
        x, y, z = (parse_lean(p, var) for p in parts)
        n = parse_lean(nexpr, var)
        assert (M, r) not in lean
        lean[(M, r)] = (var, n, x, y, z)
    # every declaration of the file is one of the theorems parsed above
    decls = re.findall(r"^\s*(?:private |protected )?(?:theorem|lemma|def|abbrev|example|opaque|structure|inductive|class)\b",
                       src, flags=re.M)
    assert len(decls) == found, (fn, len(decls), found)
assert len(lean) == 31, len(lean)
assert set(lean) == set(pairs), set(lean) ^ set(pairs)

# ---------- 3. checks row by row ----------
for (M, r) in pairs:
    n, x, y, z = table[(M, r)]
    var, ln, lx, ly, lz = lean[(M, r)]
    assert (n, x, y, z) == (ln, lx, ly, lz), ("table != Lean", M, r)
    assert 0 <= r < M
    if r == 0:
        assert var == "k" and n == {1: M}
        for p in (x, y, z):
            assert list(p) == [1] and p[1] >= 1, p
        rng = range(1, 400)   # k >= 1
    else:
        assert var == "q" and 2 <= r < M and n == {1: M, 0: r}, (M, r, n)
        for p in (x, y, z):
            assert all(c >= 0 for c in p.values()) and p.get(0, 0) > 0, p
        rng = range(0, 400)   # q >= 0
    lhs = pscale(5, pmul(pmul(x, y), z))
    rhs = pmul(n, padd(padd(pmul(y, z), pmul(x, z)), pmul(x, y)))
    assert lhs == rhs, ("identity fails", M, r)
    for v in rng:
        nv, xv, yv, zv = (peval(p, v) for p in (n, x, y, z))
        assert nv >= 2 and nv % M == r and xv > 0 and yv > 0 and zv > 0
        assert Fraction(5, nv) == Fraction(1, xv) + Fraction(1, yv) + Fraction(1, zv), (M, r, v)
        assert 5 * xv * yv * zv == nv * (yv * zv + xv * zv + xv * yv)
print("31 pairs == 31 table rows == 31 Lean theorems; witnesses equal; identities hold exactly")

# every n >= 2 of the class is reached: n = M*k (k>=1) or n = M*q + r (q >= 0, since 2 <= r < M)
for (M, r) in pairs:
    for n in range(2, 5000):
        if n % M == r:
            if r == 0:
                assert n // M >= 1 and M * (n // M) == n
            else:
                q = (n - r) // M
                assert n >= r and q >= 0 and M * q + r == n


# ---------- 4. independent brute force (refutation attempt) ----------
def solvable(n):
    # 1/x + 1/y + 1/z = 5/n, x <= y <= z:  n/5 < x <= 3n/5
    for x in range(n // 5 + 1, 3 * n // 5 + 1):
        # remaining a/b = 5/n - 1/x
        a, b = 5 * x - n, n * x
        if a <= 0:
            continue
        g = gcd(a, b)
        a, b = a // g, b // g
        # 1/y + 1/z = a/b, x <= y <= z:  b/a < y <= 2b/a
        for y in range(max(x, b // a + 1), 2 * b // a + 1):
            num, den = a * y - b, b * y
            if num > 0 and den % num == 0:
                return (x, y, den // num)
    return None


N = 700
bad = []
cnt = 0
for n in range(2, N + 1):
    if any(n % M == r for (M, r) in pairs):
        cnt += 1
        s = solvable(n)
        if s is None:
            bad.append(n)
        else:
            x, y, z = s
            assert 5 * x * y * z == n * (y * z + x * z + x * y)
print("brute force: %d integers n in 2..%d lie in one of the 31 classes; without a solution: %s" % (cnt, N, bad))
