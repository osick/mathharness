"""Explore how the uncovered share changes with the modulus.

Usage: python3 explore.py BASE k1 k2 ...     -> runs the search for M = BASE*k
"""
import sys, time
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from search import candidates, cover, PRIMES


def phi(M):
    r = M
    for p in range(2, 200):
        if M % p == 0 and all(p % q for q in range(2, p)):
            r = r // p * (p - 1)
    return r


base = int(sys.argv[1])
for arg in sys.argv[2:]:
    M = base * int(arg)
    t = time.time()
    c = candidates(M)
    final, unc = cover(M, c)
    print("k", arg, "M", M, "cands", len(c), "chosen", len(final), "unc", len(unc), "phi", phi(M),
          "share unc among coprime %.3e" % (len(unc) / phi(M)), "t=%.1f" % (time.time() - t), flush=True)
