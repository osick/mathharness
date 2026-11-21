"""Refutation attempt for the conjecture residual-23 (exploration, not a checked statement).

1. The first K members n >= 2 of the set n = 1 (mod 278460), n = 1, 4, 6 or 12 (mod 23) are solvable
   (a solution of 5 x y z = n (y z + x z + x y) is found by code/check_small.solve and verified there).
2. The bookkeeping of the proof of residual-class: every residue c mod 6404580 with c = 1 (mod 278460)
   either satisfies the hypotheses of layer-23 (c = 1 mod 2730, c mod 23 not in {1, 4, 6, 12}) or lies in
   the set of residual-23.

Usage: python3 code/check_residual23.py [K]
"""
import sys

sys.path.insert(0, "code")
from check_small import solve

L0 = 278460
KEEP = (1, 4, 6, 12)


def main():
    K = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    members = []
    n = 1
    while len(members) < K:
        n += L0
        if n % 23 in KEEP:
            members.append(n)
    res = []
    for n in members:
        sol = solve(n, amax=50000)
        res.append((n, sol))
        if sol is None:
            print(f"NO SOLUTION FOUND for n = {n}")
    print(f"first {K} members (n from {members[0]} to {members[-1]}): all solvable = "
          f"{all(s is not None for _, s in res)}")
    print("examples:", res[:3])
    in_layer = 0
    in_residual = []
    assert L0 % 2730 == 0
    for j in range(23):
        c = 1 + L0 * j
        assert c % 2730 == 1
        if c % 23 in KEEP:
            in_residual.append(c)
        else:
            in_layer += 1
    print(f"residues mod {L0 * 23} that are 1 mod {L0}: {in_layer} in layer-23, "
          f"{len(in_residual)} in residual-23: {in_residual}")
    assert in_layer == 19 and len(in_residual) == 4


if __name__ == "__main__":
    main()
