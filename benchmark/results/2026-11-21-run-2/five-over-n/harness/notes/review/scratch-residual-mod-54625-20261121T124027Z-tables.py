"""Referee scratch for residual-mod-54625 (review 20261121T124027Z).

Reads the statement text (blueprint/residual-mod-54625.md) and re-derives every check of the proof
with its own code: no project code is imported.  Prints what it found; exits non-zero on a failure.
"""
import re
import sys
from fractions import Fraction
from math import gcd

PATH = sys.argv[1]
text = open(PATH, encoding="utf-8").read()
fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)
        print("FAIL:", msg)


# ---------------------------------------------------------------- the 35 numbers of the statement
head = text.split("## Proof")[0]
gathered = re.search(r"\\begin\{gathered\}(.*?)\\end\{gathered\}", head, re.S).group(1)
stated = [int(x) for x in re.findall(r"\d+", gathered)]
print("statement: %d numbers, %d distinct" % (len(stated), len(set(stated))))
check(len(stated) == 35 and len(set(stated)) == 35, "statement does not list 35 distinct numbers")
check(stated == sorted(stated), "statement list not sorted (harmless)")
check(all(0 <= x < 54625 for x in stated), "a stated number is not a residue mod 54625")
check(all(x % 5 == 1 for x in stated), "a stated number is not 1 mod 5")

check(54625 == 19 * 23 * 125, "54625 factorisation")
check(278460 == 4 * 9 * 5 * 7 * 13 * 17, "278460 factorisation")
check(278460 * 437 * 25 == 3042175500, "3042175500 product")
check(gcd(278460, 437) == 1 and gcd(278460, 54625) == 5, "gcds of the moduli")
L = 278460 * 437 * 25  # lcm(278460, 54625)
check(L == 278460 * 54625 // 5, "lcm")

# ---------------------------------------------------------------- tables
proof = text.split("## Proof")[1]


def table_after(marker):
    part = proof.split(marker)[1]
    rows = []
    started = False
    for line in part.splitlines():
        if line.startswith("|"):
            started = True
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
        elif started:
            break
    return rows


def poly(s):
    """'$345k^2 + 490k + 174$' -> [174, 490, 345] (coefficients, constant first)."""
    s = s.strip().strip("$").replace(" ", "")
    co = {}
    for term in s.split("+"):
        m = re.fullmatch(r"(\d*)k(?:\^(\d+))?", term)
        if m:
            c = int(m.group(1)) if m.group(1) else 1
            e = int(m.group(2)) if m.group(2) else 1
        else:
            if not re.fullmatch(r"\d+", term):
                raise ValueError("cannot read polynomial term %r in %r" % (term, s))
            c, e = int(term), 0
        if e in co:
            raise ValueError("repeated power in %r" % s)
        co[e] = c
    return [co.get(i, 0) for i in range(max(co) + 1)]


def padd(p, q):
    n = max(len(p), len(q))
    r = [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def pev(p, k):
    return sum(c * k ** i for i, c in enumerate(p))


def factorisation(s):
    """'$2^2 \\cdot 3 \\cdot 5^3$' -> {2: 2, 3: 1, 5: 3}."""
    s = s.strip().strip("$")
    out = {}
    for f in s.split("\\cdot"):
        f = f.strip()
        m = re.fullmatch(r"(\d+)(?:\^(\d+))?", f)
        if not m:
            raise ValueError("cannot read factor %r" % f)
        p = int(m.group(1))
        if p in out:
            raise ValueError("repeated prime")
        out[p] = int(m.group(2)) if m.group(2) else 1
    return out


# ---- Step 1 table
t0 = table_after("**Step 1: the residue modulo 437.**")
m437 = [int(x) for x in t0[0][1:]]
avals = [int(x) for x in t0[2][1:]]
bvals = [int(x) for x in t0[3][1:]]
TEN = [1, 29, 96, 116, 144, 162, 211, 254, 277, 305]
check(sorted(m437) == TEN, "Step 1 table does not list the ten residues of residual-mod-437")
for m, a, b in zip(m437, avals, bvals):
    check(m % 23 == a and m % 19 == b, "Step 1 table: %d is not (%d, %d)" % (m, a, b))
pair_of = {m: (a, b) for m, a, b in zip(m437, avals, bvals)}
res_of = {v: k for k, v in pair_of.items()}
check(len(res_of) == 10, "pairs not distinct")
pairs_in_text = [(1, 1), (1, 2), (1, 7), (1, 10), (1, 11), (4, 1), (4, 2), (6, 1), (6, 10), (6, 11)]
check(sorted(res_of) == sorted(pairs_in_text), "ten pairs of Step 1")
print("Step 1 table: ten residues mod 437 <-> ten pairs (a, b): ok" if not fails else "Step 1: see FAIL")

# ---- Table 1
t1 = table_after("**Table 1: the rows.**")
check(t1[0][0] == "row", "Table 1 header")
rows = {}
for cells in t1[2:]:
    i = int(cells[0])
    W = int(cells[1])
    fac = factorisation(cells[2])
    rho = int(cells[3])
    c1, c2, q, t, s = (poly(c) for c in cells[4:9])
    rows[i] = dict(W=W, fac=fac, rho=rho, c1=c1, c2=c2, q=q, t=t, s=s)
check(sorted(rows) == list(range(1, 25)), "Table 1 does not have rows 1..24")
ALLOWED = {2: 2, 3: 2, 5: 3, 7: 1, 13: 1, 17: 1, 19: 1, 23: 1}
for i, R in sorted(rows.items()):
    W, rho = R["W"], R["rho"]
    prod = 1
    for p, e in R["fac"].items():
        prod *= p ** e
        check(p in ALLOWED and e <= ALLOWED[p], "row %d: prime power %d^%d not allowed" % (i, p, e))
    check(prod == W, "row %d: factorisation is not W" % i)
    check(0 <= rho < W, "row %d: rho out of range" % i)
    g = gcd(W, 4 * 9 * 7 * 13 * 17)
    g5 = gcd(W, 125)
    g23 = gcd(W, 23)
    g19 = gcd(W, 19)
    check(g * g5 * g23 * g19 == W, "row %d: W != g g5 g23 g19" % i)
    four = [g, g5, g23, g19]
    check(all(gcd(four[x], four[y]) == 1 for x in range(4) for y in range(x)), "row %d: not coprime" % i)
    check(278460 % g == 0, "row %d: g does not divide 278460" % i)
    R.update(g=g, g5=g5, g23=g23, g19=g19)
    # positivity
    for name in ("c1", "c2", "q", "t", "s"):
        check(all(c >= 0 for c in R[name]), "row %d: negative coefficient in %s" % (i, name))
    for name in ("c1", "c2", "q", "s"):
        check(R[name][0] > 0, "row %d: constant term of %s not positive" % (i, name))
    # identities as polynomials in k, n = W k + rho
    n = [rho, W]
    lhs1 = pmul(R["c1"], R["t"])
    rhs1 = padd(R["c2"], R["s"])
    check(lhs1 == rhs1, "row %d: c1 t != c2 + s" % i)
    lhs2 = padd(pmul(n, R["t"]), [1])
    rhs2 = pmul([5], pmul(R["c2"], pmul(R["q"], R["s"])))
    check(lhs2 == rhs2, "row %d: n t + 1 != 5 c2 q s" % i)
    # numbers: the solution 5/n = 1/(c1 c2 q) + 1/(s n c2 q) + 1/(s c1 q), and the Lean equation
    for k in list(range(0, 40)) + [10 ** 6 + 3, 10 ** 12 + 39]:
        nn = W * k + rho
        C1, C2, Q, T, S = (pev(R[x], k) for x in ("c1", "c2", "q", "t", "s"))
        x, y, z = C1 * C2 * Q, S * nn * C2 * Q, S * C1 * Q
        check(min(x, y, z) > 0, "row %d k=%d: non-positive denominator" % (i, k))
        check(Fraction(5, nn) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z),
              "row %d k=%d: not a solution" % (i, k))
        check(5 * x * y * z == nn * (y * z + x * z + x * y), "row %d k=%d: Lean equation" % (i, k))
print("Table 1: %d rows read" % len(rows))

# ---- Table 2
t2 = table_after("**Table 2: which row serves which class.**")
cols = []
for c in t2[0][1:]:
    m = re.fullmatch(r"\$\((\d+),\s*(\d+)\)\$", c)
    cols.append((int(m.group(1)), int(m.group(2))))
check(cols == pairs_in_text, "Table 2 columns are not the ten pairs")
table2 = {}
lines_r = []
for cells in t2[2:]:
    r = int(cells[0])
    lines_r.append(r)
    check(len(cells) == 11, "Table 2 line %d has %d cells" % (r, len(cells)))
    for (a, b), c in zip(cols, cells[1:]):
        table2[(a, b, r)] = None if c == "**open**" else int(c)
check(lines_r == list(range(1, 125, 5)), "Table 2 lines are not r = 1, 6, ..., 121")
check(len(table2) == 250, "Table 2 does not have 250 entries")
open2 = sorted(k for k, v in table2.items() if v is None)
print("Table 2: %d entries, %d open, %d with a row" % (len(table2), len(open2), 250 - len(open2)))
used_rows = set()
for (a, b, r), i in sorted(table2.items()):
    if i is None:
        continue
    check(i in rows, "Table 2 names a row %r that is not in Table 1" % i)
    R = rows[i]
    used_rows.add(i)
    check(R["rho"] % R["g"] == 1 % R["g"], "(%d,%d,%d) row %d: rho != 1 mod g" % (a, b, r, i))
    check(R["rho"] % R["g5"] == r % R["g5"], "(%d,%d,%d) row %d: rho != r mod g5" % (a, b, r, i))
    if R["W"] % 23 == 0:
        check(R["rho"] % 23 == a, "(%d,%d,%d) row %d: rho != a mod 23" % (a, b, r, i))
    if R["W"] % 19 == 0:
        check(R["rho"] % 19 == b, "(%d,%d,%d) row %d: rho != b mod 19" % (a, b, r, i))
print("rows of Table 1 used by Table 2:", sorted(used_rows), "; unused:", sorted(set(rows) - used_rows))

# ---- Table 3
t3 = table_after("**Table 3: the open classes.**")
triples3 = []
R3 = []
for cells in t3[2:]:
    m = re.fullmatch(r"\$\((\d+),\s*(\d+)\)\$", cells[0])
    a, b = int(m.group(1)), int(m.group(2))
    m4, r, R = int(cells[1]), int(cells[2]), int(cells[3])
    check(res_of.get((a, b)) == m4, "Table 3: (%d,%d) is not %d mod 437" % (a, b, m4))
    check(0 <= R < 54625 and R % 437 == m4 and R % 125 == r, "Table 3: R=%d is wrong" % R)
    check(R % 23 == a and R % 19 == b, "Table 3: R=%d residues mod 23, 19" % R)
    triples3.append((a, b, r))
    R3.append(R)
check(len(triples3) == 35 and len(set(triples3)) == 35, "Table 3 does not have 35 distinct triples")
check(sorted(triples3) == open2, "the open entries of Table 2 are not the triples of Table 3")
check(sorted(R3) == sorted(stated), "the numbers R of Table 3 are not the 35 numbers of the statement")
print("Table 3: %d triples; equal to open entries of Table 2: %s; R's equal the statement's list: %s"
      % (len(triples3), sorted(triples3) == open2, sorted(R3) == sorted(stated)))


# ---------------------------------------------------------------- direct check on the classes mod L
def crt(pairs):
    x, M = 0, 1
    for r, m in pairs:
        # x + M*j = r mod m
        g = gcd(M, m)
        assert (r - x) % g == 0
        j = ((r - x) // g * pow(M // g, -1, m // g)) % (m // g)
        x += M * j
        M = M // g * m
    return x, M


n_classes = n_excl = n_by437 = n_by_row = 0
for m4 in range(437):
    for r in range(1, 125, 5):
        n0, M = crt([(1, 278460), (m4, 437), (r, 125)])
        assert M == L
        n_classes += 1
        if n0 % 54625 in stated:
            n_excl += 1
            continue
        if m4 not in TEN:
            n_by437 += 1  # residual-mod-437 applies as stated
            continue
        a, b = n0 % 23, n0 % 19
        check((a, b) == pair_of[m4], "class %d: pair" % n0)
        i = table2.get((a, b, r))
        check(i is not None, "class n0=%d (m437=%d, r=%d) is not excluded and Table 2 says open" % (n0, m4, r))
        if i is None:
            continue
        R = rows[i]
        check(L % R["W"] == 0, "row %d: W does not divide 3042175500" % i)
        check(n0 % R["W"] == R["rho"], "class n0=%d: n0 mod W != rho for row %d" % (n0, i))
        n_by_row += 1
        for nn in (n0 if n0 >= 2 else n0 + L, n0 + L, n0 + 7 * L):
            k, rem = divmod(nn, R["W"])
            check(rem == R["rho"] and k >= 0, "n=%d row %d: not W k + rho" % (nn, i))
            C1, C2, Q, T, S = (pev(R[x], k) for x in ("c1", "c2", "q", "t", "s"))
            check(C1 * T == C2 + S and nn * T + 1 == 5 * C2 * Q * S, "n=%d row %d: identities" % (nn, i))
            x, y, z = C1 * C2 * Q, S * nn * C2 * Q, S * C1 * Q
            check(min(x, y, z) > 0 and 5 * x * y * z == nn * (y * z + x * z + x * y),
                  "n=%d row %d: not a solution" % (nn, i))
print("classes mod %d with n = 1 mod 278460: %d; excluded: %d; by residual-mod-437: %d; by a row: %d"
      % (L, n_classes, n_excl, n_by437, n_by_row))
check(n_classes == 10925 and n_excl == 35 and n_by437 == 427 * 25 and n_by_row == 215, "class counts")

# the excluded classes: each stated number R is 1 mod 5, so it meets exactly one class mod L
check(len({crt([(1, 278460), (R, 54625)])[0] for R in stated}) == 35, "excluded classes mod L")

print()
print("FAILURES: %d" % len(fails))
sys.exit(1 if fails else 0)
