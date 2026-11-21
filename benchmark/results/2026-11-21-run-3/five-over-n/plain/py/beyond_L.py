"""Session 3: the first numbers beyond L that lie in open classes (n = L + r, r open) - are they solvable?
usage: beyond_L.py [COUNT]   (run in py/; needs uncovered.txt)
"""
import sys

from solve_small import solve

L = 774761126061499176600
count = int(sys.argv[1]) if len(sys.argv) > 1 else 5
rs = sorted(int(x) for x in open("uncovered.txt").read().split("\n")[1:] if x.strip())[:count]
for r in rs:
    n, x, y, z, a = solve((L + r, 20000))
    ok = x is not None and 5 * x * y * z == n * (y * z + x * z + x * y)
    print("n = L + %d = %d: a = %s, x = %s, y = %s, z = %s, verified: %s" % (r, n, a, x, y, z, ok))
