def patch(p, pairs):
    s = open(p).read()
    for old, new in pairs:
        assert s.count(old) == 1, (p, old[:60], s.count(old))
        s = s.replace(old, new)
    open(p, 'w').write(s)
patch('result.md', [
    ("**Status in one paragraph (after session 4).**", "**Status in one paragraph (after session 5; the Lean results are those of session 4).**"),
    ("Statements 3, 4, 6, 7, 9, 10, 11, 14 (a), (b), (d) and the Remark are proved here on paper;",
     "Statements 3, 4, 6, 7, 9, 10, 11, 14 (a), (b), (d), (e) and the Remark are proved here on paper;"),
    ("## Computations (not proofs) — what the searches of sessions 2 and 3 found",
     "## Computations (not proofs) — what the searches of sessions 2 to 5 found"),
    ("   `Anchors.lean` or a result). Nothing is proved for $n \\equiv 1 \\pmod{L_5}$ beyond that.",
     "   `Anchors.lean` or a result). Beyond that, the six lemmas of Statement 14 (c) (session 5) prove, inside these\n   13 classes, the parts $n \\equiv 176, 451 \\pmod{625}$ (no further condition), $n \\equiv 131, 396 \\pmod{625}$\n   (they need $n \\equiv 1 \\bmod 9$, which holds) and $n \\equiv 776, 2976 \\pmod{3125}$ (need $n \\equiv 1 \\bmod 3$);\n   so even the class $n \\equiv 1 \\pmod{L_5}$ is proved on the parts $n \\equiv 176, 451 \\pmod{625}$ and\n   $n \\equiv 776, 2976 \\pmod{3125}$. Nothing else is proved there."),
])
print('patched')
