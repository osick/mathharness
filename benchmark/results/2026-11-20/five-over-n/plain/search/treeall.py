"""Run tree.py for several classes in parallel.  Usage: treeall.py M depth q1,q2,.. tag n0 n0 ..."""
import sys, os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
M, depth, qs, tag = sys.argv[1:5]
procs = []
for n0 in sys.argv[5:]:
    out = open("%s/tmp/tree_%s_%s.log" % (here, tag, n0), "w")
    procs.append(subprocess.Popen([sys.executable, here + "/tree.py", M, n0, depth,
                                   "%s/tmp/tree_%s_%s.json" % (here, tag, n0), qs], stdout=out))
for p in procs:
    p.wait()
print("done")
