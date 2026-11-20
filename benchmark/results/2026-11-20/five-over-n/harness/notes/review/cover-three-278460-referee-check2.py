"""Referee scratch check 2 for cover-three-278460: Step 1 in general, the 36 residues directly, the Lean lists."""
import random
import re
import sys
from fractions import Fraction

L = 278460
E = [1, 13861, 22681, 25201, 32761, 46621, 47881, 64261, 65521, 71821, 88201, 90721, 97021,
     98281, 107101, 114661, 120961, 128521, 129781, 131041, 139861, 153721, 161281, 162541, 163801,
     172621, 194041, 195301, 196561, 219241, 221761, 228061, 235621, 238141, 243181, 259561, 260821,
     262081, 270901]
EXCL = {1, 98281, 114661}


def step1(b, d, m, k, n):
    """The construction of Step 1, from first principles. Returns (x, y, z)."""
    assert m * k == 5 * b * b * d + 1 and n >= 1 and (n + m) % (5 * b * d) == 0
    c = (n + m) // (5 * b * d)
    assert c >= 1
    a = c * k - b
    assert a >= 1, (b, d, m, k, n)
    assert a + b == c * k and n * k + 1 == 5 * a * b * d
    return a * b * d * n, a * c * d, b * c * d


# Step 1 for random parameters, including the smallest n of each class and extreme factorisations m = 1, k = 1.
random.seed(1)
cnt = 0
for _ in range(20000):
    b = random.randint(1, 40)
    d = random.randint(1, 40)
    N = 5 * b * b * d + 1
    divs = [m for m in range(1, N + 1) if N % m == 0] if N < 5000 else [1, N]
    m = random.choice(divs)
    k = N // m
    M = 5 * b * d
    r = (-m) % M
    for n in [r if r >= 1 else M, r + M, r + M * random.randint(2, 1000)]:
        x, y, z = step1(b, d, m, k, n)
        assert min(x, y, z) >= 1
        assert Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
        cnt += 1
print("Step 1: random instances verified:", cnt)

# the 36 residues, directly: n = e + L j must be in a class -m mod 5bd of one of the five factorisations
facts = [(13, 2, 19, 89), (26, 1, 49, 69), (17, 2, 49, 59), (51, 1, 14, 929), (17, 6, 29, 299)]
pairs = []
for b, d, p, q in facts:
    assert p * q == 5 * b * b * d + 1
    pairs += [(b, d, p, q), (b, d, q, p)]  # (b, d, m, k)
for e in E:
    if e in EXCL:
        continue
    for j in list(range(0, 30)) + [10**6, 10**9 + 7]:
        n = e + L * j
        hit = [(b, d, m, k) for (b, d, m, k) in pairs if (n + m) % (5 * b * d) == 0]
        assert hit, n
        for b, d, m, k in hit:
            x, y, z = step1(b, d, m, k, n)
            assert Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
print("36 residues: explicit solutions verified for n = e + L j")
for e in sorted(EXCL):
    assert not [1 for (b, d, m, k) in pairs if (e + m) % (5 * b * d) == 0]
print("the three excluded residues are in none of the ten classes (as expected)")

# The Lean sources: the residues in the hypotheses of cover_278460, and the dispatch in cover_278460_three.
base = sys.argv[1]
src = open(base + "/Classes278460.lean").read()
line = [l for l in src.splitlines() if l.startswith("theorem cover_278460 ")][0]
lean_E = [int(v) for v in re.findall(r"n % 278460 ≠ (\d+)", line)]
assert lean_E == E, "Lean cover_278460 hypotheses differ from E1"
print("Lean cover_278460: its 39 excluded residues are exactly E1")
src3 = open(base + "/Three278460.lean").read()
disp = re.findall(r"by_cases g\d+ : n % 278460 = (\d+)\n  · exact mod_(\d+)_(\d+) n hn", src3)
assert len(disp) == 36 and sorted(int(e) for e, _, _ in disp) == sorted(set(E) - EXCL)
for e, M, r in disp:
    assert int(e) % int(M) == int(r) and L % int(M) == 0
print("Lean cover_278460_three: 36 case splits, each residue sent to a class that contains it")
