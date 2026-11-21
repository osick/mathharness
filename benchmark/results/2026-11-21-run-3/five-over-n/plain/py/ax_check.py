#!/usr/bin/env python3
"""Axiom check (session 5) that does NOT write into lean/ (score2.axioms puts AxCheck.lean there for
a minute; a stray file in lean/ at the moment a session is ended would not be imported by
FiveOverN.lean).  Writes py/AxCheck.lean and runs `lake env lean` on it from LEAN_DIR.

usage: python3 ax_check.py ../lean
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
lean = os.path.abspath(sys.argv[1])
names = []
for fn in sorted(os.listdir(os.path.join(lean, "FiveOverN"))):
    if fn.endswith(".lean"):
        txt = open(os.path.join(lean, "FiveOverN", fn)).read()
        names += re.findall(r"^\s*theorem\s+(mod_\d+_\d+)\b", txt, flags=re.M)
extra = ["solvable_of_mod_278460_ne_one", "Sieve.sieve_level_281097016200",
         "Sieve.solvable_below_1920538621"]
out = os.path.join(HERE, "AxCheck.lean")
with open(out, "w") as f:
    f.write("import FiveOverN\n")
    for x in names + extra:
        f.write("#print axioms FiveOverN.%s\n" % x)
res = subprocess.run(["lake", "env", "lean", out], cwd=lean, capture_output=True, text=True)
text = res.stdout.replace("\n ", " ")
allowed = {"propext", "Classical.choice", "Quot.sound"}
lines = [ln for ln in text.splitlines() if ln.strip()]
bad = 0
seen = {}
for ln in lines:
    m = re.search(r"'FiveOverN\.(\S+)' depends on axioms: \[(.*)\]", ln)
    if m:
        ax = frozenset(s.strip() for s in m.group(2).split(","))
        seen[ax] = seen.get(ax, 0) + 1
        if not ax <= allowed:
            bad += 1
            print("BAD AXIOMS:", ln)
    elif "does not depend on any axioms" in ln:
        seen[frozenset()] = seen.get(frozenset(), 0) + 1
    else:
        bad += 1
        print("UNEXPECTED:", ln[:300])
print("declarations asked: %d, answers: %d, bad: %d, lean rc: %d"
      % (len(names) + len(extra), len(lines), bad, res.returncode))
for ax, cnt in sorted(seen.items(), key=lambda kv: -kv[1]):
    print("  %5d x %s" % (cnt, sorted(ax)))
if res.stderr.strip():
    print("stderr:", res.stderr[:1500])
