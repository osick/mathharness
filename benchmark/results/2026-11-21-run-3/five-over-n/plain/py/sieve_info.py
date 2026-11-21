#!/usr/bin/env python3
"""Print, for every list open_m in a generated Sieve file (given in chunks open_m_k): m, the number
of entries, how many are coprime to m, phi(m), the smallest entries.
usage: python3 sieve_info.py ../lean [FILE]     (default FILE: ../lean/FiveOverN/Sieve.lean)"""
import re
import sys
import os
from math import gcd


def phi(n):
    r, p, x = n, 2, n
    while p * p <= x:
        if x % p == 0:
            r = r // p * (p - 1)
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        r = r // x * (x - 1)
    return r


path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(sys.argv[1], 'FiveOverN', 'Sieve.lean')
s = open(path).read()
lists = {}
for mm in re.finditer(r'^def open_(\d+)_(\d+) : List Nat := \[([0-9, ]*)\]', s, re.M):
    lists.setdefault(int(mm.group(1)), []).extend(int(x) for x in mm.group(3).split(','))
for m in sorted(lists):
    lst = lists[m]
    assert lst == sorted(lst) and len(set(lst)) == len(lst) and all(x < m for x in lst)
    cop = sum(1 for x in lst if gcd(x, m) == 1)
    print(m, 'open', len(lst), 'coprime', cop, 'phi', phi(m), 'share %.3e' % (cop / phi(m)),
          'of all %.3e' % (len(lst) / m), 'smallest', lst[:4])
