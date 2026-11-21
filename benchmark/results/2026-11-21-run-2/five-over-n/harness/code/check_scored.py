"""Check every scored theorem `mod_M_r` the way PROBLEM.md says the scoring does.

Usage: python3 code/check_scored.py

Copies lean/ to a temporary folder, builds it, and asks Lean for every `theorem mod_M_r` found in
lean/FiveOverN/*.lean

  * whether it proves exactly  ∀ n : Nat, 2 ≤ n → n % M = r → Solvable n   (an `example` with this type);
  * which axioms it uses (`#print axioms`).

Prints the number of theorems, those whose statement Lean does not accept, and those that use an axiom
other than propext, Classical.choice, Quot.sound.  Nothing in the project is changed.
"""
import glob
import re
import shutil
import subprocess
import tempfile

ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def main():
    names = []
    for path in sorted(glob.glob("lean/FiveOverN/*.lean")):
        with open(path) as f:
            for m in re.finditer(r"^theorem mod_(\d+)_(\d+) ", f.read(), re.M):
                names.append((int(m.group(1)), int(m.group(2))))
    assert len(names) == len(set(names))
    tmp = tempfile.mkdtemp(prefix="fiveovern-scored-")
    dst = tmp + "/lean"
    shutil.copytree("lean", dst, ignore=shutil.ignore_patterns(".lake"))
    r = subprocess.run(["lake", "build"], cwd=dst, capture_output=True, text=True)
    print("lake build in a fresh copy: return code %d" % r.returncode)
    if r.returncode:
        print((r.stdout + r.stderr)[-2000:])
        return
    lines = ["import FiveOverN", ""]
    for M, res in names:
        lines.append("example : ∀ n : Nat, 2 ≤ n → n %% %d = %d → FiveOverN.Solvable n := FiveOverN.mod_%d_%d"
                     % (M, res, M, res))
        lines.append("#print axioms FiveOverN.mod_%d_%d" % (M, res))
    with open(dst + "/CheckScored.lean", "w") as f:
        f.write("\n".join(lines) + "\n")
    r = subprocess.run(["lake", "env", "lean", "CheckScored.lean"], cwd=dst, capture_output=True, text=True)
    out = r.stdout + r.stderr
    errors = [ln for ln in out.splitlines() if "error" in ln]
    seen = {}
    for m in re.finditer(r"'FiveOverN\.(mod_\d+_\d+)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",
                         out):
        seen[m.group(1)] = set(a.strip() for a in (m.group(3) or "").replace("\n", " ").split(",") if a.strip())
    bad = {k: v - ALLOWED for k, v in seen.items() if v - ALLOWED}
    print("theorems mod_M_r: %d;  axiom reports read: %d;  return code of the check: %d" % (
        len(names), len(seen), r.returncode))
    print("statements not accepted by Lean (error lines): %d" % len(errors))
    for ln in errors[:10]:
        print("   " + ln)
    print("theorems using an axiom that is not allowed: %d" % len(bad))
    for k, v in sorted(bad.items())[:10]:
        print("   %s: %s" % (k, sorted(v)))
    used = set()
    for v in seen.values():
        used |= v
    print("axioms used overall:", sorted(used))
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
