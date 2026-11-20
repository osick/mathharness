# Session 7: the three types "q | a" of Statement 15 (Corollary 3) through an integer point P_x.
# Conditions (a = Q*a1, Q >= 2 ANY integer in place of 19^K, gcd(Q, 5uv*a1) = 1):
#   A3: 5fw | a+1, a1 | 1+5f^2 w, Q | x + 5f^2 w
#   B4: 5ew | a+1, a1 | 1+5e^2 w, Q | x^2 + 5e^2 w
#   B1: 5ef | a+1, a1 | e+f,      Q | e + x f
# Exploration only (bounded letters): prints per x the largest Q found and every Q that is a power of 19.
# Run from the project root:  python3 search/explore_qa.py 60
import sys
from math import gcd

B = int(sys.argv[1]) if len(sys.argv) > 1 else 60
XS = list(range(2, 19))


def divisors(n):
    ds = [1]
    p = 2
    while p * p <= n:
        if n % p == 0:
            k = 0
            while n % p == 0:
                n //= p
                k += 1
            ds = [d * p ** i for d in ds for i in range(k + 1)]
        p += 1 if p == 2 else 2
    if n > 1:
        ds = ds + [d * n for d in ds]
    return ds


def ispow19(Q):
    while Q % 19 == 0:
        Q //= 19
    return Q == 1


best = {}
pw = {}


def rec(typ, x, Q, letters):
    key = (typ, x)
    if Q > best.get(key, (0,))[0]:
        best[key] = (Q, letters)
    if ispow19(Q):
        pw.setdefault(key, []).append((Q, letters))


for u in range(1, B + 1):
    for v in range(1, B + 1):
        N = 5 * u * v
        # A3 (f,w) = (u,v) and B4 (e,w) = (u,v): S0 = 1 + 5u^2 v
        S0 = 1 + 5 * u * u * v
        d1 = divisors(S0)
        for typ in ("A3", "B4"):
            for x in XS:
                T = (x if typ == "A3" else x * x) + 5 * u * u * v
                for Q in divisors(T):
                    if Q <= x or gcd(Q, N) != 1:
                        continue
                    for a1 in d1:
                        if gcd(a1, Q) != 1:
                            continue
                        if (Q * a1 + 1) % N == 0:
                            rec(typ, x, Q, (Q * a1, u, v))
        # B1 (e,f) = (u,v)
        d1 = divisors(u + v)
        for x in XS:
            T = u + x * v
            for Q in divisors(T):
                if Q <= x or gcd(Q, N) != 1:
                    continue
                for a1 in d1:
                    if gcd(a1, Q) != 1:
                        continue
                    if (Q * a1 + 1) % N == 0:
                        rec("B1", x, Q, (Q * a1, u, v))
for typ in ("A3", "B4", "B1"):
    print(typ, "letters (a, u, v), small letters <=", B)
    for x in XS:
        key = (typ, x)
        print("  x = %2d  largest Q: %s   powers of 19: %s" % (x, best.get(key), sorted(pw.get(key, []))))
