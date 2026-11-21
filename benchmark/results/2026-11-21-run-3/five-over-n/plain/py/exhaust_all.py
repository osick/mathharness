"""Session 7: exhaust31.py for all scanned levels, one line per level.

For each level: number of residues of the present open classes (uncovered_all.txt) modulo the
level, and whether all of them are in the `todo` of both scan outputs (step.py, step16.py),
i.e. lie in no family class that the scans listed.

usage: python3 exhaust_all.py
"""
import json

LEVELS = [
    ("lev_23.json", "lev_23_out.json", "lev_23_out16.json"),
    ("lev_31.json", "lev_31_out.json", "lev_31_out16.json"),
    ("lev_23_37.json", "lev_23_37_out.json", "lev_23_37_out16.json"),
    ("lev_23_43.json", "lev_23_43_out.json", "lev_23_43_out16.json"),
    ("lev_23_41.json", "lev_23_41_out.json", "lev_23_41_out16.json"),
    ("lev_23_47.json", "lev_23_47_out.json", "lev_23_47_out16.json"),
    ("lev_23_31_37_s7.json", "lev_23_31_37_s7_out.json", "lev_23_31_37_s7_out16.json"),
    ("lev_29_37_s7.json", "lev_29_37_s7_out.json", "lev_29_37_s7_out16.json"),
    ("lev_29_43_s7.json", "lev_29_43_s7_out.json", "lev_29_43_s7_out16.json"),
    ("lev_23_37_43_s7.json", "lev_23_37_43_s7_out.json", "lev_23_37_43_s7_out16.json"),
    ("lev_29_41_s7.json", "lev_29_41_s8_out.json", "lev_29_41_s8_out16.json"),
    ("lev_29_47_s7.json", "lev_29_47_s8_out.json", "lev_29_47_s8_out16.json"),
]
U = [int(line) for line in open("uncovered_all.txt") if line.strip() and not line.startswith("#")]
print("open classes now:", len(U))
allok = True
for lv, o1, o2 in LEVELS:
    lev = json.load(open(lv))
    m = lev["L"]
    img = {r % m for r in U}
    ok = img <= set(lev["todo"])
    for fn in (o1, o2):
        out = json.load(open(fn))
        assert out["L"] == m
        ok = ok and img <= set(out["todo"])
    allok = allok and ok
    print("%-22s level %d: scan input %d residues, images now %d, exhausted: %s" % (lv, m, len(lev["todo"]), len(img), ok))
print("ALL EXHAUSTED" if allok else "NOT ALL EXHAUSTED")
