"""Exhaustive search for family classes that contain a given residue class n0 mod M (gcd(n0, M) = 1).

Usage: python3 exhaust.py M n0,n1,...  [out.json]

A family with fixed letters that is valid for all n = n0 + M k has its two "small" fixed letters (u, v) with
5uv | M (families A1, B1, A3, B3, B4; for B2: 5ft | M), and the third fixed letter is restricted as follows
(n prime to M is used; see result.md, Statement 9a):
  A1 (e,f)=(u,v): a = (e+f)/t is the residue of -n0 mod 5ef  (a <= e+f < 5ef)
  B2 (f,t)=(u,v): e | t+f, s = (t+f)/e is the residue of -1/n0 mod 5ft
  B1 (e,f)=(u,v): a | M, a = -n0 mod 5ef
  A3 (f,w)=(u,v): a | M/(5fw)
  B3 (f,w)=(u,v): a | (M/(5fw)) * (1+5f^2 w), a = -n0 mod 5fw
  B4 (e,w)=(u,v): a | 4M/(5ew), a = -n0 mod 5ew
  A2 (e,w,t): 5ewt - 1 | M
Every candidate is tested on n0 + M k, k = 0..3, with exact arithmetic (search.solution).
"""
import sys, json, random
from math import gcd
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from search import solution


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    while True:
        c = random.randrange(1, n)
        x = y = random.randrange(0, n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d


def factor(n, out=None):
    if out is None:
        out = {}
    if n == 1:
        return out
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    if n == 1:
        return out
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return out
    d = rho(n)
    factor(d, out)
    factor(n // d, out)
    return out


def divisors(n):
    ds = [1]
    for p, k in factor(n).items():
        ds = [d * p ** i for d in ds for i in range(k + 1)]
    return ds


def valid(fam, n0, M):
    for k in range(4):
        n = n0 + M * k
        s = solution(fam, n)
        if s is None:
            return False
        x, y, z = s
        if not (x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)):
            return False
    return True


def search(M, targets):
    N5 = M // 5
    D = divisors(M)
    D5 = divisors(N5)
    pairs = [(u, v) for u in D5 for v in divisors(N5 // u)]
    found = {n0: [] for n0 in targets}
    ncand = 0
    for (u, v) in pairs:
        q = 5 * u * v
        c = M // q
        S = 1 + 5 * u * u * v
        dS = divisors(c * S)
        d2c = divisors(4 * c)
        for n0 in targets:
            cands = []
            a0 = (-n0) % q
            # A1
            if 0 < a0 <= u + v and (u + v) % a0 == 0:
                cands.append(("A1", u, v, (u + v) // a0))
            # B2: (f, t) = (u, v)
            if gcd(n0, q) == 1:
                s0 = (-pow(n0, -1, q)) % q
                if 0 < s0 <= u + v and (u + v) % s0 == 0:
                    cands.append(("B2", (u + v) // s0, u, v))
            for a in D:
                if (a - a0) % q == 0:
                    cands.append(("B1", a, u, v))
                if c % a == 0:
                    cands.append(("A3", a, u, v))
            for a in dS:
                if (a - a0) % q == 0:
                    cands.append(("B3", a, u, v))
            for a in d2c:
                if (a - a0) % q == 0:
                    cands.append(("B4", a, u, v))
            for fam in cands:
                ncand += 1
                if valid(fam, n0, M):
                    found[n0].append(fam)
    # A2
    for m in D:
        if m % 5 != 4:
            continue
        P = (m + 1) // 5
        for e in divisors(P):
            for t in divisors(P // e):
                fam = ("A2", e, P // e // t, t)
                for n0 in targets:
                    ncand += 1
                    if valid(fam, n0, M):
                        found[n0].append(fam)
    return found, ncand, len(pairs)


if __name__ == "__main__":
    M = int(sys.argv[1])
    targets = [int(x) for x in sys.argv[2].split(",")]
    found, ncand, npairs = search(M, targets)
    print("M", M, "pairs (u,v)", npairs, "candidates tested", ncand)
    for n0 in targets:
        print(n0, (n0 % 19, n0 % 23), "families:", len(found[n0]), found[n0][:8])
    if len(sys.argv) > 3:
        json.dump({str(k): v for k, v in found.items()}, open(sys.argv[3], "w"))
