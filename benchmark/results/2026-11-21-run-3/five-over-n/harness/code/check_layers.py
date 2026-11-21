"""Exploration: which of the listed identity classes (notes/minimal_classes_278460.txt, plus the
class 91 mod 255 found with a = 929) does each layer statement of the route need, and do they
cover the layer's hypothesis?

A layer is a set of residues modulo 278460; a listed class (M, r) may be used for a layer only if
its modulus M divides the layer's modulus bound (so that the layer can be proved from classes whose
moduli involve only the primes of that layer).
"""
from math import gcd

L = 278460

classes = []
with open("notes/minimal_classes_278460.txt") as f:
    for line in f:
        parts = line.split(None, 2)
        classes.append((int(parts[0]), int(parts[1]), parts[2].strip()))
classes.append((255, 91, "a=929, x=(n+929)/5, d1=x/51, d2=51*n"))

layers = {
    # name: (predicate on residue c mod L, modulus that the classes used may divide,
    #        prime that the modulus of a class used must contain; 1 = no condition)
    "layer-36": (lambda c: c % 5 == 1 and gcd(c, 6) == 1 and c % 36 != 1, 180, 1),
    "layer-7": (lambda c: c % 10 == 1 and c % 7 not in (0, 1), 7 * 180, 7),
    "layer-13": (lambda c: c % 210 == 1 and c % 13 not in (0, 1), 13 * 7 * 180, 13),
    "layer-17": (lambda c: c % 210 == 1 and c % 17 not in (0, 1), L, 17),
}

for name, (pred, bound, prime) in layers.items():
    usable = [(M, r, d) for (M, r, d) in classes if bound % M == 0 and M % prime == 0]
    needed = set()
    missing = []
    total = 0
    for c in range(L):
        if not pred(c):
            continue
        total += 1
        hit = [(M, r) for (M, r, d) in usable if c % M == r]
        if not hit:
            missing.append(c)
        else:
            needed.add(min(hit))
    print(f"{name}: {total} residues mod {L}, missing {len(missing)} {missing[:10]}")
    for (M, r) in sorted(needed):
        d = [d for (M2, r2, d) in classes if (M2, r2) == (M, r)][0]
        print(f"    {M:6d} {r:6d}  {d}")
