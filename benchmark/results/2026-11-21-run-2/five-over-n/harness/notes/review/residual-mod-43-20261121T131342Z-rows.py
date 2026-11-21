"""Referee check of residual-mod-43: the table of the proof, read from the blueprint file itself.

Usage: python3 residual-mod-43-20261121T131342Z-rows.py <blueprint/residual-mod-43.md> <lean/FiveOverN/ResidualP43.lean>

Checks, with exact integer arithmetic only:
  1. the set of rows is exactly {1..42} minus the 9 excluded residues;
  2. per row: W = 43 g, g | 278460, gcd(g, 43) = 1, 0 <= rho < W, rho = 1 mod g, rho = a mod 43;
  3. per row: coefficients non-negative, constant terms of c1, c2, q, s positive;
  4. per row: the polynomial identities of type one / type two after n = W k + rho;
  5. the case a = 0 arithmetic;
  6. numerically, for the first members n = 1 + 278460 j of the class: the explicit x, y, z satisfy
     5 x y z = n (y z + x z + x y) and 5/n = 1/x + 1/y + 1/z as fractions;
  7. the rows of the table agree with the parameters in the Lean file.
"""
import re
import sys
from fractions import Fraction
from math import gcd

M = 278460
P = 43
EXCLUDED = {1, 2, 5, 10, 13, 20, 22, 26, 28}


def parse_poly(text):
    """'8385k^2 + 7670k + 1754' -> [1754, 7670, 8385] (coefficients by degree)."""
    text = text.strip().strip('$').strip()
    if text == '':
        return None
    coeffs = {}
    for term in text.split('+'):
        term = term.strip()
        m = re.fullmatch(r'(\d*)k\^(\d+)', term)
        if m:
            c = int(m.group(1)) if m.group(1) else 1
            d = int(m.group(2))
        else:
            m = re.fullmatch(r'(\d*)k', term)
            if m:
                c = int(m.group(1)) if m.group(1) else 1
                d = 1
            else:
                m = re.fullmatch(r'(\d+)', term)
                assert m, ('cannot parse term', term, text)
                c = int(m.group(1))
                d = 0
        assert d not in coeffs, ('degree twice', text)
        coeffs[d] = c
    deg = max(coeffs)
    return [coeffs.get(i, 0) for i in range(deg + 1)]


def padd(a, b):
    n = max(len(a), len(b))
    r = [0] * n
    for i, c in enumerate(a):
        r[i] += c
    for i, c in enumerate(b):
        r[i] += c
    return trim(r)


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, c in enumerate(a):
        for j, d in enumerate(b):
            r[i + j] += c * d
    return trim(r)


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def pev(a, k):
    return sum(c * k ** i for i, c in enumerate(a))


def read_rows(path):
    rows = {}
    for line in open(path, encoding='utf-8'):
        if not line.startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) != 10 or not cells[0].isdigit():
            continue
        a, W, g, rho = int(cells[0]), int(cells[1]), int(cells[2]), int(cells[3])
        typ = cells[4]
        c1, c2, q, t, s = (parse_poly(c) for c in cells[5:10])
        assert a not in rows, ('row twice', a)
        rows[a] = dict(a=a, W=W, g=g, rho=rho, typ=typ, c1=c1, c2=c2, q=q, t=t, s=s)
    return rows


def lean_poly(text):
    """'645 * (k * k) + 620 * k + 149' -> coefficient list."""
    text = text.strip()
    coeffs = {}
    for term in text.split('+'):
        term = term.strip()
        m = re.fullmatch(r'(\d+) \* \(k \* k\)', term)
        if m:
            c, d = int(m.group(1)), 2
        else:
            m = re.fullmatch(r'(\d+) \* k', term)
            if m:
                c, d = int(m.group(1)), 1
            elif term == 'k':
                c, d = 1, 1
            else:
                m = re.fullmatch(r'(\d+)', term)
                assert m, ('cannot parse lean term', term, text)
                c, d = int(m.group(1)), 0
        assert d not in coeffs
        coeffs[d] = c
    return [coeffs.get(i, 0) for i in range(max(coeffs) + 1)]


def split_args(text):
    """Split the argument list of solvable_type_* at top level (parentheses group)."""
    args, depth, cur = [], 0, ''
    i = 0
    toks = []
    # arguments are either a bare number or a parenthesised expression
    while i < len(text):
        ch = text[i]
        if ch == '(':
            if depth > 0:
                cur += ch
            depth += 1
        elif ch == ')':
            depth -= 1
            if depth == 0:
                toks.append(cur)
                cur = ''
            else:
                cur += ch
        elif ch == ' ' and depth == 0:
            if cur:
                toks.append(cur)
                cur = ''
        else:
            cur += ch
        i += 1
    if cur:
        toks.append(cur)
    return toks


def read_lean(path):
    src = open(path, encoding='utf-8').read()
    fams = {}
    pat = re.compile(
        r'theorem fam_(\d+)_(\d+) \(n : Nat\) \(hn : 2 ≤ n\) \(h : n % (\d+) = (\d+)\) : Solvable n := by\n'
        r'  obtain ⟨k, rfl⟩ : ∃ k, n = (\d+) \* k \+ (\d+) := ⟨n / (\d+), by omega⟩\n'
        r'  exact solvable_type_(one|two) _ (.*)\n')
    for m in pat.finditer(src):
        W, rho = int(m.group(1)), int(m.group(2))
        assert (int(m.group(3)), int(m.group(4))) == (W, rho)
        assert (int(m.group(5)), int(m.group(6))) == (W, rho)
        assert int(m.group(7)) == W
        typ = m.group(8)
        args = [lean_poly(a) for a in split_args(m.group(9))]
        fams[(W, rho)] = (typ, args)
    # which family each residue a is sent to in the case distinction
    used = {}
    for m in re.finditer(r'dvd_add_of_mod n 43 (\d+) 43 (\d+) hp .*\n\s*exact fam_(\d+)_(\d+) n hn', src):
        used[int(m.group(1))] = (int(m.group(3)), int(m.group(4)))
    return fams, used


def main():
    rows = read_rows(sys.argv[1])
    fams, used = read_lean(sys.argv[2])
    ok = True

    def check(cond, msg):
        nonlocal ok
        if not cond:
            ok = False
            print('FAIL:', msg)

    # 0. the modulus
    check(M == 2 ** 2 * 3 ** 2 * 5 * 7 * 13 * 17, 'factorisation of 278460')
    check(gcd(M, P) == 1, '278460 coprime to 43')
    check(all(P % d for d in range(2, 7)), '43 prime')

    # 1. the rows
    want = set(range(1, 43)) - EXCLUDED
    check(set(rows) == want, 'rows are {1..42} minus excluded: missing %s, extra %s'
          % (sorted(want - set(rows)), sorted(set(rows) - want)))
    print('rows:', len(rows), 'expected', len(want))
    print('values of g:', sorted({r['g'] for r in rows.values()}))

    for a in sorted(rows):
        r = rows[a]
        W, g, rho = r['W'], r['g'], r['rho']
        check(W == P * g, 'a=%d W=43g' % a)
        check(M % g == 0, 'a=%d g | 278460' % a)
        check(gcd(g, P) == 1, 'a=%d gcd(g,43)=1' % a)
        check(g >= 2, 'a=%d g>=2' % a)
        check(0 <= rho < W, 'a=%d rho range' % a)
        check(rho % g == 1 % g, 'a=%d rho = 1 mod g' % a)
        check(rho % P == a, 'a=%d rho = a mod 43' % a)
        c1, c2, q, t, s = r['c1'], r['c2'], r['q'], r['t'], r['s']
        n = [rho, W]
        for name in ('c1', 'c2', 'q', 's'):
            p = r[name]
            check(all(c >= 0 for c in p) and p[0] > 0, 'a=%d %s positivity' % (a, name))
        if r['typ'] == 'one':
            check(t is not None and all(c >= 0 for c in t), 'a=%d t non-negative' % a)
            check(pmul(c1, t) == padd(c2, s), 'a=%d c1 t = c2 + s' % a)
            check(padd(pmul(n, t), [1]) == pmul([5], pmul(c2, pmul(q, s))), 'a=%d n t + 1 = 5 c2 q s' % a)
        elif r['typ'] == 'two':
            check(t is None, 'a=%d type two has no t' % a)
            check(padd(pmul(n, s), padd(c1, c2)) == pmul([5], pmul(c1, pmul(c2, pmul(q, s)))),
                  'a=%d n s + c1 + c2 = 5 c1 c2 q s' % a)
        else:
            check(False, 'a=%d unknown type %r' % (a, r['typ']))

        # 7. agreement with Lean
        check(used.get(a) == (W, rho), 'a=%d Lean case distinction uses fam_%d_%d, got %s' % (a, W, rho, used.get(a)))
        fam = fams.get((W, rho))
        if fam is None:
            check(False, 'a=%d no Lean theorem fam_%d_%d' % (a, W, rho))
        else:
            typ, args = fam
            check(typ == r['typ'], 'a=%d Lean type' % a)
            if typ == 'one':
                check([trim(x) for x in args] == [trim(c1), trim(c2), trim(q), trim(t), trim(s)],
                      'a=%d Lean parameters (type one)' % a)
            else:
                check([trim(x) for x in args] == [trim(c1), trim(c2), trim(q), trim(s)],
                      'a=%d Lean parameters (type two)' % a)
    check(set(used) == want, 'Lean case distinction treats the same residues')
    print('Lean fam theorems:', len(fams), 'residues with a family in the Lean case distinction:', len(used))

    # 5. the case a = 0
    check(5 * 9 * 194 * 75078 == 655430940, 'a=0 product')
    check(194 * 75078 + 9 * 75078 + 9 * 194 == 15242580, 'a=0 sum')
    check(43 * 15242580 == 655430940, 'a=0 identity')
    check(Fraction(5, 43) == Fraction(1, 9) + Fraction(1, 194) + Fraction(1, 75078), '5/43 as fractions')

    # 6. numerically on actual members of the class
    tested = skipped = 0
    seen = set()
    for j in range(0, 20000):
        nn = 1 + M * j
        if nn < 2:
            continue
        a = nn % P
        if a in EXCLUDED:
            skipped += 1
            continue
        seen.add(a)
        if a == 0:
            k = nn // P
            check(nn == P * k and k >= 1, 'a=0 k')
            x, y, z = 9 * k, 194 * k, 75078 * k
        else:
            r = rows[a]
            k, rem = divmod(nn - r['rho'], r['W'])
            check(rem == 0 and k >= 0, 'n=%d is rho mod W' % nn)
            c1, c2, q, s = (pev(r[x], k) for x in ('c1', 'c2', 'q', 's'))
            check(min(c1, c2, q, s) > 0, 'n=%d positivity' % nn)
            if r['typ'] == 'one':
                t = pev(r['t'], k)
                check(c1 * t == c2 + s and nn * t + 1 == 5 * c2 * q * s, 'n=%d type one hypotheses' % nn)
                x, y, z = nn * c2 * q * s, c1 * q * s, c1 * c2 * q
            else:
                check(nn * s + c1 + c2 == 5 * c1 * c2 * q * s, 'n=%d type two hypotheses' % nn)
                x, y, z = c1 * c2 * q, nn * c2 * q * s, nn * c1 * q * s
        check(min(x, y, z) > 0, 'n=%d x,y,z positive' % nn)
        check(5 * x * y * z == nn * (y * z + x * z + x * y), 'n=%d cleared equation' % nn)
        check(Fraction(5, nn) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z), 'n=%d fractions' % nn)
        tested += 1
    print('members tested:', tested, 'excluded members skipped:', skipped, 'residues seen:', len(seen))
    check(seen == want | {0}, 'all 34 allowed residues occur among the tested members')

    # every row also at k = 0..300 (the fam theorems claim all n = W k + rho >= 2)
    cnt = 0
    for a, r in sorted(rows.items()):
        for k in range(0, 301):
            nn = r['W'] * k + r['rho']
            c1, c2, q, s = (pev(r[x], k) for x in ('c1', 'c2', 'q', 's'))
            if r['typ'] == 'one':
                t = pev(r['t'], k)
                check(c1 * t == c2 + s and nn * t + 1 == 5 * c2 * q * s, 'row a=%d k=%d' % (a, k))
                x, y, z = nn * c2 * q * s, c1 * q * s, c1 * c2 * q
            else:
                check(nn * s + c1 + c2 == 5 * c1 * c2 * q * s, 'row a=%d k=%d' % (a, k))
                x, y, z = c1 * c2 * q, nn * c2 * q * s, nn * c1 * q * s
            check(nn >= 2 and min(x, y, z) > 0 and 5 * x * y * z == nn * (y * z + x * z + x * y),
                  'row a=%d k=%d equation' % (a, k))
            cnt += 1
    print('row instances tested at k = 0..300:', cnt)
    print('ALL OK' if ok else 'SOME CHECK FAILED')


if __name__ == '__main__':
    main()
