"""Simulate the scorer: copy lean/ (without .lake) to search/tmp/scorecopy, put the three given files
back from git HEAD, run `lake build` from clean, then check statement + axioms of every mod_M_r.

Run from the project root:  python3 search/simscore.py
"""
import os, re, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "lean")
DST = os.path.join(ROOT, "search", "tmp", "scorecopy")

if os.path.exists(DST):
    shutil.rmtree(DST)
shutil.copytree(SRC, DST, ignore=shutil.ignore_patterns(".lake"))
for rel in ["lakefile.toml", "lean-toolchain", "FiveOverN/Solvable.lean"]:
    data = subprocess.run(["git", "show", "HEAD:lean/" + rel], cwd=ROOT, capture_output=True, check=True).stdout
    cur = open(os.path.join(DST, rel), "rb").read()
    print(rel, "unchanged" if cur == data else "DIFFERS FROM GIVEN (restored)")
    open(os.path.join(DST, rel), "wb").write(data)

t = time.time()
r = subprocess.run(["lake", "build"], cwd=DST, capture_output=True, text=True)
print("lake build exit", r.returncode, "in %.1f s" % (time.time() - t))
if r.returncode != 0:
    print(r.stdout[-3000:], r.stderr[-3000:])
    sys.exit(1)
warn = [l for l in (r.stdout + r.stderr).splitlines() if "warning" in l or "sorry" in l]
print("warnings:", len(warn), warn[:5])

# collect theorem names from all files
names = []
for dp, dn, fn in os.walk(os.path.join(DST, "FiveOverN")):
    for f in fn:
        if f.endswith(".lean"):
            txt = open(os.path.join(dp, f)).read()
            names += re.findall(r"^theorem (mod_\d+_\d+)\b", txt, re.M)
print("theorems named mod_M_r:", len(names), "distinct:", len(set(names)))

lines = ["import FiveOverN", "open FiveOverN", ""]
for nm in names:
    _, M, rr = nm.split("_")
    lines.append("example : ∀ (n : Nat), 2 ≤ n → n %% %s = %s → Solvable n := @FiveOverN.%s" % (M, rr, nm))
    lines.append("#print axioms FiveOverN.%s" % nm)
chk = os.path.join(DST, "Check.lean")
open(chk, "w").write("\n".join(lines) + "\n")
r = subprocess.run(["lake", "env", "lean", "Check.lean"], cwd=DST, capture_output=True, text=True)
print("check exit", r.returncode)
out = r.stdout + r.stderr
ax = {}
for l in out.splitlines():
    m = re.search(r"depends on axioms: \[(.*)\]", l)
    if m:
        ax[m.group(1)] = ax.get(m.group(1), 0) + 1
    elif "does not depend on any axioms" in l:
        ax["(none)"] = ax.get("(none)", 0) + 1
    elif "error" in l:
        print("ERR", l)
print("axiom sets:", ax)
multi = [l for l in out.splitlines() if "depends on axioms" in l and not l.rstrip().endswith("]")]
print("multi-line axiom outputs:", len(multi))
if multi:
    print(out[:3000])
