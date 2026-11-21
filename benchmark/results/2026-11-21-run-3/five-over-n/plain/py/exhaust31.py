"""Session 7: is the level m31 exhausted on the PRESENT state?

The scans of session 6 at level 31 (step.py with MINHITS 1 -> lev_31_out.json, then step16.py on
lev_31.json -> lev_31_out16.json) leave in `todo` exactly the residues mod m31 that lie in no
scanned family class.  This script checks that every residue mod m31 of a class that is open now
(uncovered_all.txt) is in both todo lists, i.e. was hit by no family class of the scans.

usage: python3 exhaust31.py [LEVELFILE OUT1 OUT2 ...]   default: lev_31.json lev_31_out.json lev_31_out16.json
"""
import json
import sys

args = sys.argv[1:] or ["lev_31.json", "lev_31_out.json", "lev_31_out16.json"]
lev = json.load(open(args[0]))
m = lev["L"]
U = [int(line) for line in open("uncovered_all.txt") if line.strip() and not line.startswith("#")]
img = {r % m for r in U}
print("level", m, "residues of the scan input", len(lev["todo"]), "images of the open classes now", len(img))
print("  images inside the scan input:", img <= set(lev["todo"]))
for fn in args[1:]:
    out = json.load(open(fn))
    assert out["L"] == m
    t = set(out["todo"])
    print("  %s: todo %d, images of the open classes inside todo: %s, not inside: %d"
          % (fn, len(t), img <= t, len(img - t)))
