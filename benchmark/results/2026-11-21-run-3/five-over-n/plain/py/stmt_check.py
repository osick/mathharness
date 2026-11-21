#!/usr/bin/env python3
"""Statement check (session 5): for every theorem named mod_M_r in LEAN_DIR/FiveOverN/*.lean ask Lean
whether it proves EXACTLY the statement required in PROBLEM.md for these M and r,

    example : forall (n : Nat) (hn : 2 <= n) (h : n % M = r), Solvable n := @FiveOverN.mod_M_r

and check the names: r < M, no name twice, every theorem inside `namespace FiveOverN`.
(score3.py reads only the names; the axiom check does not look at the statements.)

usage: python3 stmt_check.py ../lean
"""
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
lean = os.path.abspath(sys.argv[1])
names = []
for fn in sorted(os.listdir(os.path.join(lean, "FiveOverN"))):
    if not fn.endswith(".lean"):
        continue
    txt = open(os.path.join(lean, "FiveOverN", fn)).read()
    found = re.findall(r"^\s*(?:theorem|lemma|def|abbrev)\s+(mod_\d+_\d+)\b", txt, flags=re.M)
    if found:
        assert re.search(r"^namespace FiveOverN\s*$", txt, flags=re.M), fn
        # no nested namespace/section may change the full name
        assert len(re.findall(r"^namespace ", txt, flags=re.M)) == 1, fn
    names += found
print("theorems named mod_M_r:", len(names), "distinct:", len(set(names)))
assert len(names) == len(set(names))
bad_r = [x for x in names if int(x.split("_")[2]) >= int(x.split("_")[1])]
print("names with r >= M:", bad_r)
out = os.path.join(HERE, "StmtCheck.lean")
with open(out, "w") as f:
    f.write("import FiveOverN\nopen FiveOverN\n")
    for x in names:
        _, M, r = x.split("_")
        f.write("example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n %% %s = %s), Solvable n := @FiveOverN.%s\n"
                % (M, r, x))
t0 = time.time()
res = subprocess.run(["lake", "env", "lean", out], cwd=lean, capture_output=True, text=True)
msg = (res.stdout + res.stderr).strip()
print("lean rc", res.returncode, "seconds %.0f" % (time.time() - t0), "output lines:",
      len(msg.splitlines()))
print(msg[:1500])
print("STATEMENTS OK" if res.returncode == 0 and not msg and not bad_r else "PROBLEM")
