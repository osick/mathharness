"""The two shares of PROBLEM.md, computed from the names of the theorems `mod_M_r` in lean/FiveOverN/*.lean
(this project's own estimate; it does not ask Lean anything - `lake build` and `mh verify` do that).

With L the least common multiple of the moduli: the share of the residue classes mod L that lie in a class
with a theorem, and the same share among the classes coprime to L.  A sieve over the L residues.

usage: python3 code/score.py [--check FILE]
  --check FILE   also write a Lean file that states every theorem found in exactly the form of PROBLEM.md
                 and prints its axioms (run it with `lake env lean FILE` inside lean/).
"""
import glob
import re
import sys
import time
from math import gcd

t0 = time.time()
thms = set()
for f in sorted(glob.glob("lean/FiveOverN/*.lean")):
    for M, r in re.findall(r"^theorem mod_(\d+)_(\d+)\b", open(f).read(), re.M):
        thms.add((int(M), int(r)))
thms = sorted(thms)
L = 1
for M, _ in thms:
    L = L * M // gcd(L, M)
cov = bytearray(L)
for M, r in thms:
    assert 0 <= r < M
    cov[r::M] = b"\x01" * len(range(r, L, M))
cop = bytearray(b"\x01") * L
p, m = 2, L
while m > 1:
    if m % p == 0:
        cop[0::p] = b"\x00" * len(range(0, L, p))
        while m % p == 0:
            m //= p
    p += 1
left, pos = [], cov.find(0)          # the uncovered residues, without a Python loop over all L residues
while pos >= 0:
    left.append(pos)
    pos = cov.find(0, pos + 1)
left_cop = [r for r in left if cop[r]]
phi = cop.count(1)
print(f"{len(thms)} theorems mod_M_r; moduli: {sorted({M for M, _ in thms})}")
print(f"L = {L}")
print(f"residue classes mod L not in a class with a theorem: {len(left)} of {L}: {left[:20]}")
print(f"share of the integers proved solvable: 1 - {len(left)}/{L} = {1 - len(left) / L:.10f}")
print(f"coprime classes not covered: {len(left_cop)} of {phi}: {left_cop[:20]}")
print(f"share of the primes proved solvable:   1 - {len(left_cop)}/{phi} = {1 - len(left_cop) / phi:.10f}")
print(f"({time.time() - t0:.1f} s)")

if "--check" in sys.argv:
    out = sys.argv[sys.argv.index("--check") + 1]
    lines = ["import FiveOverN", "", "open FiveOverN", ""]
    for M, r in thms:
        lines += [f"example : ∀ (n : Nat), 2 ≤ n → n % {M} = {r} → Solvable n := mod_{M}_{r}",
                  f"#print axioms mod_{M}_{r}"]
    with open(out, "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"statement check for {len(thms)} theorems written to {out}")
