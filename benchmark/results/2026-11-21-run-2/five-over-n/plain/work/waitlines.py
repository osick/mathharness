#!/usr/bin/env python3
"""waitlines.py SECONDS FILE N: block until FILE has at least N lines (or holds a Traceback), or SECONDS passed."""
import sys
import time

limit, f, n = float(sys.argv[1]), sys.argv[2], int(sys.argv[3])
t0 = time.time()
while time.time() - t0 < limit:
    try:
        s = open(f).read()
    except OSError:
        s = ''
    if 'Traceback' in s or s.count('\n') >= n:
        break
    time.sleep(2)
print('%d lines after %.0f s' % (s.count('\n'), time.time() - t0))
