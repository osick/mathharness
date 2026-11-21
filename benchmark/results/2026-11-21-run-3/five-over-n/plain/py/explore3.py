"""Ratio table for the next factor: explore3.py PREV.json BOUND MINHITS q1,q2,...

Runs step.py for every candidate factor (output to x_try.json, overwritten) and prints, per factor,
open/lifts, the ratio rho and the efficiency log(1/rho)/log(growth of the number of open classes).
"""
import json
import subprocess
import sys
from math import log

prev, bound, minhits = sys.argv[1], sys.argv[2], sys.argv[3]
n0 = len(json.load(open(prev))["todo"])
for q in sys.argv[4].split(","):
    out = subprocess.run([sys.executable, "step.py", prev, q, "x_try.json", bound, minhits, "14"],
                         capture_output=True, text=True).stdout.strip().splitlines()[-1]
    w = out.split()
    opn, lifts, new = int(w[4]), int(w[6]), int(w[10].rstrip(";"))
    rho = opn / lifts
    growth = opn / n0
    eff = log(1 / rho) / log(growth) if growth > 1 else float("inf")
    print("q=%s open %d of %d  rho=%.3f  growth=%.2f  eff=%.3f  new thms %d" % (q, opn, lifts, rho, growth, eff, new),
          flush=True)
