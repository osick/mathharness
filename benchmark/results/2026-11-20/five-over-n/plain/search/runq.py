"""Run the candidate search for M = 278460*Q for several Q in parallel; pickles go to search/tmp/.

Usage: python3 runq.py B Q1 Q2 ...
"""
import sys, os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs(here + "/tmp", exist_ok=True)
B = sys.argv[1]
procs = []
for q in sys.argv[2:]:
    M = 278460 * int(q)
    out = "%s/tmp/c_%s_B%s.pkl" % (here, q, B)
    if os.path.exists(out):
        continue
    procs.append(subprocess.Popen([sys.executable, here + "/cand_time.py", str(M), B, out]))
for p in procs:
    p.wait()
