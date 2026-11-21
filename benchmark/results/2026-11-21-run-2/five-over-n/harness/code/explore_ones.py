"""Exploration (unchecked): which identities reach the subclass that is 1 modulo every further prime?

Usage: python3 code/explore_ones.py a p1 p2 ...

Below the class a mod 23 (over 1 mod 278460) take the subclass x that is 1 modulo each of p1, p2, ...
and list every valid family class (code/famlib.py) with modulus dividing 278460 * 23 * p1 * p2 * ...
that contains x, with the primes among 23, p1, p2, ... that divide its modulus.
"""
import sys
import time

from famlib import family_table

M0 = 278460
L0 = M0 * 23
RES = {1: 1, 4: 5569201, 6: 5012281}


def crt_one(x, M, p):
    """The class modulo M * p that is x mod M and 1 mod p."""
    for j in range(p):
        y = x + M * j
        if y % p == 1:
            return y
    raise ValueError


def main():
    a = int(sys.argv[1])
    primes = [int(v) for v in sys.argv[2:]]
    x, M = RES[a], L0
    for p in primes:
        x = crt_one(x, M, p)
        M *= p
    t0 = time.time()
    keep = lambda W, rho: (x - rho) % W == 0
    table = family_table(M, keep=keep, base=M0)
    print("a = %d, primes %s: %d family classes contain the all-ones subclass  [%.1fs]" % (
        a, primes, len(table), time.time() - t0))
    for (W, rho), (c, typ, P, tag) in sorted(table.items()):
        inv = [p for p in [23] + primes if W % p == 0]
        print("  W = %d  rho = %d  primes %s  type %d  family %s  %s" % (W, rho, inv, typ, tag, P))


if __name__ == "__main__":
    main()
