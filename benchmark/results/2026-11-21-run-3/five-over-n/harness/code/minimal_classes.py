"""Exploration (not a checked computation): a small list of classes (M, r), M | L, each covered by ONE
divisor-pair identity (see explore_identities.py), whose union is all classes coprime to L except
those listed as uncovered.

Greedy: go through the divisors M of L (multiples of 5) in increasing order; a class r mod M that is
not inside an already listed class and has an identity valid on all of r mod M is listed.

Usage: python3 code/minimal_classes.py L AMAX
"""
import sys
from math import gcd

sys.path.insert(0, "code")
from explore_identities import find_identity, divisors


def main():
    L = int(sys.argv[1])
    amax = int(sys.argv[2])
    mods = [M for M in divisors(L) if M % 5 == 0]
    listed = []            # (M, r, description)
    listed_by_mod = {}     # M -> set of r
    for M in mods:
        sub = [Mp for Mp in listed_by_mod if M % Mp == 0]
        count = 0
        for r in range(M):
            if gcd(r, M) != 1:
                continue
            if any((r % Mp) in listed_by_mod[Mp] for Mp in sub):
                continue
            res = find_identity(r, M, amax)
            if res is not None:
                listed.append((M, r, res[1]))
                listed_by_mod.setdefault(M, set()).add(r)
                count += 1
        if count:
            print(f"M = {M}: {count} new classes", flush=True)
    # what is left modulo L
    left = []
    for r in range(L):
        if gcd(r, L) != 1:
            continue
        if any((r % Mp) in s for Mp, s in listed_by_mod.items()):
            continue
        left.append(r)
    print(f"L = {L}: {len(listed)} listed classes, {len(left)} coprime classes left: {left[:40]}")
    with open("notes/minimal_classes_%d.txt" % L, "w") as f:
        for M, r, d in listed:
            f.write(f"{M} {r} {d}\n")


if __name__ == "__main__":
    main()
