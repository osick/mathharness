"""Which residues are covered by the theorems `mod_M_r` in lean/FiveOverN/*.lean?

Reads every theorem header of the exact form

    theorem mod_M_r (n : Nat) (hn : 2 ≤ n) (h : n % M = r) : Solvable n

(the numbers in the name must be the numbers in the statement), checks that these pairs (M, r) are exactly
the pairs listed in the statement of blueprint/classes.md, takes L = lcm of the moduli M and enumerates all
residues modulo L.  Prints the two shares of PROBLEM.md and the uncovered residues.

Exit status 0 exactly when the pairs agree, L = 278460 and the residue 1 is the only one in no class.
This script does not check the proofs; Lean does (`lake build`).
"""
import glob
import re
import sys
from math import gcd

HEADER = re.compile(
    r"theorem mod_(\d+)_(\d+) \(n : Nat\) \(hn : 2 ≤ n\) \(h : n % (\d+) = (\d+)\) : Solvable n :=")


def theorems():
    found = []
    for path in sorted(glob.glob("lean/FiveOverN/*.lean")):
        text = open(path, encoding="utf-8").read()
        names = re.findall(r"theorem (mod_\d+_\d+)\b", text)
        heads = HEADER.findall(text)
        if len(names) != len(heads):
            sys.exit(f"{path}: a theorem mod_M_r that is not of the required form")
        for (M1, r1, M2, r2) in heads:
            if (M1, r1) != (M2, r2):
                sys.exit(f"{path}: mod_{M1}_{r1} states n % {M2} = {r2}")
            found.append((int(M1), int(r1)))
    return found


def stated_pairs():
    """The pairs (M, r) in the statement of blueprint/classes.md (the text before `## Proof`)."""
    text = open("blueprint/classes.md", encoding="utf-8").read().split("## Proof", 1)[0]
    return [(int(M), int(r)) for (M, r) in re.findall(r"\((\d+),(\d+)\)", text.split("$$")[1])]


def main():
    th = theorems()
    if len(set(th)) != len(th):
        sys.exit("a theorem name occurs twice")
    if sorted(th) != sorted(stated_pairs()):
        sys.exit("the theorems mod_M_r in lean/ are not the pairs of blueprint/classes.md")
    print("the theorems mod_M_r in lean/FiveOverN/*.lean are exactly the pairs of blueprint/classes.md")
    L = 1
    for (M, _) in th:
        L = L * M // gcd(L, M)
    cov = bytearray(L)
    for (M, r) in th:
        if r >= M:
            continue  # n % M = r never holds: the theorem is vacuous and covers nothing
        cov[r::M] = b"\x01" * len(range(r, L, M))
    unc = [r for r in range(L) if not cov[r]]
    units = [r for r in range(L) if gcd(r, L) == 1]
    unc_units = [r for r in unc if gcd(r, L) == 1]
    print(f"theorems: {len(th)}   L = {L}")
    print(f"residues mod L in a class with a theorem: {L - len(unc)} of {L}"
          f"  (share {(L - len(unc)) / L:.8f})")
    print(f"the same among residues coprime to L:     {len(units) - len(unc_units)} of {len(units)}"
          f"  (share {(len(units) - len(unc_units)) / len(units):.8f})")
    print("uncovered residues:", unc[:50], "..." if len(unc) > 50 else "")
    ok = (L == 278460 and unc == [1])
    print("OK: every residue modulo 278460 except 1 is covered" if ok else "NOT the expected cover")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
