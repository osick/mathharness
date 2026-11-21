#!/usr/bin/env python3
"""Run `lake env lean FILE` in the lean directory and print wall time and peak memory.
usage: python3 mem_time.py ../lean FiveOverN/Sieve.lean"""
import resource
import subprocess
import sys
import time

t0 = time.time()
r = subprocess.run(['lake', 'env', 'lean', sys.argv[2]], cwd=sys.argv[1], capture_output=True, text=True)
out = (r.stdout + r.stderr).strip()
print(out[-600:])
print('rc', r.returncode, 'seconds %.0f' % (time.time() - t0),
      'peak RSS of children (MB) %.0f' % (resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024))
