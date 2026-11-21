"""Session 3: distribution of a = 5x - r over the explicit solutions in all_solutions.txt.gz."""
import gzip
from collections import Counter

c = Counter()
with gzip.open("all_solutions.txt.gz", "rt") as f:
    for line in f:
        c[int(line.split()[1])] += 1
tot = sum(c.values())
acc = 0
print("total", tot)
for a in sorted(c):
    acc += c[a]
    if a <= 44 or c[a] == 0 or a == max(c):
        print("a = %3d: %7d  (cumulative %.4f)" % (a, c[a], acc / tot))
