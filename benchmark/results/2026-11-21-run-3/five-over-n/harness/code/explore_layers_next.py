"""Exploration (not a checked computation): which further modulus q removes the largest part of the
residual class n = 1 (mod 278460)?

For each q in the list (a prime not dividing 278460, or a power of a prime) put L = lcm(278460, q) * e,
where e is the extra factor needed, and look at every class r mod L with r = 1 mod 278460 and
gcd(r, L) = 1.  A class counts as covered if code/explore_identities.find_identity finds a divisor-pair
identity on r mod M for some divisor M of L with M a multiple of 5 (smallest M first), a <= AMAX.

Usage: python3 code/explore_layers_next.py AMAX L1 L2 ...
  each Li is the full modulus to examine (a multiple of 278460)
"""
import sys
from math import gcd

sys.path.insert(0, "code")
from explore_identities2 import find_identity, divisors

L0 = 278460


def main():
    amax = int(sys.argv[1])
    for Ls in sys.argv[2:]:
        L = int(Ls)
        assert L % L0 == 0
        k = L // L0
        classes = [1 + L0 * j for j in range(k) if gcd(1 + L0 * j, L) == 1]
        left = []
        found = []
        for r in classes:
            if r == 1:
                left.append(r)
                continue
            res = find_identity(r, L, amax)
            if res is None:
                left.append(r)
            else:
                found.append((r, res[0]))
        print(f"L = {L} = 278460 * {k}: {len(classes)} coprime classes in the residual class, "
              f"{len(found)} with an identity (a <= {amax}), {len(left)} left "
              f"= {len(left) / len(classes):.3f}", flush=True)
        print(f"    left (r mod {k}-part): {[(r, r % k) for r in left]}", flush=True)
        print(f"    largest first a used: {max([a for _, a in found], default=0)}", flush=True)


if __name__ == "__main__":
    main()
