"""Session 6: number of different residues of the open classes (uncovered_all.txt) modulo the levels.

usage: python3 images.py [FILE]     (default uncovered_all.txt, written by score3.py --all)
"""
import sys

fn = sys.argv[1] if len(sys.argv) > 1 else "uncovered_all.txt"
U = [int(line) for line in open(fn) if line.strip() and not line.startswith("#")]
print("open classes:", len(U))
lev = 1
for q in (8, 27, 25, 49, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
    lev *= q
    print("level", lev, "(factor %d)" % q, "images", len({r % lev for r in U}))
