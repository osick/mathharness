"""Referee check for cover-608435100: every arithmetic entry of the last table of the proof,
read from the blueprint text itself (so that typing errors of mine cannot hide one of its)."""
import re
import sys

s = open(sys.argv[1]).read()
D = re.escape("$")
row = re.compile(
    r"\|\s*" + D + r"(\d+)" + D + r"\s*\|\s*" + D + r"(\d+)" + D + r"\s*\|\s*" + D + r"(\d+)" + D
    + r"\s*\|\s*" + D + r"(\d+)" + D + r"\s*\|\s*" + D + r"19 \\cdot (\d+) \+ (\d+)" + D
    + r"\s*\|([^\n]*)")
n = nex = 0
seen = set()
for m in row.finditer(s):
    b, i, v, rho, q, i2 = map(int, m.groups()[:6])
    rest = m.group(7)
    assert rho == b + 32022900 * v == 19 * q + i2 and i == i2 and 0 <= v <= 18, m.group(0)
    mm = re.search(r"\\rho = (\d+) \\cdot (\d+) \+ (\d+)", rest)
    if mm:
        M, Q, r = map(int, mm.groups())
        assert rho == M * Q + r and 0 <= r < M and 608435100 % M == 0, m.group(0)
        assert ("$%d \\bmod %d$" % (r, M)) in rest, m.group(0)
    else:
        assert "excluded" in rest, m.group(0)
        nex += 1
    seen.add((b, i))
    n += 1
assert n == 30 and nex == 15 and len(seen) == 30
print(n, "rows of the last table verified from the blueprint text;", nex, "excluded")
