#!/usr/bin/env python3
"""Run `lake build` in the Lean project directory, print the last lines, rc and time.

usage: python3 build.py ../lean
"""
import os
import subprocess
import sys
import time

lean = os.path.abspath(sys.argv[1])
t0 = time.time()
r = subprocess.run(["lake", "build"], cwd=lean, capture_output=True, text=True)
out = (r.stdout + r.stderr).strip().splitlines()
print("\n".join(out[-6:]))
print("lake rc", r.returncode, "seconds %.1f" % (time.time() - t0),
      "warnings:", sum("warning" in x for x in out), "errors:", sum("error" in x for x in out))
