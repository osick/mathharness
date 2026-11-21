"""Referee scratch (residual-mod-29): the rows claim more than the statement needs, namely that
EVERY n = W k + rho (k >= 0) is solvable, whether or not n is 1 modulo 278460.  Try to break that
with the table-free divisor search of the other scratch file, on the small members of each
progression, and on the multiples of 29.  Also look at the class itself for the excluded residues,
to see that the exclusion is not hiding an inconsistency (they are merely not claimed).
"""
import importlib.util
import os

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "search", os.path.join(here, "scratch-residual-mod-29-20261121T131341Z-search.py"))
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

PROGS = [(290, 61), (6090, 3571), (435, 181), (29, 9), (435, 271), (870, 331), (29, 13), (29, 14),
         (145, 16), (870, 481), (29, 19), (174, 49), (29, 23), (29, 24), (435, 286), (29, 26),
         (29, 27), (29, 28), (29, 0)]

bad = []
total = 0
for W, rho in PROGS:
    for k in range(0, 300):
        n = W * k + rho
        if n < 2:
            continue
        total += 1
        # exhaustive in x: every x with n/5 < x <= 3n/5 is tried
        if S.search(n, 10**9) is None:
            bad.append(n)
print("members of the 19 progressions tested (exhaustive search in x):", total)
print("without a solution:", bad)

# first member of the class in each residue class modulo 29 (0..28)
first = {}
n = 1
while len(first) < 29:
    n += S.M
    first.setdefault(n % 29, n)
print("first member of the class 1 mod 278460 in each residue modulo 29:")
for a in sorted(first):
    tag = "excluded (not claimed)" if a in S.EXCL else "claimed"
    print("  a = %2d  n = %9d  %s" % (a, first[a], tag))
