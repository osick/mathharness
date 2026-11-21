"""Filter the output of code/explore_support.py: python3 notes/filter_support.py FILE a r25 [maxlen]

Keeps the classes that are compatible with n = a mod 23 and n = r25 mod 25 (parameters are cut off)."""
import re
import sys

path, a, r25 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
cut = int(sys.argv[4]) if len(sys.argv) > 4 else 110
n = 0
for line in open(path):
    m = re.match(r"23-part: (\S+)(?: mod (\d+))?\s+5-part: (\d+) mod (\d+)\s+further: (.*?)\s+W = (\d+)", line)
    if not m:
        continue
    r23, m23, r5, m5 = m.group(1), m.group(2), int(m.group(3)), int(m.group(4))
    if r23 != "-" and int(r23) % 23 != a:
        continue
    if m5 >= 25 and r5 % 25 != r25:
        continue
    n += 1
    print(line.rstrip()[:cut])
print(n, "classes")
