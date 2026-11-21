"""Score the Lean project the way PROBLEM.md describes, and check axioms.

usage: score.py LEAN_DIR
Reads all theorems named mod_M_r in LEAN_DIR/FiveOverN/*.lean, checks statement shape by regex,
runs `#print axioms` through `lake env lean`, and computes the two shares.
"""
import os
import re
import subprocess
import sys
from math import gcd


def main():
    lean = os.path.abspath(sys.argv[1])
    pat = re.compile(
        r"theorem (mod_(\d+)_(\d+)) \(n : Nat\) \(hn : 2 ≤ n\) \(h : n % (\d+) = (\d+)\) : Solvable n")
    thms = []
    for fn in sorted(os.listdir(os.path.join(lean, "FiveOverN"))):
        if fn.endswith(".lean"):
            for m in pat.finditer(open(os.path.join(lean, "FiveOverN", fn)).read()):
                name, M, r, M2, r2 = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5))
                assert (M, r) == (M2, r2), name
                thms.append((name, M, r))
    assert len(set(t[0] for t in thms)) == len(thms), "duplicate names"
    # axioms
    tmp = os.path.join(lean, "AxCheck.lean")
    with open(tmp, "w") as f:
        f.write("import FiveOverN\n")
        for name, _, _ in thms:
            f.write("#print axioms FiveOverN.%s\n" % name)
    res = subprocess.run(["lake", "env", "lean", "AxCheck.lean"], cwd=lean, capture_output=True, text=True)
    os.remove(tmp)
    text = res.stdout.replace("\n ", " ")
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    bad = 0
    lines = [ln for ln in text.splitlines() if ln.strip()]
    for ln in lines:
        m = re.search(r"depends on axioms: \[(.*)\]", ln)
        if m:
            used = set(s.strip() for s in m.group(1).split(","))
            if not used <= allowed:
                bad += 1
                print("BAD AXIOMS:", ln)
        elif "does not depend on any axioms" not in ln:
            bad += 1
            print("UNEXPECTED:", ln)
    print("theorems: %d, axiom lines: %d, bad: %d, lean rc: %d" % (len(thms), len(lines), bad, res.returncode))
    if res.stderr.strip():
        print("stderr:", res.stderr[:2000])
    # shares
    L = 1
    for _, M, _ in thms:
        L = L * M // gcd(L, M)
    print("L =", L)
    if L > 5 * 10**7:
        print("L too large for direct enumeration; use search output instead")
        return
    covered = bytearray(L)
    for _, M, r in thms:
        covered[r % M::M] = b"\x01" * len(range(r % M, L, M))
    unc = [r for r in range(L) if not covered[r]]
    cop = [r for r in range(L) if gcd(r, L) == 1]
    unc_cop = [r for r in unc if gcd(r, L) == 1]
    print("all classes: uncovered %d of %d  -> share %.10f" % (len(unc), L, 1 - len(unc) / L))
    print("coprime classes: uncovered %d of %d -> share %.10f" % (len(unc_cop), len(cop), 1 - len(unc_cop) / len(cop)))
    print("uncovered:", unc[:50])


if __name__ == "__main__":
    main()
