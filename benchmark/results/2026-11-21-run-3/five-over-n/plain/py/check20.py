#!/usr/bin/env python3
"""Numeric check of Statement 20(a) (session 5): for gcd(k, 5cd) = 1 and 4 | k the set
{n : n = -k (mod 5cd), n^2 = -5c^2 d (mod k)} is invariant under n -> n + 5cdk/2, every such n
satisfies the hypothesis of family I-cdk (k | c + b n with b = (n + k)/(5cd)) and the triple of
Statement 1 solves 5/n; and 5cdk/2 is the exact period in the examples where the set is not empty
and 16 | k (n + 5cdk/4 is then NOT always in the set)."""
from math import gcd

tested = classes = quarter_fail = 0
for c in range(1, 12):
    for d in range(1, 14):
        for k in range(4, 200, 4):
            if gcd(k, 5 * c * d) != 1:
                continue
            m = 5 * c * d * k // 2
            S = [n for n in range(1, 5 * c * d * k + 1)
                 if (n + k) % (5 * c * d) == 0 and (n * n + 5 * c * c * d) % k == 0]
            tested += 1
            if not S:
                continue
            classes += 1
            Sset = set(S)
            for n in S:
                n2 = n + m if n + m <= 5 * c * d * k else n + m - 5 * c * d * k
                assert n2 in Sset, (c, d, k, n)
                x = (n + k) // 5
                b = x // (c * d)
                assert (n + k) % 5 == 0 and x % (c * d) == 0 and (c + b * n) % k == 0
                s = (c + b * n) // k
                y, z = s * n * x // c, s * x // b
                assert (n * x) % c == 0 and 5 * x * y * z == n * (y * z + x * z + x * y)
            if k % 16 == 0:
                q = 5 * c * d * k // 4
                if any(((n + q - 1) % (5 * c * d * k) + 1) not in Sset for n in S):
                    quarter_fail += 1
print("parameter triples tested:", tested, "with non-empty class:", classes,
      "| 16 | k and period not 5cdk/4:", quarter_fail)
print("Statement 20(a) OK")
