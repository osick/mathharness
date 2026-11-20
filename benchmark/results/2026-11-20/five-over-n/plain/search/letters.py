"""Which primes occur in the small letters of solutions of members of the open classes?

Usage: python3 letters.py L count r1,r2,...
For each class r mod L and its first `count` members n it lists ALL triples (kind, a, u, v) with a < 300,
u, v <= 60 found as in verify_small.py, and counts for every prime q not dividing L in how many members
some solution has all primes of a*u*v inside (primes of L) + {q}  ("one extra prime q suffices").
"""
import sys
from collections import Counter

L = int(sys.argv[1])
count = int(sys.argv[2])
rs = [int(x) for x in sys.argv[3].split(",")]
PL = [p for p in range(2, 100) if L % p == 0]


def extra_primes(m):
    for p in PL:
        while m % p == 0:
            m //= p
    out = set()
    p = 2
    while p * p <= m:
        while m % p == 0:
            out.add(p)
            m //= p
        p += 1
    if m > 1:
        out.add(m)
    return out


def sols(n):
    res = []
    a = (-n) % 5 or 5
    while a < 300:
        X = (n + a) // 5
        sd = [d for d in range(1, 61) if X % d == 0]
        for u in sd:
            for v in sd:
                if (X // u) % v:
                    continue
                big = X // u // v
                if (big + u) % a == 0:
                    res.append(("A", a, u, v))
                if (big + n * u) % a == 0:
                    res.append(("B3", a, u, v))
                if (u + n * big) % a == 0:
                    res.append(("B4", a, u, v))
        a += 5
    return res


for r in rs:
    cnt = Counter()
    none = 0
    for k in range(1, count + 1):
        n = r + L * k
        qs = set()
        for (kind, a, u, v) in sols(n):
            ep = extra_primes(a * u * v)
            if len(ep) == 1:
                qs |= ep
            if len(ep) == 0:
                qs.add(1)
        if not qs:
            none += 1
        for q in qs:
            cnt[q] += 1
    print(r, "members", count, "no small solution with <=1 extra prime:", none, "most frequent extra primes:",
          cnt.most_common(12), flush=True)
