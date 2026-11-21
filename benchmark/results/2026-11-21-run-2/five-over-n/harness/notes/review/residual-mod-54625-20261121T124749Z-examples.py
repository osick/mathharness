"""Referee scratch (residual-mod-54625, 20261121T124749Z).

Explicit instances.  Reads the packet on stdin (through the tables script, whose
checks run again) and then, for the smallest n of the hypothesis that fall under a
row of Table 1, writes down the solution the proof gives,

    x = c1 q s,  y = c1 c2 q,  z = n c2 q s      (5/n = 1/x + 1/y + 1/z),

and checks 5xyz = n(yz + xz + xy) in integers.  Also counts how often each class
modulo lcm(278460, 54625) occurs among the first 30097 numbers n = 1 (mod 278460),
n >= 2 (the range of the brute-force search).
"""
import os
import runpy
from collections import Counter

here = os.path.dirname(os.path.abspath(__file__))
g = runpy.run_path(os.path.join(here, "residual-mod-54625-20261121T124749Z-tables.py"))
ROWS, T2, pev, EXC, TEN, L = g["ROWS"], g["T2"], g["pev"], g["STMT35"], g["TEN_DEP"], g["L"]

print()
print("smallest n >= 2 with n = 1 (mod 278460):", 278461, "-> n mod 54625 =", 278461 % 54625,
      ", n mod 437 =", 278461 % 437, "(in the ten:", 278461 % 437 in TEN, ")")

shown = 0
n = 1
first_by_row = {}
while len(first_by_row) < 24:
    n += 278460
    if n % 54625 in EXC or n % 437 not in TEN:
        continue
    a, b, r = n % 23, n % 19, n % 125
    idx = T2[(a, b, r)]
    row = ROWS[idx]
    W, rho = row["W"], row["rho"]
    assert n % W == rho
    k = n // W
    c1, c2, q, t, s = (pev(row[x], k) for x in ("c1", "c2", "q", "t", "s"))
    assert min(c1, c2, q, s) > 0 and t >= 0
    assert c1 * t == c2 + s and n * t + 1 == 5 * c2 * q * s
    x, y, z = c1 * q * s, c1 * c2 * q, n * c2 * q * s
    assert x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)
    if idx not in first_by_row:
        first_by_row[idx] = n
        if shown < 6:
            shown += 1
            print("n = %d: (a, b, r) = (%d, %d, %d), row %d, k = %d, (x, y, z) = (%d, %d, %d)"
                  % (n, a, b, r, idx, k, x, y, z))
print("every one of the 24 rows was reached by some n of the hypothesis; first n per row:")
print("  ", sorted(first_by_row.items()))

cnt = Counter()
n = 1
for _ in range(30097):
    n += 278460
    cnt[n % L] += 1
assert len(cnt) == 10925
print("first 30097 values n = 1 (mod 278460), n >= 2: last n =", n,
      "; every class mod", L, "occurs at least", min(cnt.values()), "times")
