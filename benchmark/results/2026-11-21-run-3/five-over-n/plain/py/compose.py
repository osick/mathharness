"""Session 6: composition of the theorem set by family (for result.md Section 4).

usage: python3 compose.py STATE.json [ROWS.json ...]   (ROWS.json = lists of extra rows, as written
by gen_extra2.py)
"""
import json
import sys
from collections import Counter

rows = {(r[0], r[1]): r for r in json.load(open(sys.argv[1]))["found"]}
for fn in sys.argv[2:]:
    for r in json.load(open(fn)):
        rows[(r[0], r[1])] = r
c = Counter()
shape = {(0, 0): "K(a) II-abe", (0, 2): "K(b) II-bde", (0, 1): "K(c) I-bck", (0, 3): "K(d) I-cdk"}
for r in rows.values():
    if r[2] == "K":
        c[shape.get(tuple(sorted((r[4], r[6]))), "K other")] += 1
    else:
        c[r[2]] += 1
print("rows (classes coprime to their modulus):", len(rows))
for k in sorted(c):
    print("  ", k, c[k])
print("K total:", sum(v for k, v in c.items() if k.startswith("K")))
print("largest modulus:", max(k[0] for k in rows))
