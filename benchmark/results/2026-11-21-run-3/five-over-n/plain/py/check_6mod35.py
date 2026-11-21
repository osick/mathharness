"""Session 7: numeric check of the remark after Statement 21 (class 6 mod 35).

(1) (n(n+1)(n+14)/70, (n+1)(n+14)/70, (n+14)/5) is a solution in positive integers for all
    n = 35t + 6, t < 2000.
(2) No integer family set with parameters up to BOUND contains 6, 41 and 76 (the proof in
    result.md shows this for all parameters; this is only a sanity test of that proof).

usage: python3 check_6mod35.py [BOUND]
"""
import sys
from fractions import Fraction as Fr

B = int(sys.argv[1]) if len(sys.argv) > 1 else 60
for t in range(2000):
    n = 35 * t + 6
    assert (n * (n + 1) * (n + 14)) % 70 == 0 and ((n + 1) * (n + 14)) % 70 == 0 and (n + 14) % 5 == 0
    x, y, z = n * (n + 1) * (n + 14) // 70, (n + 1) * (n + 14) // 70, (n + 14) // 5
    assert Fr(1, x) + Fr(1, y) + Fr(1, z) == Fr(5, n)
print("(1) ok: polynomial solution on 6 mod 35 for t < 2000")
NS = (6, 41, 76)
bad = []
for p in range(1, B + 1):
    for q in range(1, B + 1):
        for r in range(1, 4 * B + 1):
            # II3 (b,c,d) = (p,q,r)
            m = 5 * p * q * r - 1
            if all((q * n + p) % m == 0 for n in NS):
                bad.append(("II3", p, q, r))
            # I1 / II-abe (a,b,e) = (p,q,r)
            if (p + q) % r == 0:
                if all((n * r + 1) % (5 * p * q) == 0 for n in NS):
                    bad.append(("I1", p, q, r))
                if all((n + r) % (5 * p * q) == 0 for n in NS):
                    bad.append(("II-abe", p, q, r))
            # I2 (b,d,e) = (p,q,r)
            if (5 * p * p * q + 1) % r == 0 and all((n * r + 1) % (5 * p * q) == 0 for n in NS):
                bad.append(("I2", p, q, r))
            # II-bde (b,d,e) = (p,q,r)
            if all((n + r + 5 * p * p * q) % (5 * p * q * r) == 0 for n in NS):
                bad.append(("II-bde", p, q, r))
            # I-bck (b,c,k) = (p,q,r)
            if all((n + r) % (5 * p * q) == 0 and (q + p * n) % r == 0 for n in NS):
                bad.append(("I-bck", p, q, r))
            # I-cdk (c,d,k) = (p,q,r)
            if all((n + r) % (5 * p * q) == 0 and (p + (n + r) // (5 * p * q) * n) % r == 0 for n in NS):
                bad.append(("I-cdk", p, q, r))
print("(2) parameter sets up to %d (third up to %d) containing 6, 41, 76:" % (B, 4 * B), bad)
print("OK" if not bad else "COUNTEREXAMPLE TO THE REMARK")
