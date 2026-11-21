"""Exploration: the two numbers of PROBLEM.md ("How the work is scored"), computed from the names of the
theorems mod_M_r in lean/FiveOverN/*.lean.

It reads names only; whether Lean accepts each theorem is what `lake build` and `mh verify` check. With L
the least common multiple of the moduli M it prints
  - the share of the residue classes modulo L that lie in a class r mod M with a theorem,
  - the same share among the classes coprime to L,
and the coprime classes that are left.

L is too large to enumerate (121687020 after the layer 19), so the classes that are left are computed by
lifting: keep the set U of residues modulo a modulus K that no theorem with modulus dividing K covers;
take the next modulus M, lift U to lcm(K, M), and remove what the theorems with modulus dividing the new K
cover.  A residue modulo K that is covered stays covered in every lift, so U modulo the final K = L is
exactly the set of classes modulo L without a theorem.

Usage: python3 code/score_results.py
"""
import glob
import re
from fractions import Fraction
from math import gcd


def lcm(a, b):
    return a * b // gcd(a, b)


def totient(n):
    result = n
    p = 2
    m = n
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            result -= result // p
        p += 1
    if m > 1:
        result -= result // m
    return result


def uncovered(by_mod):
    K = 1
    U = [0]
    todo = sorted(by_mod)
    done = []
    while todo:
        M = min(todo, key=lambda m: (lcm(K, m), m))
        todo.remove(M)
        done.append(M)
        newK = lcm(K, M)
        lifted = [u + K * j for u in U for j in range(newK // K)]
        active = [m for m in done if newK % m == 0]
        K = newK
        U = [c for c in lifted if not any((c % m) in by_mod[m] for m in active)]
    return K, U


def main():
    results = set()
    for path in sorted(glob.glob("lean/FiveOverN/*.lean")):
        with open(path) as f:
            for m in re.finditer(r"^theorem mod_(\d+)_(\d+)\b", f.read(), re.M):
                results.add((int(m.group(1)), int(m.group(2))))
    by_mod = {}
    for M, r in results:
        by_mod.setdefault(M, set()).add(r)
    L, U = uncovered(by_mod)
    left = sorted(c for c in U if gcd(c, L) == 1)
    coprime = totient(L)
    print(f"{len(results)} theorems mod_M_r, {len(by_mod)} moduli, L = {L}")
    print(f"all classes:     {L - len(U)} of {L} covered = {float(Fraction(L - len(U), L)):.9f}; "
          f"{len(U)} left")
    print(f"coprime classes: {coprime - len(left)} of {coprime} covered = "
          f"{float(Fraction(coprime - len(left), coprime)):.9f}; {len(left)} left")
    print(f"left, coprime: {left}")
    if L % 437 == 0:
        print(f"    as (c mod 278460, c mod 23, c mod 19): "
              f"{sorted((c % 278460, c % 23, c % 19) for c in left)}")


if __name__ == "__main__":
    main()
