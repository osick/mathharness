"""Exploration (not a checked computation): inside the residual class n = 1 (mod 278460), which
subclasses n = rho (mod p), for a further prime p, have a divisor-pair identity?

For each prime p in the list and each rho in 2..p-1 the class r mod 278460*p with r = 1 mod 278460 and
r = rho mod p is searched with code/explore_identities.find_identity for all a <= AMAX.

Usage: python3 code/explore_residual.py AMAX p1 p2 ...
"""
import sys

sys.path.insert(0, "code")
from explore_identities import find_identity

L0 = 278460


def main():
    amax = int(sys.argv[1])
    primes = [int(s) for s in sys.argv[2:]]
    for p in primes:
        L = L0 * p
        found = []
        missing = []
        for rho in range(2, p):
            # r = 1 mod L0, r = rho mod p
            k = ((rho - 1) * pow(L0, -1, p)) % p
            r = 1 + L0 * k
            assert r % L0 == 1 and r % p == rho
            res = find_identity(r, L, amax)
            if res is None:
                missing.append(rho)
            else:
                found.append((rho, res[1]))
        print(f"p = {p}: identities for {len(found)} of {p - 2} residues rho != 0, 1; "
              f"none (a <= {amax}) for rho in {missing}", flush=True)
        for rho, d in found:
            print(f"    rho = {rho}: {d}", flush=True)


if __name__ == "__main__":
    main()
