"""Exploration (not a checked computation): inside what the layers 23 and 19 leave - n = 1 (mod 278460)
with (n mod 23, n mod 19) one of the eighteen pairs of the conjecture residual-19 - which further modulus
q removes the largest part?

For each q put L = 278460 * 437 * q and look at every class r mod L in that set with gcd(r, L) = 1.  A class
counts as covered if code/explore_identities2.find_identity finds a divisor-pair identity with a <= AMAX on
r modulo 278460*q, 278460*23*q, 278460*19*q or L (in this order: the first that works says which of the
residues modulo 23 and 19 the identity needs).  The bound on a makes this a lower bound for what a layer
for q can remove.

Usage: python3 code/explore_residual19.py AMAX q1 q2 ...
"""
import sys
from math import gcd

sys.path.insert(0, "code")
from explore_identities2 import find_identity

L0 = 278460
PAIRS = {(1, 1), (1, 2), (1, 7), (1, 8), (1, 10), (1, 11), (1, 12), (4, 1), (4, 2), (4, 8), (6, 1), (6, 8),
         (6, 10), (6, 11), (6, 12), (12, 1), (12, 8), (12, 11)}


def main():
    amax = int(sys.argv[1])
    for qs in sys.argv[2:]:
        q = int(qs)
        L = L0 * 437 * q
        classes = [r for r in range(1, L, L0) if (r % 23, r % 19) in PAIRS and gcd(r, L) == 1]
        cache = {}
        left = []
        needs = {"q": 0, "23,q": 0, "19,q": 0, "23,19,q": 0}
        for r in classes:
            found = None
            for label, mod in (("q", L0 * q), ("23,q", L0 * 23 * q), ("19,q", L0 * 19 * q), ("23,19,q", L)):
                key = (mod, r % mod)
                if key not in cache:
                    cache[key] = find_identity(r % mod, mod, amax)
                if cache[key] is not None:
                    found = label
                    break
            if found is None:
                left.append(r)
            else:
                needs[found] += 1
        print(f"q = {q}: {len(classes)} coprime classes modulo {L} in the set; "
              f"{len(classes) - len(left)} with an identity (a <= {amax}; residues needed: {needs}); "
              f"{len(left)} left = {len(left) / len(classes):.3f}", flush=True)


if __name__ == "__main__":
    main()
