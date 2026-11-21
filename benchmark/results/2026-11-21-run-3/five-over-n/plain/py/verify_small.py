"""Independent check of Statement 17 (session 3).

usage: verify_small.py LEAN_DIR [SAMPLES]

1. Reads the theorem names mod_M_r from the Lean files and the list uncovered.txt (the 2000 smallest
   residues mod L that score3.py found in no theorem class).
2. Checks that every listed residue really lies in no theorem class.
3. Checks that small_solutions.txt contains, for every listed residue r > 1, positive integers x, y, z
   with 5xyz = r(yz + xz + xy)  (exact integer arithmetic).
4. Spot check of the completeness of the list (NOT a proof; the proof is the exact count of score3.py):
   random n below the largest listed residue, drawn uniformly and from the hard classes
   n = 1 mod 278460 and n = 1 mod 37837800; every n that is not in the list must lie in a theorem class.
"""
import os
import random
import sys

from score2 import read_theorems


def main():
    lean = os.path.abspath(sys.argv[1])
    samples = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
    thms = [(M, r) for _, M, r in read_theorems(lean)]
    bymod = {}
    for M, r in thms:
        bymod.setdefault(M, set()).add(r)
    mods = sorted(bymod)

    def covered(n):
        for M in mods:
            if n % M in bymod[M]:
                return True
        return False

    rs = sorted(int(x) for x in open("uncovered.txt").read().split("\n")[1:] if x.strip())
    print("theorems: %d, distinct moduli: %d, listed residues: %d, smallest: %s, largest: %d"
          % (len(thms), len(mods), len(rs), rs[:3], rs[-1]))
    bad = [r for r in rs if covered(r)]
    print("listed residues that lie in a theorem class (must be 0):", len(bad))

    sol = {}
    for line in open("small_solutions.txt"):
        n, x, y, z = map(int, line.split())
        assert x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y), n
        sol[n] = (x, y, z)
    missing = [r for r in rs if r > 1 and r not in sol]
    print("explicit solutions verified: %d; listed residues > 1 without solution: %d %s"
          % (len(sol), len(missing), missing[:5]))

    B = rs[-1]
    rset = set(rs)
    random.seed(2026)
    notcov = 0
    tested = 0
    for step in (1, 278460, 37837800):
        for _ in range(samples):
            n = 1 + step * random.randrange(1, (B - 1) // step)
            if n in rset:
                continue
            tested += 1
            if not covered(n):
                notcov += 1
                print("NOT COVERED AND NOT LISTED:", n)
    print("spot check: %d random n <= %d outside the list, not covered: %d" % (tested, B, notcov))


if __name__ == "__main__":
    main()
