"""Search for residue classes r mod M (M | L) solved by the identities keyA / keyB,
then choose a small set of classes covering as many residues coprime to L as possible.

Type A certificate (s,u,v): n = -s mod 5*lcm(u,v), s | u+v.
Type B certificate (s,u,v): n = -s mod 5*lcm(u,v), s | u + n*v.
Usage: python3 search.py L SMAX  -> writes cover_L.json
"""
import sys, json
from math import gcd
from itertools import product

L = int(sys.argv[1]) if len(sys.argv) > 1 else 278460
SMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 400


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def crt(r1, m1, r2, m2):
    g = gcd(m1, m2)
    if (r1 - r2) % g:
        return None
    l = m1 // g * m2
    # solve r1 + m1*t = r2 mod m2
    t = ((r2 - r1) // g * pow(m1 // g, -1, m2 // g)) % (m2 // g) if m2 // g > 1 else 0
    return ((r1 + m1 * t) % l, l)


assert L % 5 == 0
D = divisors(L // 5)
Dlist = divisors(L)
Dset = set(Dlist)
cands = {}  # (M, r) -> certificate
for u in D:
    for v in D:
        luv = u * v // gcd(u, v)
        M1 = 5 * luv
        if M1 not in Dset:
            continue
        # type A
        if u <= v:
            for s in divisors(u + v):
                r = (-s) % M1
                if gcd(r, M1) != 1:
                    continue
                cands.setdefault((M1, r), ("A", s, u, v))
        # type B: s | u + n v, n = -s mod 5 lcm(u,v)
        guv = gcd(u, v)
        Slist = sorted(set(g0 * s0 for g0 in divisors(guv) for s0 in Dlist if g0 * s0 <= SMAX))
        for s in Slist:
            g = gcd(s, v)
            if u % g:
                continue
            s2 = s // g
            r2 = (-(u // g) * pow(v // g, -1, s2)) % s2 if s2 > 1 else 0
            c = crt((-s) % M1, M1, r2, s2)
            if c is None:
                continue
            r, M = c
            if M not in Dset or gcd(r, M) != 1:
                continue
            cands.setdefault((M, r), ("B", s, u, v))

print("candidates", len(cands), file=sys.stderr)
cop = [r for r in range(L) if gcd(r, L) == 1]
uncovered = set(cop)
# greedy by modulus: smaller moduli first; take a class only if it covers something new
chosen = []
byM = {}
for (M, r), c in cands.items():
    byM.setdefault(M, []).append((r, c))
for M in sorted(byM):
    cls = {}
    for r in uncovered:
        cls.setdefault(r % M, []).append(r)
    for r, c in sorted(byM[M]):
        if r in cls and cls[r]:
            # only take if every... (class r mod M is solved entirely; take if anything new)
            chosen.append((M, r, c))
            for t in cls[r]:
                uncovered.discard(t)
            cls[r] = []
print("chosen", len(chosen), "uncovered coprime", len(uncovered), "of", len(cop), file=sys.stderr)
print("uncovered sample", sorted(uncovered)[:40], file=sys.stderr)
json.dump({"L": L, "chosen": chosen, "uncovered": sorted(uncovered)}, open(f"cover_{L}.json", "w"))
