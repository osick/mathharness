"""Exploration (not a checked computation): inside what the layer 23 leaves - n = 1 (mod 278460) and
n = 1, 4, 6 or 12 (mod 23) - which further modulus q removes the largest part?

For each q put L = 6404580 * q and look at every class r mod L in that set with gcd(r, L) = 1.  A class
counts as covered if code/explore_identities2.find_identity finds a divisor-pair identity on r mod L with
a <= AMAX, or if its residue modulo 278460 * q alone already has one (then the layer for q does not need
the residue modulo 23).

Usage: python3 code/explore_residual23.py AMAX q1 q2 ...
"""
import sys
from math import gcd

sys.path.insert(0, "code")
from explore_identities2 import find_identity

L0 = 278460
L23 = L0 * 23
KEEP = (1, 4, 6, 12)


def main():
    amax = int(sys.argv[1])
    for qs in sys.argv[2:]:
        q = int(qs)
        L = L23 * q
        classes = [r for r in range(1, L, L0) if r % 23 in KEEP and gcd(r, L) == 1]
        base = {}
        left = []
        only_with_23 = 0
        for r in classes:
            rb = r % (L0 * q)
            if rb not in base:
                base[rb] = None if rb == 1 else find_identity(rb, L0 * q, amax)
            if base[rb] is not None:
                continue
            if find_identity(r, L, amax) is not None:
                only_with_23 += 1
                continue
            left.append(r)
        print(f"q = {q}: {len(classes)} coprime classes modulo {L} in the set; "
              f"{len(classes) - len(left)} with an identity (a <= {amax}), of which {only_with_23} need "
              f"the residue modulo 23; {len(left)} left = {len(left) / len(classes):.3f}", flush=True)
        print(f"    left (r mod 23, r mod {q}): {sorted((r % 23, r % q) for r in left)}", flush=True)


if __name__ == "__main__":
    main()
