"""Exact scorer for large L, independent of the search code.

usage: score2.py LEAN_DIR [--no-axioms]

Reads the theorem names mod_M_r from LEAN_DIR/FiveOverN/*.lean (statement shape checked by regex),
optionally runs `#print axioms` on each, then counts exactly the residue classes mod L = lcm(M)
not lying in any theorem class, by refining prime by prime (a class mod L' | L is dropped as soon
as it lies inside a theorem class whose modulus divides L').
"""
import os
import re
import subprocess
import sys
from fractions import Fraction
from math import gcd


def factor(m):
    out = []
    p = 2
    while p * p <= m:
        while m % p == 0:
            out.append(p)
            m //= p
        p += 1
    if m > 1:
        out.append(m)
    return out


def read_theorems(lean):
    pat = re.compile(
        r"theorem (mod_(\d+)_(\d+)) \(n : Nat\) \(hn : 2 ≤ n\) \(h : n % (\d+) = (\d+)\) : Solvable n")
    thms = []
    for fn in sorted(os.listdir(os.path.join(lean, "FiveOverN"))):
        if fn.endswith(".lean"):
            for m in pat.finditer(open(os.path.join(lean, "FiveOverN", fn)).read()):
                name, M, r = m.group(1), int(m.group(2)), int(m.group(3))
                assert (M, r) == (int(m.group(4)), int(m.group(5))), name
                assert r < M, name
                thms.append((name, M, r))
    assert len(set(t[0] for t in thms)) == len(thms), "duplicate names"
    return thms


def axioms(lean, thms):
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
            if not set(s.strip() for s in m.group(1).split(",")) <= allowed:
                bad += 1
                print("BAD AXIOMS:", ln)
        elif "does not depend on any axioms" not in ln:
            bad += 1
            print("UNEXPECTED:", ln)
    print("theorems: %d, axiom lines: %d, bad: %d, lean rc: %d" % (len(thms), len(lines), bad, res.returncode))
    if res.stderr.strip():
        print("stderr:", res.stderr[:2000])


def main():
    lean = os.path.abspath(sys.argv[1])
    thms = read_theorems(lean)
    if "--no-axioms" not in sys.argv:
        axioms(lean, thms)
    L = 1
    for _, M, _ in thms:
        L = L * M // gcd(L, M)
    by_mod = {}
    for _, M, r in thms:
        by_mod.setdefault(M, set()).add(r)
    cur = 1
    todo = [0]
    for p in factor(L):
        new = cur * p
        mods = [M for M in by_mod if new % M == 0]
        nxt = []
        for r0 in todo:
            for j in range(p):
                r = r0 + j * cur
                if not any(r % M in by_mod[M] for M in mods):
                    nxt.append(r)
        cur, todo = new, nxt
    assert cur == L
    phi = L
    for p in set(factor(L)):
        phi = phi // p * (p - 1)
    unc_cop = [r for r in todo if gcd(r, L) == 1]
    print("L = %d = %s" % (L, "*".join(map(str, factor(L)))))
    print("all classes:     uncovered %d of %d -> share %.15f  (uncovered fraction %.3e)"
          % (len(todo), L, 1 - Fraction(len(todo), L), len(todo) / L))
    print("coprime classes: uncovered %d of %d -> share %.15f  (uncovered fraction %.3e)"
          % (len(unc_cop), phi, 1 - Fraction(len(unc_cop), phi), len(unc_cop) / phi))
    print("smallest uncovered:", sorted(todo)[:10])
    with open("uncovered.txt", "w") as f:
        f.write("# uncovered residues mod L = %d\n" % L)
        for r in sorted(todo):
            f.write("%d\n" % r)


if __name__ == "__main__":
    main()
