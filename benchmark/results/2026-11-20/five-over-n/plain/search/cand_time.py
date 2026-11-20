"""Enumerate the candidate classes for M with bound B and pickle them.

Usage: python3 cand_time.py M B out.pkl
"""
import sys, time, pickle
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from search import candidates

M = int(sys.argv[1])
B = int(sys.argv[2])
t = time.time()
c = candidates(M, B)
print("M", M, "B", B, "cands", len(c), "t=%.1f" % (time.time() - t), flush=True)
pickle.dump(c, open(sys.argv[3], "wb"))
