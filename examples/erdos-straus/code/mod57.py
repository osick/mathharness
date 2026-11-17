"""Exact check of the five identities in blueprint/mod-five-seven.md, and of the residue bookkeeping
behind blueprint/one-mod-24.md. Checks k = 0..20000 for each identity (a sanity check, not the proof)."""
from fractions import Fraction as F
def ok(n, xs):
    return all(x > 0 for x in xs) and sum(F(1, x) for x in xs) == F(4, n)
for k in range(20001):
    n = 40*k+33;  assert ok(n, [10*(k+1), 5*n*(k+1), 2*n*(k+1)])
    n = 168*k+145; assert ok(n, [42*(k+1), 21*n*(k+1), 2*n*(k+1)])
    n = 7*k+3;   assert ok(n, [2*n, 2*k+1, 2*n*(2*k+1)])
    n = 7*k+6;   assert ok(n, [2*n, 2*(k+1), 2*n*(k+1)])
    n = 15*k+7;  assert ok(n, [4*n, 2*(2*k+1), 4*n*(2*k+1)])
left = sorted(r for r in range(840) if r % 24 == 1 and r % 5 in (1, 4) and r % 7 in (1, 2, 4))
assert left == [1, 121, 169, 289, 361, 529], left
print("ok", left)
