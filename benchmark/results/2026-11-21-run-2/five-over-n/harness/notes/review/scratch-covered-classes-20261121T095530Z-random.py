# Referee scratch (covered-classes, 20261121T095530Z).
# Follow the packet's proof on large random n = 1 mod 60 (where the dependency classes-mod-60 does not apply),
# and on n = 1 mod 420, 5460, 92820 so that the later members of the list 7, 13, 17, 9 are exercised.
import os
import random
import sys

here = os.path.dirname(os.path.abspath(__file__))
sys.argv = ["x", "2000"]
exec(open(os.path.join(here, "scratch-covered-classes-20261121T095530Z-rows.py")).read())

random.seed(20261121)
cnt = {"step2": 0, "step3": 0}
for i in range(200000):
    n = 60 * random.randrange(1, 10**40) + 1
    if n % 278460 == 1:
        continue
    kind, w = follow_proof(n)
    assert kind != "mod60"
    cnt[kind] += 1
    x, y, z = w
    assert x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)
print("random large n = 1 mod 60:", cnt)

for M in (420, 5460, 92820):
    c = 0
    for i in range(100000):
        n = M * random.randrange(1, 10**40) + 1
        if n % 278460 == 1:
            continue
        kind, w = follow_proof(n)
        x, y, z = w
        assert 5 * x * y * z == n * (y * z + x * z + x * y) and min(x, y, z) > 0
        c += 1
    print("n = 1 mod", M, ": checked", c)

# The hypothesis n >= 2 is needed: n = 0 is not 1 mod 278460 and is not solvable (5xyz = 0 has no positive solution).
assert 0 % 278460 != 1
# Smallest n the dependency does not cover, by hand: n = 61 = 35*1 + 26, row p = 7, a = 5.
print("n=61:", follow_proof(61))
print("n=92821 (first n reaching p = 9):", follow_proof(92821))
print("n=5461 (first n reaching p = 17):", follow_proof(5461))
print("n=421 (first n reaching p = 13):", follow_proof(421))
