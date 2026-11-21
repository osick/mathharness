"""Session 2: TARGETED enumeration of the IIb and Ic classes anchored at a prime p (p || M), compared with the
brute-force enumeration of reach.py up to Mmax.  See result.md Statement 10 for the derivation.

Common core (Y stands for Y in IIb and for h in Ic):
  M' = A*B, 5wY = A*P1, (k or c) = B*P2, P1*P2 = p,
  A s = B P2 + 1,   B t = 1 + 5 w Y^2 = 1 + A P1 Y,   e := s t - p Y >= 1,   A e = t + P2,
  D := 5 w e Y - p >= 1,   s D = P1 (e + p Y),   D | P1 (5 w e^2 + p^2),   D | P1 p (1 + 5 w Y^2).
Regions: R1: 5wY <= P1;  R2: 5we <= P1 p;  R3: both larger and (5wY - P1)(5we - P1 p) <= p (5w + P1^2).

usage: python3 solve_iib_ic.py p Mmax
"""
import sys
from math import gcd
import reach

p, Mmax = int(sys.argv[1]), int(sys.argv[2])


def divs(n):
    return reach.small_divisors(n)


cands = set()
for P1, P2 in ((1, p), (p, 1)):
    # R1
    for w in range(1, P1 // 5 + 1):
        for Y in range(1, P1 // (5 * w) + 1):
            for D in divs(P1 * p * (1 + 5 * w * Y * Y)):
                if (D + p) % (5 * w * Y) == 0:
                    cands.add((P1, w, Y, (D + p) // (5 * w * Y)))
    # R2
    for w in range(1, P1 * p // 5 + 1):
        for e in range(1, P1 * p // (5 * w) + 1):
            for D in divs(P1 * (5 * w * e * e + p * p)):
                if (D + p) % (5 * w * e) == 0:
                    cands.add((P1, w, (D + p) // (5 * w * e), e))
    # R3
    for w in range(1, (P1 + P1 * p + p) // 5 + 2):
        lim = p * (5 * w + P1 * P1)
        for Y in range(P1 // (5 * w) + 1, (lim + P1) // (5 * w) + 1):
            f1 = 5 * w * Y - P1
            for e in range(P1 * p // (5 * w) + 1, (lim // f1 + P1 * p) // (5 * w) + 1):
                cands.add((P1, w, Y, e))

iib, ic = {}, {}
for P1, w, Y, e in cands:
    if Y < 1 or e < 1:
        continue
    P2 = p // P1
    D = 5 * w * e * Y - p
    if D < 1 or (P1 * (e + p * Y)) % D:
        continue
    s = P1 * (e + p * Y) // D
    if (5 * w * Y) % P1:
        continue
    A = 5 * w * Y // P1
    if A % p == 0:
        continue
    t = A * e - P2
    if t < 1:
        continue
    B, rem = divmod(A * s - 1, P2)
    if rem or B < 1 or B % p == 0:
        continue
    kc = B * P2
    M = 5 * w * Y * kc
    assert M == p * A * B
    c = (-kc - 5 * w * Y * Y) % M
    if (c - 1) % (A * B) == 0:
        iib[(M, c)] = (w, Y, kc)
    if gcd(kc, 5 * w) == 1:
        for X0 in range(1, kc + 1):
            if (1 + 5 * w * X0 * X0) % kc == 0:
                c = (5 * w * Y * X0 - kc) % M
                if (c - 1) % (A * B) == 0:
                    ic[(M, c)] = (w, Y, kc, X0)

for name, sol in (('IIb', iib), ('Ic', ic)):
    print('targeted %s: %d anchored classes at p = %d; largest modulus %d; residues mod p: %s'
          % (name, len(sol), p, max(M for M, c in sol), sorted({c % p for M, c in sol})))
def factor(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


for name, sol in (('IIb', iib), ('Ic', ic)):
    for (M, c), par in sorted(sol.items()):
        if c % p in (4, 6):
            print('  %s class with residue %d mod %d: M = %d = %d * %d, cofactor = %s, c = %d, parameters %s'
                  % (name, c % p, p, M, p, M // p, factor(M // p), c, par))
found = reach.main(p, Mmax)
for name, sol in (('IIb', iib), ('Ic', ic)):
    brute = set()
    for (v, r), lst in found.items():
        if v != 1:
            continue
        for mm, fam, par in lst:
            if fam != name:
                continue
            if name == 'IIb':
                w, Y, k = par
                M = 5 * w * Y * k
                brute.add((M, (-k - 5 * w * Y * Y) % M))
            else:
                w, h, c0, X0 = par
                M = 5 * w * h * c0
                brute.add((M, (5 * w * h * X0 - c0) % M))
    tg = {k for k in sol if k[0] <= Mmax}
    print('%s: brute force up to %d: %d classes; targeted in that range: %d; equal: %s; only brute: %s; only targeted: %s'
          % (name, Mmax, len(brute), len(tg), brute == tg, sorted(brute - tg)[:6], sorted(tg - brute)[:6]))
