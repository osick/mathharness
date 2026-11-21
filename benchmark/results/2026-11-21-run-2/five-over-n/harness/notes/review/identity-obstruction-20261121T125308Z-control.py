#!/usr/bin/env python3
"""Referee scratch for `identity-obstruction` (report 20261121T125308Z): controls.

1. Self-test of the Sturm root count used by the search script.
2. Negative control for Step 2: the same enumeration WITHOUT the hypothesis that
   y and z are positive for large k.  If the test of Step 2 has teeth, solutions
   with a real root of x*y*z in the region n > 0 must now show up.
3. Negative control for (b): solutions for the class of 1 that satisfy everything
   except integrality at all large k do exist; they are listed with the first
   integer k >= 0 at which a value is not an integer.
4. 1 is not solvable, 2..60 are (brute force), so (b) is exactly "1 is in no
   class with an identity".
"""
import importlib.util
import os
from fractions import Fraction as F

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "search", os.path.join(here, "identity-obstruction-20261121T125308Z-search.py"))
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

# 1. Sturm self-test
p = S.mul([F(-1), F(1)], [F(-2), F(1)])           # (k-1)(k-2)
assert S.roots_right_of(p, F(0)) == 2
assert S.roots_right_of(p, F(1)) == 1             # open at the left end
assert S.roots_right_of(p, F(2)) == 0
p = S.mul(p, [F(-2), F(1)])                       # (k-1)(k-2)^2, a double root
assert S.roots_right_of(p, F(0)) == 2 and S.roots_right_of(p, F(3, 2)) == 1
assert S.roots_right_of([F(1), F(0), F(1)], F(-100)) == 0   # k^2 + 1
assert S.roots_right_of([F(7)], F(0)) == 0
print("1. Sturm self-test passed")


def solutions_any_sign(W, rho, a, b):
    """As S.solutions, forced c only, but y, z of either sign at infinity."""
    n = [F(rho), F(W)]
    x = [F(b), F(a)]
    p = S.sub(S.scale(5, x), n)
    if len(p) != 2:
        return
    q = S.mul(n, x)
    q2 = S.mul(q, q)
    nh = [F(rho, W), F(1)]
    xh = [F(b, a), F(1)]
    if nh == xh:
        return
    k0 = -p[0] / p[1]
    for i in range(3):
        for j in range(3):
            D = [F(1)]
            for _ in range(i):
                D = S.mul(D, nh)
            for _ in range(j):
                D = S.mul(D, xh)
            E, rem = S.divmod_(q2, D)
            assert not rem
            Dk, qk = S.ev(D, k0), S.ev(q, k0)
            if Dk == 0 or qk == 0:
                continue
            c = -qk / Dk
            y, r1 = S.divmod_(S.add(q, S.scale(c, D)), p)
            z, r2 = S.divmod_(S.add(q, S.scale(1 / c, E)), p)
            if r1 or r2 or not y or not z:
                continue
            lhs = S.scale(5, S.mul(x, S.mul(y, z)))
            rhs = S.mul(n, S.add(S.mul(y, z), S.add(S.mul(x, z), S.mul(x, y))))
            assert lhs == rhs
            yield n, x, y, z


# 2. negative control for Step 2
pos = neg = pos_bad = neg_bad = 0
for W in range(1, 7):
    for rho in range(W):
        for a in range(1, 2 * W + 1):
            for b in range(-6, 7):
                for n, x, y, z in solutions_any_sign(W, rho, a, b):
                    positive = x[-1] > 0 and y[-1] > 0 and z[-1] > 0
                    bad = S.roots_right_of(S.mul(x, S.mul(y, z)), F(-rho, W)) != 0
                    if positive:
                        pos += 1
                        pos_bad += bad
                    else:
                        neg += 1
                        neg_bad += bad
print(f"2. all three positive at infinity: {pos} solutions, {pos_bad} with a root where n > 0")
print(f"   not all positive at infinity:   {neg} solutions, {neg_bad} with a root where n > 0")
assert pos_bad == 0 and neg_bad > 0

# 3. negative control for (b): class of 1, integrality dropped
shown = 0
total = 0
for W in range(2, 11):
    rho = 1
    for a in range(-(-W // 5), (3 * W) // 5 + 1):
        if a < 1:
            continue
        for b in range(-5, 6):
            for n, x, y, z in S.solutions(W, rho, a, b, []):
                total += 1
                assert not (S.integer_valued(y) and S.integer_valued(z))
                # (a)'s positivity still holds at k = 0 (n = 1); integrality must fail there
                vals = [S.ev(f, F(0)) for f in (x, y, z)]
                assert all(v > 0 for v in vals)
                assert not all(v.denominator == 1 for v in vals)
                if shown < 4:
                    shown += 1
                    print("   e.g. W =", W, " x, y, z at k = 0:", [str(v) for v in vals])
print(f"3. class of 1, W <= 10: {total} rational solutions positive at infinity; "
      "none is integer valued, each has a non-integer value at k = 0 (n = 1)")


# 4. brute force solvability of small n
def solvable(n):
    # x <= y <= z, 1/x < 5/n <= 3/x
    x = n // 5 + 1
    while 5 * x <= 3 * n:
        # 1/y + 1/z = (5x - n)/(n x) = P/Q
        P, Q = 5 * x - n, n * x
        y = max(x, Q // P + 1)
        while P * y <= 2 * Q:
            num, den = Q * y, P * y - Q
            if den > 0 and num % den == 0:
                return True
            y += 1
        x += 1
    return False


uns = [n for n in range(1, 61) if not solvable(n)]
print("4. unsolvable n in 1..60:", uns)
assert uns == [1]
