"""Exploration (unchecked): family classes that are 1 modulo every prime power of their modulus except at 5 and 23.

Usage: python3 code/explore_support.py SIZE

A family class rho mod W (code/famlib.py) is listed if rho = 1 modulo p^v for every prime power p^v || W
with p not in {5, 23}, and rho = 1 mod 5.  Such a class contains the "all ones" subclass of
   n = rho mod 5^a,  n = rho mod 23^b,  n = 1 modulo everything else,
whatever further primes divide W.  The parameters are searched in boxes whose size grows with SIZE; this is
a search, not a classification.  Output: one line per class, sorted by (23-part, 5-part).
"""
import sys
from math import gcd

from famlib import factorize, valid
from solver import divs, mk_A, mk_A1, mk_A2, mk_A3, mk_B, mk_B1, mk_B2

FOUND = {}


def strip(n, p):
    while n % p == 0:
        n //= p
    return n


def ppart(n, p):
    pk = 1
    while n % p == 0:
        n //= p
        pk *= p
    return pk


def compat(W, rho):
    if W % 5 == 0 and rho % 5 != 1:
        return False
    r = W // gcd(W, rho - 1)
    return strip(strip(r, 5), 23) == 1


def take(cand):
    typ, W, rho, P, tag = cand
    if (W, rho) in FOUND or not compat(W, rho):
        return
    if not valid(typ, W, rho, P):
        return
    FOUND[(W, rho)] = (typ, P, tag)


def ones(n):
    return strip(strip(n, 5), 23)


def run(size):
    C = 40 * size
    # B'': W = 5 c1 q e, rho = -5 c1^2 q - e;  e = 23^d E with E | 5 c1^2 q + 1
    # A (c = c1 here): W = 5 c q, u | 5 c^2 q + 1, rho = -u
    for c1 in range(1, C + 1):
        for q in range(1, max(2, (4 * C) // c1) + 1):
            w = 5 * c1 * c1 * q + 1
            W0 = 5 * c1 * q
            A = ones(c1 * q)
            dw = divs(w)
            for u in dw:
                if (u + 1) % A == 0:
                    take(mk_A(W0, (-u) % W0, c1, q, u, w // u))
            for E in dw:
                for d in (1, 23, 529):
                    e = d * E
                    if (e + 1) % A:
                        continue
                    W = W0 * e
                    take(mk_B2(W, (-5 * c1 * c1 * q - e) % W, c1, q, e))
    # A': W = 5 c s, t | c + s, rho = -1/t;   B: W = 5 c1 c2, u | c1 + c2, rho = -u
    N = 2000 * size
    for c in range(1, N + 1):
        for s in range(c, N // c + 1):
            W = 5 * c * s
            A = ones(c * s)
            for t in divs(c + s):
                if (t + 1) % A == 0:
                    take(mk_B(W, (-t) % W, c, s, t))
                    if gcd(t, W) == 1:
                        rho = (-pow(t, -1, W)) % W
                        take(mk_A1(W, rho, c, s, t))
                        take(mk_A1(W, rho, s, c, t))
    # B': W = 5 c1 q s - 1, rho = -5 c1^2 q
    N = 3000 * size
    for c1 in range(1, N + 1):
        for q in range(1, N // c1 + 1):
            for s in range(1, N // (c1 * q) + 1):
                W = 5 * c1 * q * s - 1
                rho = (-5 * c1 * c1 * q) % W
                if compat(W, rho):
                    take(mk_B1(W, rho, c1, s, q))
    # A'', A''': W = 5 c1 o e;  ones(c1 o) | e + 1;  A'': e | 1 + 5 o z^2, rho = 5 c1 o z - e;
    #                                               A''': 5 o^2 z = -1 mod e,  rho = 5 c1 o z - e
    EMAX = 3000 * size
    for e in range(2, EMAX + 1):
        if e % 5 == 0:
            continue
        de1 = divs(e + 1)
        for o in range(1, 6 * size + 1):
            if gcd(5 * o, e) != 1 or (e + 1) % ones(o):
                continue
            z3 = (-pow(5 * o * o, -1, e)) % e
            z2s = [z for z in range(e) if (5 * o * z * z + 1) % e == 0] if e <= 400 * size else []
            for d in de1:
                if (e + 1) % (d * ones(o)):
                    continue
                for i in (1, 5, 25, 125):
                    for j in (1, 23):
                        c1 = d * i * j
                        if (e + 1) % ones(c1 * o):
                            continue
                        W = 5 * c1 * o * e
                        take(mk_A3(W, (5 * c1 * o * z3 - e) % W, c1, o, e))
                        for z in z2s:
                            take(mk_A2(W, (5 * c1 * o * z - e) % W, c1, o, e))


def show(out=sys.stdout):
    def print(*a):
        out.write(" ".join(str(v) for v in a) + "\n")
    rows = []
    for (W, rho), (typ, P, tag) in FOUND.items():
        p5, p23 = ppart(W, 5), ppart(W, 23)
        g = W // (p5 * p23)
        fac = sorted(factorize(g).items())
        extra = [(p, k) for p, k in fac if p not in (2, 3, 7, 13, 17) or
                 (p == 2 and k > 2) or (p == 3 and k > 2) or (p in (7, 13, 17) and k > 1)]
        rows.append((rho % p23 if p23 > 1 else -1, p23, rho % p5, p5, extra, W, rho, tag, P))
    rows.sort(key=lambda r: (r[1], r[0], r[3], r[2], r[5]))
    for r23, p23, r5, p5, extra, W, rho, tag, P in rows:
        print("23-part: %s   5-part: %d mod %d   further: %s   W = %d  rho = %d  %s %s" % (
            "%d mod %d" % (r23, p23) if p23 > 1 else "-", r5, p5,
            " ".join("%d^%d" % pk if pk[1] > 1 else str(pk[0]) for pk in extra) or "-", W, rho, tag, P))
    print("%d classes" % len(rows))


if __name__ == "__main__":
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    if len(sys.argv) > 2:
        with open(sys.argv[2], "w") as f:
            show(f)
        print("%d classes written to %s" % (len(FOUND), sys.argv[2]))
    else:
        show()
