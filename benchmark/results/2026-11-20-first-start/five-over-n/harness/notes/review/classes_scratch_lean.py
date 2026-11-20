"""Referee scratch for `classes`: ask Lean (read-only, via stdin) whether each of the 44 theorems
has exactly the stated type, and which axioms it uses.  Run from the project folder."""
import re
import subprocess

PAIRS = [(2, 0), (3, 0), (5, 0), (7, 0), (13, 0), (17, 0), (4, 3), (5, 2), (5, 3), (5, 4), (9, 4), (9, 7),
         (14, 9), (14, 11), (14, 13), (15, 11), (34, 27), (34, 29), (34, 33), (35, 26), (35, 31), (39, 19),
         (39, 31), (39, 34), (39, 37), (65, 36), (65, 51), (65, 56), (85, 66), (85, 76), (119, 99),
         (119, 113), (130, 41), (130, 61), (130, 81), (130, 111), (170, 111), (170, 121), (255, 91),
         (255, 241), (510, 211), (510, 481), (1190, 421), (1190, 701)]
assert len(set(PAIRS)) == 44

src = "import FiveOverN\n"
# the definition is not vacuous in either direction: 2 is solvable, 0 is not
src += "example : FiveOverN.Solvable 2 := ⟨1, 1, 2, by decide, by decide, by decide, by decide⟩\n"
src += ("example : ¬ FiveOverN.Solvable 0 := by\n"
        "  intro ⟨x, y, z, hx, hy, hz, h⟩\n"
        "  have h1 : 0 < 5 * x * y * z := Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hx) hy) hz\n"
        "  omega\n")
for M, r in PAIRS:
    src += (f"example : ∀ (n : Nat), 2 ≤ n → n % {M} = {r} → FiveOverN.Solvable n := "
            f"@FiveOverN.mod_{M}_{r}\n")
    src += f"#print axioms FiveOverN.mod_{M}_{r}\n"

p = subprocess.run(["lake", "env", "lean", "--stdin"], input=src, capture_output=True, text=True, cwd="lean")
out = p.stdout + p.stderr
print("lean return code:", p.returncode)
ax = re.findall(r"'FiveOverN\.mod_\d+_\d+' depends on axioms: \[([^\]]*)\]", out, re.S)
noax = re.findall(r"'FiveOverN\.mod_\d+_\d+' does not depend on any axioms", out)
used = set()
for a in ax:
    used |= {x.strip() for x in a.split(",")}
print("theorems with axioms:", len(ax), "without:", len(noax), "axioms used:", sorted(used))
bad = [line for line in out.splitlines() if "error" in line or "sorry" in line]
print("errors / sorry lines:", bad[:10])
