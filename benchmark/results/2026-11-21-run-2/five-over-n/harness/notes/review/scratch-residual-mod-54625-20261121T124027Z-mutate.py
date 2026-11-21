"""Referee scratch: is my table checker alive?  Feed it altered copies of the statement text and see
that it objects.  The altered copy is a scratch file next to this script; it is removed again."""
import os
import subprocess
import sys

here = os.path.dirname(os.path.abspath(__file__))
checker = os.path.join(here, "scratch-residual-mod-54625-20261121T124027Z-tables.py")
src = sys.argv[1]
text = open(src, encoding="utf-8").read()
tmp = os.path.join(here, "scratch-residual-mod-54625-20261121T124027Z-mutant.md")

MUT = [
    ("Table 2, r=6, column (1,2): row 20 -> row 21",
     "| 6 | **open** | 20 | 16 |", "| 6 | **open** | 21 | 16 |"),
    ("Table 1, row 13: constant of s 12393 -> 12394",
     "42401k + 12393$ |", "42401k + 12394$ |"),
    ("Table 2, r=21, column (1,7): row 22 -> open",
     "| 21 | **open** | **open** | 22 |", "| 21 | **open** | **open** | **open** |"),
    ("Table 2, r=1, column (1,1): open -> row 13",
     "| 1 | **open** | **open** | **open** | **open** |", "| 1 | 13 | **open** | **open** | **open** |"),
    ("statement: 30021 -> 30022", "28521,\\ 30021,", "28521,\\ 30022,"),
    ("Table 1, row 17: rho 581 -> 531", "| 581 | $2$ |", "| 531 | $2$ |"),
    ("Table 1, row 9: t 129 -> 130", "| $129$ | $129k + 62$ |", "| $130$ | $129k + 62$ |"),
    ("Table 3: R 30021 -> 30146", "| 305 | 21 | 30021 |", "| 305 | 21 | 30146 |"),
]
bad = 0
for name, old, new in MUT:
    if text.count(old) != 1:
        print("mutation %r: pattern found %d times" % (name, text.count(old)))
        bad += 1
        continue
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text.replace(old, new))
    try:
        p = subprocess.run([sys.executable, checker, tmp], capture_output=True, text=True)
    finally:
        os.remove(tmp)
    lines = [l for l in p.stdout.splitlines() if l.startswith("FAIL")]
    print("%-50s -> exit %d, %d FAIL lines; first: %s"
          % (name, p.returncode, len(lines), lines[0] if lines else p.stderr.strip().splitlines()[-1:] ))
    if p.returncode == 0:
        bad += 1
print("mutations the checker did not catch:", bad)
