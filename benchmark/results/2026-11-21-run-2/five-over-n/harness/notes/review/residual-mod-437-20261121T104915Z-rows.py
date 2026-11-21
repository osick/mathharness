#!/usr/bin/env python3
"""Referee scratch for residual-mod-437 (my own check, written from the packet).

Reads the two tables out of blueprint/residual-mod-437.md, and
  1. checks for every row the congruences that the proof claims (g | 278460, W, rho);
  2. checks the polynomial identities of type one / type two by exact polynomial arithmetic;
  3. checks the sign conditions on the coefficients (positivity for all k >= 0);
  4. walks through ALL 437 residues r modulo 437 and all a, b, following the case distinction of the
     proof, and checks that every r outside the ten numbers reaches a case;
  5. for many n = 1 mod 278460 (every residue class modulo 437 that is not excluded, several n each)
     builds x, y, z from the row and checks 5xyz = n(yz+xz+xy) in integers; the case a not in {1,4,6}
     is NOT built here (it is the dependency residual-mod-23), only counted;
  6. compares the rows with the families in lean/FiveOverN/Residual19.lean.
"""
import re
import sys
from math import gcd

BP = sys.argv[1]
LEAN = sys.argv[2]

TEN = [1, 29, 96, 116, 144, 162, 211, 254, 277, 305]
M0 = 278460


# ---------- polynomials in k as coefficient lists (lowest degree first) ----------
def padd(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def pev(p, k):
    return sum(c * k ** i for i, c in enumerate(p))


def parse_poly(s):
    """'190k^2 + 120k + 19' or '190 * (k * k) + 120 * k + 19' -> coefficient list."""
    s = s.strip().strip('$').replace(' ', '')
    s = s.replace('(k*k)', 'k^2').replace('*k', 'k')
    assert s, 'empty polynomial'
    coeffs = {}
    for term in s.split('+'):
        m = re.fullmatch(r'(\d*)k\^2', term)
        if m:
            d, c = 2, int(m.group(1) or 1)
        else:
            m = re.fullmatch(r'(\d*)k', term)
            if m:
                d, c = 1, int(m.group(1) or 1)
            else:
                m = re.fullmatch(r'(\d+)', term)
                assert m, 'cannot read term %r in %r' % (term, s)
                d, c = 0, int(m.group(1))
        assert d not in coeffs
        coeffs[d] = c
    return trim([coeffs.get(i, 0) for i in range(max(coeffs) + 1)])


# ---------- read the tables from the blueprint ----------
text = open(BP, encoding='utf-8').read()
proof = text.split('## Proof', 1)[1].split('## Notes', 1)[0]
t1 = proof.split('**Table 1**', 1)[1].split('**Table 2**', 1)[0]
t2 = proof.split('**Table 2**', 1)[1]


def rows_of(block):
    out = []
    for line in block.splitlines():
        if not line.startswith('|') or line.startswith('|---') or '$W$' in line:
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        out.append(cells)
    return out


rows = []  # dict(key, W, g, rho, type, c1, c2, q, t, s)
for cells in rows_of(t1):
    assert len(cells) == 10, cells
    b = int(cells[0])
    rows.append(dict(table=1, a=None, b=b, W=int(cells[1]), g=int(cells[2]), rho=int(cells[3]), type=cells[4],
                     c1=parse_poly(cells[5]), c2=parse_poly(cells[6]), q=parse_poly(cells[7]),
                     t=parse_poly(cells[8]) if cells[8] else None, s=parse_poly(cells[9])))
for cells in rows_of(t2):
    assert len(cells) == 10, cells
    a, b = [int(v) for v in cells[0].split(',')]
    rows.append(dict(table=2, a=a, b=b, W=int(cells[1]), g=int(cells[2]), rho=int(cells[3]), type=cells[4],
                     c1=parse_poly(cells[5]), c2=parse_poly(cells[6]), q=parse_poly(cells[7]),
                     t=parse_poly(cells[8]) if cells[8] else None, s=parse_poly(cells[9])))

print('rows read: table 1: %d, table 2: %d' % (sum(r['table'] == 1 for r in rows), sum(r['table'] == 2 for r in rows)))
assert sum(r['table'] == 1 for r in rows) == 13 and sum(r['table'] == 2 for r in rows) == 5

# ---------- 1. congruences ----------
assert M0 == 2 ** 2 * 3 ** 2 * 5 * 7 * 13 * 17 and gcd(M0, 437) == 1 and 437 == 19 * 23
gs = set()
for r in rows:
    g, W, rho, b = r['g'], r['W'], r['rho'], r['b']
    gs.add(g)
    assert M0 % g == 0, r
    assert gcd(g, 19) == 1 and gcd(g, 23) == 1
    assert 0 <= rho < W
    assert rho % g == 1 % g, r          # 1 % 1 = 0 for g = 1
    assert rho % 19 == b, r
    if r['table'] == 1:
        assert W == 19 * g, r
    else:
        assert W == 437 * g, r
        assert rho % 23 == r['a'], r
print('1. congruences of all rows hold; values of g:', sorted(gs))
assert sorted(gs) == [1, 5, 10, 20, 21, 35, 105]

# ---------- 2./3. identities and signs ----------
for r in rows:
    n = [r['rho'], r['W']]
    c1, c2, q, s, t = r['c1'], r['c2'], r['q'], r['s'], r['t']
    for name in ('c1', 'c2', 'q', 's'):
        p = r[name]
        assert all(c >= 0 for c in p) and p[0] > 0, (r, name)
    if r['type'] == 'one':
        assert t is not None and all(c >= 0 for c in t)
        assert pmul(c1, t) == padd(c2, s), r
        assert padd(pmul(n, t), [1]) == pmul([5], pmul(c2, pmul(q, s))), r
    elif r['type'] == 'two':
        assert t is None
        assert padd(pmul(n, s), padd(c1, c2)) == pmul([5], pmul(c1, pmul(c2, pmul(q, s)))), r
    else:
        raise AssertionError(r)
print('2. all %d polynomial identities hold exactly' % len(rows))
print('3. all coefficients >= 0, constant terms of c1, c2, q, s > 0')

# the three worked examples of the proof text
assert pmul([41, 190], [19, 120, 190]) == [779, 8530, 30590, 36100]
assert pmul([10], pmul([6, 19], [13, 101, 190])) == [780, 8530, 30590, 36100]
assert padd(pmul([2971, 4370], [7239, 10580]), [1]) == [21507070, 63067610, 46234600]
assert pmul([230], pmul([13, 19], [7193, 10580])) == [21507070, 63067610, 46234600]
print('   the worked examples of the proof text agree')

# ---------- the table of pairs ----------
pairs_claimed = {1: (1, 1), 116: (1, 2), 254: (1, 7), 162: (1, 10), 277: (1, 11), 96: (4, 1), 211: (4, 2),
                 305: (6, 1), 29: (6, 10), 144: (6, 11)}
assert sorted(pairs_claimed) == sorted(TEN)
for r, (a, b) in pairs_claimed.items():
    assert (r % 23, r % 19) == (a, b), r
star = set(pairs_claimed.values())
assert len(star) == 10
print('   the ten numbers have the ten pairs (*)')

# ---------- 4. the case distinction over all residues ----------
t1rows = {r['b']: r for r in rows if r['table'] == 1}
t2rows = {(r['a'], r['b']): r for r in rows if r['table'] == 2}
assert sorted(t1rows) == [3, 4, 5, 6, 8, 9, 12, 13, 14, 15, 16, 17, 18]
assert sorted(t2rows) == [(4, 7), (4, 10), (4, 11), (6, 2), (6, 7)]


def case_of(a, b):
    """The case of the proof for the pair (a, b), or None if the proof has no case."""
    if a not in (1, 4, 6):
        return ('dep', None)
    if b == 0:
        return ('19', None)
    if b in t1rows:
        return ('t1', t1rows[b])
    if (a, b) in t2rows:
        return ('t2', t2rows[(a, b)])
    return None


count = {}
for r in range(437):
    a, b = r % 23, r % 19
    c = case_of(a, b)
    if r in TEN:
        assert c is None, ('an excluded class has a case', r)   # not needed, only curiosity
        continue
    assert c is not None, ('no case for residue', r, a, b)
    count[c[0]] = count.get(c[0], 0) + 1
print('4. every residue mod 437 outside the ten has a case:', count, 'total', sum(count.values()))
assert sum(count.values()) == 427


# ---------- 5. explicit solutions ----------
def solvable_witness(n, x, y, z):
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


def crt(r1, m1, r2, m2):
    for j in range(m2):
        v = r1 + m1 * j
        if v % m2 == r2:
            return v
    raise AssertionError


built = 0
dep = 0
for r in range(437):
    if r in TEN:
        continue
    n0 = crt(1, M0, r, 437)
    for j in range(0, 40):
        n = n0 + j * M0 * 437
        if n < 2:
            continue
        assert n % M0 == 1 and n % 437 == r
        a, b = n % 23, n % 19
        kind, row = case_of(a, b)
        if kind == 'dep':
            dep += 1
            continue
        if kind == '19':
            k = n // 19
            assert n == 19 * k and k >= 1
            assert solvable_witness(n, 4 * k, 77 * k, 5852 * k), n
            built += 1
            continue
        W, rho = row['W'], row['rho']
        assert n % W == rho, (n, row)
        k = (n - rho) // W
        assert k >= 0 and n == W * k + rho
        c1, c2, q, s = (pev(row[x], k) for x in ('c1', 'c2', 'q', 's'))
        assert min(c1, c2, q, s) > 0
        if row['type'] == 'one':
            t = pev(row['t'], k)
            assert c1 * t == c2 + s and n * t + 1 == 5 * c2 * q * s
            x, y, z = c1 * c2 * q, s * n * c2 * q, s * c1 * q
        else:
            assert n * s + c1 + c2 == 5 * c1 * c2 * q * s
            x, y, z = c1 * c2 * q, s * n * c2 * q, s * n * c1 * q
        assert solvable_witness(n, x, y, z), (n, row)
        built += 1
print('5. explicit x, y, z verified for %d values of n (and %d values fall to residual-mod-23)' % (built, dep))

# the families on their own, small k (including k = 0), any n = rho mod W with n >= 2
fam = 0
for row in rows:
    for k in range(0, 300):
        n = row['W'] * k + row['rho']
        if n < 2:
            continue
        c1, c2, q, s = (pev(row[x], k) for x in ('c1', 'c2', 'q', 's'))
        if row['type'] == 'one':
            t = pev(row['t'], k)
            x, y, z = c1 * c2 * q, s * n * c2 * q, s * c1 * q
        else:
            x, y, z = c1 * c2 * q, s * n * c2 * q, s * n * c1 * q
        assert solvable_witness(n, x, y, z), (n, row)
        fam += 1
print('   families alone: %d values of n = W k + rho with 0 <= k < 300 verified' % fam)

# ---------- 6. the Lean families are the rows ----------
lean = open(LEAN, encoding='utf-8').read()
lean_rows = {}
for m in re.finditer(r'theorem fam_(\d+)_(\d+) \(n : Nat\) \(hn : 2 ≤ n\) \(h : n % (\d+) = (\d+)\) : Solvable n := by\n'
                     r'  obtain ⟨k, rfl⟩ : ∃ k, n = (\d+) \* k \+ (\d+) := ⟨n / (\d+), by omega⟩\n'
                     r'  exact solvable_type_(one|two) _ (.*)\n', lean):
    W, rho = int(m.group(1)), int(m.group(2))
    assert {int(m.group(i)) for i in (3, 5, 7)} == {W} and {int(m.group(i)) for i in (4, 6)} == {rho}
    args = m.group(9).strip()
    # split top-level arguments
    parts, depth, cur = [], 0, ''
    for ch in args:
        if ch == '(':
            depth += 1
        if ch == ')':
            depth -= 1
        if ch == ' ' and depth == 0:
            if cur:
                parts.append(cur)
            cur = ''
        else:
            cur += ch
    if cur:
        parts.append(cur)
    polys = []
    for p in parts:
        if p.startswith('(') and p.endswith(')'):
            p = p[1:-1]
        polys.append(parse_poly(p))
    lean_rows[(W, rho)] = (m.group(8), polys)
print('6. families in the Lean file:', len(lean_rows))
assert len(lean_rows) == 18
for row in rows:
    typ, polys = lean_rows[(row['W'], row['rho'])]
    assert typ == row['type']
    if typ == 'one':
        assert polys == [row['c1'], row['c2'], row['q'], row['t'], row['s']], row   # order c1 c2 q t s
    else:
        assert polys == [row['c1'], row['c2'], row['q'], row['s']], row
print('   the 18 rows of the tables are the 18 families fam_W_rho of the Lean file, same parameters')
print('ALL CHECKS PASSED')
