"""Rebuild result.md: keep everything before '## 4b.' (or '## 5.' if there is no 4b), append tail.md with the
table and the numbers of the verification filled in.

Usage: python3 assemble.py result.md tail.md table.md NTEXT NCOUNT AMAX
"""
import sys

res, tail, table, ntext, ncount, amax = sys.argv[1:7]
lines = open(res).read().split("\n")
cut = None
for i, l in enumerate(lines):
    if l.startswith("## 4b.") or l.startswith("## 5."):
        cut = i
        break
assert cut is not None
t = open(tail).read()
t = t.replace("{TABLE}", open(table).read().rstrip("\n"))
t = t.replace("{NTEXT}", ntext).replace("{NCOUNT}", ncount).replace("{AMAX}", amax)
assert not any(x in t for x in ("{TABLE}", "{NTEXT}", "{NCOUNT}", "{AMAX}"))
open(res, "w").write("\n".join(lines[:cut]) + "\n" + t)
print("ok", cut)
