"""Exact scorer for large L and many open classes (session 2); independent of the search code.

usage: score3.py LEAN_DIR [--no-axioms] [--nproc N]

Like score2.py (whose theorem reader and axiom check it reuses): reads only the theorem names
mod_M_r from LEAN_DIR/FiveOverN/*.lean and counts exactly the residue classes mod L = lcm(M) that lie
in no theorem class.  Refinement prime by prime (ascending primes); at the step cur -> cur*p only the
theorem moduli M with M | cur*p and M not | cur can remove a lift of a class that is open mod cur, and
for such M the open classes r0 with r0 = rho (mod M/p) are found through a dictionary (in parallel
over the moduli).  Writes uncovered.txt (all uncovered residues if at most 50000, else the 2000 smallest).
"""
import sys
from array import array
from fractions import Fraction
from math import gcd
from multiprocessing import Pool

from score2 import axioms, factor, read_theorems

G = {}


def work(M):
    cur, p, todo, rhos = G["cur"], G["p"], G["todo"], G["by_mod"][M]
    M1 = M // p
    want = {}
    for rho in rhos:
        want.setdefault(rho % M1, []).append(rho)
    inv = pow((cur // M1) % p, -1, p)
    hits = array("q")
    for i, r0 in enumerate(todo):
        lst = want.get(r0 % M1)
        if lst:
            for rho in lst:
                t = (rho - r0) % M
                j = (t // M1) * inv % p
                assert (r0 + j * cur - rho) % M == 0
                hits.append(i * p + j)
    return hits


def main():
    import os
    lean = os.path.abspath(sys.argv[1])
    nproc = int(sys.argv[sys.argv.index("--nproc") + 1]) if "--nproc" in sys.argv else 14
    thms = read_theorems(lean)
    if "--no-axioms" not in sys.argv:
        axioms(lean, thms)
    L = 1
    for _, M, _ in thms:
        L = L * M // gcd(L, M)
    by_mod = {}
    for _, M, r in thms:
        by_mod.setdefault(M, set()).add(r)
    cur = 1
    todo = [0]
    for p in factor(L):
        new = cur * p
        mods = [M for M in by_mod if new % M == 0 and cur % M != 0]
        G.update(cur=cur, p=p, todo=todo, by_mod=by_mod)
        cov = bytearray(len(todo) * p)
        if len(todo) * len(mods) < 200000:
            for M in mods:
                for h in work(M):
                    cov[h] = 1
        else:
            with Pool(nproc) as pool:
                for hits in pool.imap_unordered(work, mods, chunksize=4):
                    for h in hits:
                        cov[h] = 1
        todo = [todo[h // p] + (h % p) * cur for h in range(len(cov)) if not cov[h]]
        cur = new
        print("  level %d (factor %d): open %d, moduli used %d" % (cur, p, len(todo), len(mods)), flush=True)
    assert cur == L
    phi = L
    for p in set(factor(L)):
        phi = phi // p * (p - 1)
    unc_cop = [r for r in todo if gcd(r, L) == 1]
    print("theorems: %d" % len(thms))
    print("L = %d = %s" % (L, "*".join(map(str, factor(L)))))
    print("all classes:     uncovered %d of %d  (uncovered fraction %.4e)" % (len(todo), L, Fraction(len(todo), L)))
    print("coprime classes: uncovered %d of %d  (uncovered fraction %.4e)"
          % (len(unc_cop), phi, Fraction(len(unc_cop), phi)))
    srt = sorted(todo)
    print("smallest uncovered:", srt[:8])
    if "--all" in sys.argv:  # session 3: the complete sorted list, for solve_all.py / verify_all.py
        with open("uncovered_all.txt", "w") as f:
            f.write("# all %d uncovered residues mod L = %d\n" % (len(srt), L))
            f.write("\n".join(map(str, srt)))
            f.write("\n")
    with open("uncovered.txt", "w") as f:
        f.write("# uncovered residues mod L = %d: %d classes" % (L, len(srt)))
        if len(srt) > 50000:
            srt = srt[:2000]
            f.write(" (only the 2000 smallest are listed)")
        f.write("\n")
        for r in srt:
            f.write("%d\n" % r)


if __name__ == "__main__":
    main()
