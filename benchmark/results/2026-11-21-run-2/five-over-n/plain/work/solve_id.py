"""Session 2: TARGETED enumeration of the Id classes anchored at a prime p (p || M), from the analysis in
NOTES.md ("Id sketch"), compared with the brute-force enumeration of reach.py up to Mmax.

Id: X, h, c0, w0 with c0 | 1 + 5 w0 X^2; class c = 5 w0 X h - c0 mod M, M = 5 X h c0 = p * M'.
Anchored (c = 1 mod M') forces: M' = A*B, 5Xh = A*P1, c0 = B*P2, P1*P2 = p, B | X + h, A | B*P2 + 1.
With X + h = B t, m = min(X, h), B P2 + 1 = A s:   5 m (B t - m) s = B p + P1,  m t <= 4p/5,
B <= 4 p^2 + 2 p (generous).

usage: python3 solve_id.py p Mmax
"""
import sys
from math import gcd
import reach

p, Mmax = int(sys.argv[1]), int(sys.argv[2])
sol = {}
for P1, P2 in ((1, p), (p, 1)):
    for m in range(1, 4 * p // 5 + 1):
        for t in range(1, 4 * p // (5 * m) + 1):
            for B in range(1, 4 * p * p + 2 * p + 1):
                if B % p == 0:
                    continue
                m2 = t * B - m
                if m2 < 1:
                    continue
                s, rem = divmod(B * p + P1, 5 * m * m2)
                if rem or s < 1:
                    continue
                A, rem = divmod(B * P2 + 1, s)
                if rem or A % p == 0:
                    continue
                c0 = B * P2
                for X, h in {(m, m2), (m2, m)}:
                    if gcd(c0, 5 * X) != 1:
                        continue
                    w0 = (-pow(5 * X * X, -1, c0)) % c0 if c0 > 1 else 1
                    if w0 == 0:
                        w0 = c0
                    M = 5 * X * h * c0
                    assert M == p * A * B
                    c = (5 * w0 * X * h - c0) % M
                    if (c - 1) % (A * B):
                        continue
                    sol[(M, c)] = (X, h, c0, w0)
print('targeted: %d anchored Id classes at p = %d; largest modulus %d; residues mod p: %s'
      % (len(sol), p, max(M for M, c in sol), sorted({c % p for M, c in sol})))
found = reach.main(p, Mmax)
brute = set()
for (v, r), lst in found.items():
    if v != 1:
        continue
    for mm, fam, par in lst:
        if fam == 'Id':
            X, h, c0, w0 = par
            M = 5 * X * h * c0
            brute.add((M, (5 * w0 * X * h - c0) % M))
tg = {k for k in sol if k[0] <= Mmax}
print('brute force up to %d: %d classes; targeted restricted to that range: %d; equal: %s'
      % (Mmax, len(brute), len(tg), brute == tg))
print('only brute:', sorted(brute - tg)[:10], ' only targeted:', sorted(tg - brute)[:10])
