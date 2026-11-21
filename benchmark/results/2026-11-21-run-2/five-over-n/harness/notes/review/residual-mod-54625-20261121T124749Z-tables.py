"""Referee scratch (residual-mod-54625, 20261121T124749Z).

Reads the review packet (the text of `mh packet residual-mod-54625`) on stdin and
re-checks every table and every identity of the proof from that text alone.
Nothing is imported from the project.
"""
import re
import sys
from math import gcd
from fractions import Fraction

text = sys.stdin.read()

# ------------------------------------------------------------------ pieces of the packet
i_stmt = text.index("## The statement under review")
i_proof = text.index("## Its proof")
i_lean = text.index("## What Lean checked")
i_use = text.index("## What it may use")
stmt = text[i_stmt:i_proof]
proof = text[i_proof:i_lean]
lean = text[i_lean:i_use]
use = text[i_use:]

# ------------------------------------------------------------------ the 35 numbers, three times
g0 = stmt.index("\\begin{gathered}")
g1 = stmt.index("\\end{gathered}")
STMT35 = [int(x) for x in re.findall(r"\d+", stmt[g0:g1])]
LEAN35 = [int(x) for x in re.findall(r"n % 54625 ≠ (\d+)", lean)]
print("statement: %d numbers, %d distinct" % (len(STMT35), len(set(STMT35))))
print("lean     : %d numbers, %d distinct" % (len(LEAN35), len(set(LEAN35))))
assert len(STMT35) == 35 == len(set(STMT35))
assert len(LEAN35) == 35 == len(set(LEAN35))
assert STMT35 == LEAN35, "Lean literals differ from the statement's numbers"
assert STMT35 == sorted(STMT35)
assert all(0 <= x < 54625 for x in STMT35)
assert all(x % 5 == 1 for x in STMT35)
assert "n % 278460 = 1" in lean and "2 ≤ n" in lean
assert 278460 == 2 ** 2 * 3 ** 2 * 5 * 7 * 13 * 17
assert 54625 == 19 * 23 * 125 and 437 == 19 * 23
assert 278460 * 437 * 25 == 3042175500
L = 278460 * 54625 // gcd(278460, 54625)
assert L == 3042175500 and gcd(278460, 54625) == 5
print("constants of the statement: ok; lcm(278460, 54625) =", L)

# ------------------------------------------------------------------ the ten residues modulo 437
m = re.search(r"is not one of\s+the ten numbers\s+\$\$([^$]*)\$\$", use)
TEN_DEP = [int(x) for x in re.findall(r"\d+", m.group(1))]
assert len(TEN_DEP) == 10
m = re.search(r"is not one of the ten\s+numbers \$([^$]*)\$", proof)
TEN_PROOF = [int(x) for x in re.findall(r"\d+", m.group(1))]
assert TEN_PROOF == TEN_DEP, (TEN_PROOF, TEN_DEP)
print("ten residues mod 437 (as in residual-mod-437):", TEN_DEP)


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


lines = proof.splitlines()
l437 = next(l for l in lines if l.startswith("| $n \\bmod 437$ |"))
la = next(l for l in lines if l.startswith("| $a = n \\bmod 23$ |"))
lb = next(l for l in lines if l.startswith("| $b = n \\bmod 19$ |"))
R437 = [int(x) for x in cells(l437)[1:]]
A = [int(x) for x in cells(la)[1:]]
B = [int(x) for x in cells(lb)[1:]]
assert sorted(R437) == sorted(TEN_DEP) and len(R437) == 10
for x, a, b in zip(R437, A, B):
    assert x % 23 == a and x % 19 == b and 0 <= x < 437, (x, a, b)
PAIR_OF = {x: (a, b) for x, a, b in zip(R437, A, B)}
RES_OF = {v: k for k, v in PAIR_OF.items()}
assert len(RES_OF) == 10
m = re.search(r"is one of the ten pairs \$([^$]*)\$", proof)
PAIRS_TEXT = [(int(a), int(b)) for a, b in re.findall(r"\((\d+),\s*(\d+)\)", m.group(1))]
assert sorted(PAIRS_TEXT) == sorted(RES_OF), (PAIRS_TEXT, sorted(RES_OF))
assert 116 == 5 * 23 + 1 == 6 * 19 + 2 and 305 == 13 * 23 + 6 == 16 * 19 + 1
print("step 1 table: ok;", PAIR_OF)

# ------------------------------------------------------------------ Table 1
i1 = proof.index("**Table 1")
i2 = proof.index("**Table 2")
i3 = proof.index("**Table 3")


def poly(s):
    """'$345k^2 + 490k + 174$' -> [174, 490, 345] (coefficients, lowest first)."""
    s = s.strip().strip("$").replace(" ", "")
    assert re.fullmatch(r"[0-9k^+]+", s), s
    co = {}
    for term in s.split("+"):
        mm = re.fullmatch(r"(\d*)k(?:\^(\d+))?", term)
        if mm:
            c = int(mm.group(1)) if mm.group(1) else 1
            e = int(mm.group(2)) if mm.group(2) else 1
        else:
            assert re.fullmatch(r"\d+", term), term
            c, e = int(term), 0
        assert e not in co
        co[e] = c
    return [co.get(e, 0) for e in range(max(co) + 1)]


def padd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def norm(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def pev(p, k):
    return sum(c * k ** i for i, c in enumerate(p))


def fact(s):
    s = s.strip().strip("$")
    out = {}
    for part in s.split("\\cdot"):
        part = part.strip()
        mm = re.fullmatch(r"(\d+)(?:\^(\d+))?", part)
        assert mm, part
        p = int(mm.group(1))
        assert p not in out
        out[p] = int(mm.group(2)) if mm.group(2) else 1
    return out


ROWS = {}
for l in proof[i1:i2].splitlines():
    c = cells(l)
    if len(c) == 9 and re.fullmatch(r"\d+", c[0]):
        idx = int(c[0])
        W = int(c[1])
        f = fact(c[2])
        rho = int(c[3])
        ROWS[idx] = dict(W=W, f=f, rho=rho, c1=poly(c[4]), c2=poly(c[5]), q=poly(c[6]),
                         t=poly(c[7]), s=poly(c[8]))
assert sorted(ROWS) == list(range(1, 25)), sorted(ROWS)

CAP = {2: 2, 3: 2, 5: 3, 7: 1, 13: 1, 17: 1, 19: 1, 23: 1}
for idx, r in sorted(ROWS.items()):
    W, rho, f = r["W"], r["rho"], r["f"]
    prod = 1
    for p, e in f.items():
        assert p in CAP and 1 <= e <= CAP[p], (idx, p, e)
        prod *= p ** e
    assert prod == W, (idx, prod, W)
    assert 0 <= rho < W, idx
    g = gcd(W, 4 * 9 * 7 * 13 * 17)
    g5, g23, g19 = gcd(W, 125), gcd(W, 23), gcd(W, 19)
    assert g * g5 * g23 * g19 == W, idx
    four = [g, g5, g23, g19]
    assert all(gcd(four[i], four[j]) == 1 for i in range(4) for j in range(i)), idx
    assert 278460 % g == 0 and 125 % g5 == 0
    assert L % W == 0, idx
    assert rho % g == 1 % g, idx
    r.update(g=g, g5=g5, g23=g23, g19=g19)
    # coefficients non-negative, constant terms of c1, c2, q, s positive
    for name in ("c1", "c2", "q", "t", "s"):
        assert all(c >= 0 for c in r[name]), (idx, name)
    for name in ("c1", "c2", "q", "s"):
        assert r[name][0] > 0, (idx, name)
    # the two identities, as polynomials in k, with n = W k + rho
    n = [rho, W]
    lhs1 = norm(pmul(r["c1"], r["t"]))
    rhs1 = norm(padd(r["c2"], r["s"]))
    assert lhs1 == rhs1, (idx, "c1 t = c2 + s", lhs1, rhs1)
    lhs2 = norm(padd(pmul(n, r["t"]), [1]))
    rhs2 = norm(pmul([5], pmul(r["c2"], pmul(r["q"], r["s"]))))
    assert lhs2 == rhs2, (idx, "n t + 1 = 5 c2 q s", lhs2, rhs2)
    # independent of type-one: an explicit solution for many k
    for k in list(range(0, 60)) + [10 ** 6 + 7, 10 ** 12 + 39]:
        nn = W * k + rho
        c1, c2, q, t, s = (pev(r[x], k) for x in ("c1", "c2", "q", "t", "s"))
        assert c1 > 0 and c2 > 0 and q > 0 and s > 0 and t >= 0
        assert c1 * t == c2 + s and nn * t + 1 == 5 * c2 * q * s
        if nn >= 1:
            x, y, z = c1 * q * s, c1 * q * c2, nn * c2 * q * s
            assert Fraction(1, x) + Fraction(1, y) + Fraction(1, z) == Fraction(5, nn), (idx, k)
            assert 5 * x * y * z == nn * (y * z + x * z + x * y)
print("Table 1: 24 rows; factorisations, 0 <= rho < W, W = g*g5*g23*g19 pairwise coprime,")
print("         rho = 1 (mod g), sign conditions, both identities: ok")

# the three worked examples
r = ROWS[1]
assert (r["W"], r["rho"], r["g"], r["g5"], r["g23"], r["g19"]) == (25, 11, 1, 25, 1, 1)
assert norm(pmul(r["c1"], r["t"])) == [9, 9] and norm(padd(pmul([11, 25], r["t"]), [1])) == [100, 225]
r = ROWS[21]
assert (r["W"], r["rho"], r["g"], r["g5"], r["g23"], r["g19"]) == (3325, 3221, 7, 25, 1, 19)
assert 3221 == 460 * 7 + 1 == 128 * 25 + 21 == 169 * 19 + 10
assert norm(padd(pmul([3221, 3325], r["t"]), [1])) == [3604300, 3720675]
assert 3325 * 1119 == 3720675 and 3325 * 1084 == 3604300 and 5 * 35 * 19 == 3325
r = ROWS[13]
assert (r["W"], r["rho"], r["g"], r["g5"], r["g23"], r["g19"]) == (36225, 20476, 63, 25, 23, 1)
assert 20476 == 325 * 63 + 1 == 819 * 25 + 1 == 890 * 23 + 6
assert norm(pmul(r["c1"], r["t"])) == [13270, 43850, 36225]
assert norm(padd(pmul([20476, 36225], r["t"]), [1])) == [54343305, 275715670, 466041870, 262450125]
print("worked examples (rows 1, 21, 13): arithmetic ok")

# ------------------------------------------------------------------ Table 3
T3 = []
for l in proof[i3:].splitlines():
    c = cells(l)
    mm = re.fullmatch(r"\$\((\d+),\s*(\d+)\)\$", c[0]) if len(c) == 4 else None
    if mm:
        T3.append(((int(mm.group(1)), int(mm.group(2))), int(c[1]), int(c[2]), int(c[3])))
assert len(T3) == 35, len(T3)
OPEN3 = set()
for (a, b), res, r, R in T3:
    assert (a, b) in RES_OF and RES_OF[(a, b)] == res, ((a, b), res)
    assert 0 <= R < 54625 and R % 437 == res and R % 125 == r, (a, b, r, R)
    assert R % 23 == a and R % 19 == b
    assert r % 5 == 1 and 0 <= r < 125
    OPEN3.add((a, b, r))
assert len(OPEN3) == 35
assert sorted(R for *_, R in T3) == STMT35, "Table 3 residues differ from the statement"
print("Table 3: 35 triples, R = residue mod 437 and r mod 125, set of R = the statement's 35: ok")

# ------------------------------------------------------------------ Table 2
T2 = {}
header = None
for l in proof[i2:i3].splitlines():
    c = cells(l)
    if len(c) == 11 and c[0] == "$r$":
        header = [tuple(int(x) for x in re.fullmatch(r"\$\((\d+),(\d+)\)\$", h).groups()) for h in c[1:]]
    elif len(c) == 11 and re.fullmatch(r"\d+", c[0]):
        r = int(c[0])
        for pair, e in zip(header, c[1:]):
            assert (pair[0], pair[1], r) not in T2
            T2[(pair[0], pair[1], r)] = None if e == "**open**" else int(e)
assert header is not None and sorted(header) == sorted(RES_OF), header
RS = sorted({r for (_, _, r) in T2})
assert RS == list(range(1, 125, 5)) and len(RS) == 25
assert len(T2) == 250
OPEN2 = {k for k, v in T2.items() if v is None}
assert OPEN2 == OPEN3, (OPEN2 ^ OPEN3)
print("Table 2: 25 lines x 10 columns, open exactly at the 35 triples of Table 3: ok")

used = {}
for (a, b, r), idx in sorted(T2.items()):
    if idx is None:
        continue
    assert idx in ROWS
    row = ROWS[idx]
    W, rho = row["W"], row["rho"]
    assert rho % row["g5"] == r % row["g5"], (a, b, r, idx)
    if W % 23 == 0:
        assert rho % 23 == a, (a, b, r, idx)
    if W % 19 == 0:
        assert rho % 19 == b, (a, b, r, idx)
    used.setdefault(idx, []).append((a, b, r))
print("Table 2 entries: 215 entries, each row's congruences hold for its (a, b, r): ok")
print("rows used:", sorted(used), "| rows never used:", sorted(set(ROWS) - set(used)))

# ------------------------------------------------------------------ the whole argument once more, by brute CRT
# every class N modulo L = lcm(278460, 54625) with N = 1 (mod 278460):
ok437 = okrow = excluded = 0
for N in range(1, L, 278460):
    R = N % 54625
    if R in STMT35:
        excluded += 1
        continue
    if N % 437 not in TEN_DEP:
        ok437 += 1
        continue
    a, b, r = N % 23, N % 19, N % 125
    idx = T2[(a, b, r)]
    assert idx is not None, (N, a, b, r)
    row = ROWS[idx]
    assert N % row["W"] == row["rho"], (N, idx)
    okrow += 1
assert ok437 + okrow + excluded == L // 278460 == 10925
print("classes modulo %d with N = 1 (mod 278460): %d" % (L, L // 278460))
print("   excluded by the statement: %d; by residual-mod-437: %d; by a row of Table 1: %d"
      % (excluded, ok437, okrow))
assert excluded == 35 and okrow == 215 and ok437 == 10925 - 250

# sanity of the tables in the other direction: the 35 excluded classes are served by no row
# (not needed for the statement, but a wrong table would show here)
hit = [(R, idx) for R in STMT35 for idx, row in ROWS.items()
       for N in [next(x for x in range(1, L, 278460) if x % 54625 == R)]
       if N % row["W"] == row["rho"]]
print("excluded classes that some row of Table 1 would serve anyway:", hit)
print("ALL CHECKS PASSED")
