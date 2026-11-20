# Session 7: independent re-computation of the headline shares.
# Reads the theorem names mod_M_r from the Lean files (nothing else), sieves all residues mod L.
# Run from the project root:  python3 search/headline7.py
import re, sys, os
from math import gcd

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lean", "FiveOverN")
thms = set()
for fn in sorted(os.listdir(root)):
    if fn.endswith(".lean"):
        txt = open(os.path.join(root, fn)).read()
        for M, r in re.findall(r"^theorem mod_(\d+)_(\d+)\b", txt, flags=re.M):
            thms.add((int(M), int(r)))
L = 1
for M, r in thms:
    L = L * M // gcd(L, M)
print("theorems", len(thms), "L", L)
cov = bytearray(L)
for M, r in sorted(thms):
    assert 0 <= r < M
    cnt = len(range(r, L, M))
    cov[r::M] = b"\x01" * cnt
unc = [i for i in range(L) if not cov[i]] if L < 10**7 else None
if unc is None:
    unc = []
    pos = cov.find(b"\x00")
    while pos != -1:
        unc.append(pos)
        pos = cov.find(b"\x00", pos + 1)
print("uncovered residues:", len(unc), unc)
print("share of all classes covered: %d / %d = %.10f" % (L - len(unc), L, (L - len(unc)) / L))
# classes coprime to L
primes = []
x = L
p = 2
while p * p <= x:
    if x % p == 0:
        primes.append(p)
        while x % p == 0:
            x //= p
    p += 1
if x > 1:
    primes.append(x)
phi = L
for p in primes:
    phi = phi // p * (p - 1)
uc = [u for u in unc if gcd(u, L) == 1]
print("primes of L:", primes, "phi(L) =", phi)
print("uncovered coprime classes:", len(uc), uc)
print("share of coprime classes covered: %d / %d = %.10f" % (phi - len(uc), phi, (phi - len(uc)) / phi))
print("residues (mod 278460, mod 19, mod 23):", [(u % 278460, u % 19, u % 23) for u in unc])
