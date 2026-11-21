#!/usr/bin/env python3
"""Markdown table from a log of `point_rho.py extra QMAX`: per prime Q and class, 'residues without hit / residues'."""
import re
import sys

rows = {}
order = []
classes = []
for line in open(sys.argv[1]):
    mm = re.match(r'Q = (\d+), class \((\d+),(\d+)\): (\d+) residues mod (\d+), (\d+) new cofactors; '
                  r'residues mod \d+ with NO hit \((\d+)\): \[(.*)\]', line)
    if not mm:
        continue
    Q, g, u, nres, qq, ncof, nfree, lst = mm.groups()
    Q = int(Q)
    cl = '(%s,%s)' % (g, u)
    if cl not in classes:
        classes.append(cl)
    if Q not in rows:
        rows[Q] = {'qq': qq}
        order.append(Q)
    rows[Q][cl] = (int(nfree), int(nres), lst)
print('| $Q$ | residues modulo | ' + ' | '.join('$%s$' % c for c in classes) + ' |')
print('|---|---|' + '---|' * len(classes))
allok = True
for Q in order:
    cells = []
    for c in classes:
        if c in rows[Q]:
            nf, nr, lst = rows[Q][c]
            allok = allok and nf > 0
            first = lst.split(',')[0].strip() if lst else '-'
            cells.append('%d of %d (e.g. %s)' % (nf, nr, first))
        else:
            cells.append('not run')
    print('| %d | %s | ' % (Q, rows[Q]['qq']) + ' | '.join(cells) + ' |')
print()
print('every (Q, class) that was run has a residue without hit:', allok)
print('complete rows:', [Q for Q in order if all(c in rows[Q] for c in classes)])
