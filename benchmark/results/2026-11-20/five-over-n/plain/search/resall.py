"""Run rescover.py for several Q using the pickles in search/tmp (bound B).  Usage: resall.py B Q1 Q2 ..."""
import sys, os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
B = sys.argv[1]
for q in sys.argv[2:]:
    pk = "%s/tmp/c_%s_B%s.pkl" % (here, q, B)
    if not os.path.exists(pk):
        print("Q", q, "no pickle yet")
        continue
    out = subprocess.run([sys.executable, here + "/rescover.py", q, "%s/tmp/cover_res_%s.json" % (here, q), pk],
                         capture_output=True, text=True)
    lines = out.stdout.splitlines()
    print(" | ".join(lines[:2]) if lines else out.stderr[-300:], flush=True)
