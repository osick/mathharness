"""Wrapper for treesearch.py with restricted primes (the shell here refuses VAR=value prefixes).

Usage: python3 run_ts.py PRIMES START maxdepth K prefix db.pkl [...]
e.g.   python3 run_ts.py 2,3,5,7,11,29,43 11 11 7 ../search/tmp/cov1r ../search/tmp/cov_big1.pkl
"""
import os, sys, runpy
os.environ["PRIMES"] = sys.argv[1]
os.environ["START"] = sys.argv[2]
here = __file__.rsplit("/", 1)[0]
sys.argv = [here + "/treesearch.py"] + sys.argv[3:]
runpy.run_path(here + "/treesearch.py", run_name="__main__")
