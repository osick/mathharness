#!/usr/bin/env python3
"""waitlog.py SECONDS FILE N [FILE N ..]: block until every FILE holds at least N lines containing 'hits'
(or a Traceback), or until SECONDS have passed; then print the files."""
import sys
import time

limit = float(sys.argv[1])
pairs = [(sys.argv[i], int(sys.argv[i + 1])) for i in range(2, len(sys.argv), 2)]
t0 = time.time()


def state(f):
    try:
        s = open(f).read()
    except OSError:
        return 0, ''
    return (10 ** 6 if 'Traceback' in s else s.count('hits')), s


while time.time() - t0 < limit:
    if all(state(f)[0] >= n for f, n in pairs):
        break
    time.sleep(5)
for f, n in pairs:
    print('==', f)
    print(state(f)[1], end='')
print('waited %.0f s' % (time.time() - t0))
