"""Variant of simscore.py: copy lean/ INCLUDING .lake (the build cache), restore the three given files
from git HEAD, run `lake build` in the copy.  Checks that a stale cache with the old location does not
break the build of a copied project.  Run from the project ROOT:  python3 search/simscore_cache.py
"""
import os, shutil, subprocess, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "lean")
DST = os.path.join(ROOT, "search", "tmp", "scorecopy_cache")
if os.path.exists(DST):
    shutil.rmtree(DST)
shutil.copytree(SRC, DST, symlinks=True)
for rel in ["lakefile.toml", "lean-toolchain", "FiveOverN/Solvable.lean"]:
    blob = subprocess.run(["git", "show", "HEAD:lean/" + rel], cwd=ROOT, capture_output=True).stdout
    cur = open(os.path.join(DST, rel), "rb").read()
    print(rel, "unchanged" if blob == cur else "RESTORED (was changed!)")
    open(os.path.join(DST, rel), "wb").write(blob)
t = time.time()
r = subprocess.run(["lake", "build"], cwd=DST, capture_output=True, text=True)
print("lake build (with copied .lake) exit", r.returncode, "in %.1f s" % (time.time() - t))
out = (r.stdout + r.stderr).strip().splitlines()
print("\n".join(out[-8:]))
print("sorry warnings:", sum("sorry" in l for l in out))
