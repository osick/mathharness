def patch(p, pairs):
    s = open(p).read()
    for old, new in pairs:
        assert s.count(old) == 1, (p, old[:60], s.count(old))
        s = s.replace(old, new)
    open(p, 'w').write(s)
patch('result.md', [
    ("level, as observed up to $5^6$)", "level, as observed up to $5^7$)"),
    ("| residues $\\equiv 1 \\bmod 5$ reached at this level | 2 | 12 | 26 | 68 | 140 | 318 |",
     "| residues $\\equiv 1 \\bmod 5$ reached at this level by Ib | 2 | 12 | 26 | 68 | 140 | 318 |\n| the same, all seven families | 2 | 12 | 26 | 68 | 144 | 338 |"),
])
patch('NOTES.md', [
    ("  (result.md says which v was reached).", "  Reached: v = 7 (`tree5.py 7`, about 3 minutes), so the modulus must be divisible by 5^8 = 390625."),
    ("{5}-anchored classes up to level 5^7; no new `mod_M_r`, modulus unchanged**).",
     "{5}-anchored classes of all seven families up to level 5^7; no new `mod_M_r`, modulus unchanged**)."),
])
print('patched')
