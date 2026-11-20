"""Exploration (unchecked): scan the multipliers j in a range and rank them by the gain per log j.

usage: python3 code/explore_scan.py L base1,base2,... jmin jmax [top]
"""
import sys
from math import log
from cutlib import factor, left_over

L = int(sys.argv[1])
bases = [int(x) for x in sys.argv[2].split(",")]
jmin, jmax = int(sys.argv[3]), int(sys.argv[4])
top = int(sys.argv[5]) if len(sys.argv) > 5 else 25
rows = []
for j in range(jmin, jmax + 1):
    total, left = left_over(L, bases, j)
    phi_ratio = j
    for p in factor(j):
        if L % p:
            phi_ratio = phi_ratio // p * (p - 1)
    f = len(left) / (len(bases) * phi_ratio)
    rate = -log(f) / log(j) if left else 99.0
    rows.append((rate, j, len(left), total, f))
rows.sort(reverse=True)
for rate, j, nl, total, f in rows[:top]:
    print(f"j = {j}: left {nl} of {total}; share left times {f:.4f}; gain per log j {rate:.3f}")
