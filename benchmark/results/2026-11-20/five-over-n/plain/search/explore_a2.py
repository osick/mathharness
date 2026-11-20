"""EXPLORATION (session 6, not a proof): A2 classes through an integer core point, any integer Q.

A2 letters (e, w, t), m = 5ewt - 1, class n*t = -e mod m.  Split m = m2 * Q with m2 = gcd(m, e + t).
If Q > 1 and Q | e + x*t for an integer 2 <= x <= 18, the class is n = 1 mod m2, n = x mod Q:
it goes through the point "x at Q, 1 elsewhere" (Q need not be a prime power here).
Prints, per x, the number of such triples and the largest Q, to see whether Q is bounded in terms of x.

    python3 search/explore_a2.py 150
"""
import sys
from math import gcd

R = int(sys.argv[1])
best = {}
cnt = {}
p19 = {}
for e in range(1, R + 1):
    for w in range(1, R + 1):
        for t in range(1, R + 1):
            m = 5 * e * w * t - 1
            m2 = gcd(m, e + t)
            Q = m // m2
            if Q <= 18 or gcd(Q, m2) != 1:
                continue
            x = (-e * pow(t, -1, Q)) % Q
            if 2 <= x <= 18:
                cnt[x] = cnt.get(x, 0) + 1
                if Q > best.get(x, (0,))[0]:
                    best[x] = (Q, (e, w, t), m2)
                Q0 = Q
                while Q0 % 19 == 0:
                    Q0 //= 19
                if Q0 == 1:
                    p19.setdefault(x, []).append((Q, e, w, t))
for x in range(2, 19):
    print("x = %2d: %4d triples, largest Q = %s; Q a power of 19: %s"
          % (x, cnt.get(x, 0), best.get(x), sorted(p19.get(x, []))[:5]))
