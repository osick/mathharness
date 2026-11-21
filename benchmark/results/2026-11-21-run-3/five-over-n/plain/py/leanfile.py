#!/usr/bin/env python3
"""Run `lake env lean FILE` from the Lean project directory (FILE may live in py/), print rc and time.

usage: python3 leanfile.py ../lean FILE.lean
"""
import os
import subprocess
import sys
import time

lean = os.path.abspath(sys.argv[1])
f = os.path.abspath(sys.argv[2])
t0 = time.time()
r = subprocess.run(["lake", "env", "lean", f], cwd=lean, capture_output=True, text=True)
print((r.stdout + r.stderr)[:3000])
print("lean rc", r.returncode, "seconds %.1f" % (time.time() - t0))
