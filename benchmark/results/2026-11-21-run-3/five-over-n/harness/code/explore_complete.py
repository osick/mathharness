"""Exploration (not a checked computation): inside what the layer 23 leaves - n = 1 (mod 278460) and
n = 1, 4, 6 or 12 (mod 23) - which classes modulo a further prime q have a divisor-pair identity, with no
bound on a.

The classification of code/explore_structural.py: a pair of polynomial divisors (d1, d2) of n*x with
a | d1 + d2 on a class r mod L (gcd(r, L) = 1) is, up to a common factor, of type T1 or TB (then a divides
c1 + c2 or 1 + 5*c1*c2 for constants c1, c2 | L/5) or of type T2, T3, T4 (then a divides 8*L).  So the
candidates for a are finitely many, and each candidate is tested on the class by
code/explore_identities2.identities_for_a (exact: d1 + d2 has degree <= 2 in t, tested at t = 0, 1, 2).

Usage: python3 code/explore_complete.py q1 q2 ...      (q prime, not dividing 6404580)
"""
import sys
from math import gcd

sys.path.insert(0, "code")
from explore_identities2 import identities_for_a, describe
from explore_structural import reached, divisors

L0 = 278460
P = 23
KEEP = (1, 4, 6, 12)


def crt_class(rho23, rhoq, q):
    """The r mod L0*23*q with r = 1 (L0), r = rho23 (23), r = rhoq (q)."""
    L = L0 * P * q
    for j in range(P * q):
        r = 1 + L0 * j
        if r % P == rho23 and r % q == rhoq:
            return r
    raise AssertionError


def explore(q, verbose=True):
    L = L0 * P * q
    structural, whole = reached(P * q)
    assert not whole
    a_struct = {}
    for kind, c1, c2, a, res in structural:
        a_struct.setdefault(a, []).append((kind, c1, c2, res))
    a_div = [a for a in divisors(8 * L) if a % 5 == 4]
    cands = sorted(set(a_struct) | set(a_div))
    covered = {}
    left = []
    for rho23 in KEEP:
        for rhoq in range(1, q):
            r = crt_class(rho23, rhoq, q)
            best = None
            for a in cands:
                ids = identities_for_a(r, L, a)
                if ids:
                    best = (a, ids[0])
                    break
            if best is None:
                left.append((rho23, rhoq))
            else:
                covered[(rho23, rhoq)] = best
    indep = sorted(rq for rq in range(1, q) if all((k, rq) in covered for k in KEEP))
    joint = sorted(k for k in covered if k[1] not in indep)
    print(f"q = {q}: {4 * (q - 1)} classes; {len(covered)} with an identity, {len(left)} left "
          f"= {len(left) / (4 * (q - 1)):.3f}; candidates for a: {len(cands)} (largest {cands[-1]})")
    print(f"    residues mod {q} with an identity for all four residues mod 23: {indep}")
    print(f"    further pairs (n mod 23, n mod {q}) with an identity: {joint}")
    print(f"    left: {sorted(left)}")
    if verbose:
        for key in sorted(covered):
            a, (d1, d2) = covered[key]
            print(f"        {key}: a = {a}, d1 = {describe(d1)}, d2 = {describe(d2)}")
    return covered, left


def validate(q, amax):
    """Test of the classification: every a <= amax that has an identity on one of the 4 (q - 1) classes
    (found by trying every a = 4 mod 5, as code/explore_identities2.py does) is among the candidates."""
    L = L0 * P * q
    structural, whole = reached(P * q)
    cands = {a for _, _, _, a, _ in structural} | {a for a in divisors(8 * L) if a % 5 == 4}
    outside = []
    found = 0
    for rho23 in KEEP:
        for rhoq in range(1, q):
            r = crt_class(rho23, rhoq, q)
            for a in range(4, amax + 1, 5):
                if identities_for_a(r, L, a):
                    found += 1
                    if a not in cands:
                        outside.append((rho23, rhoq, a))
    print(f"q = {q}: {found} pairs (class, a) with an identity and a <= {amax}; "
          f"with a not among the candidates: {outside}")


def main():
    args = sys.argv[1:]
    verbose = "-v" in args
    if "--validate" in args:
        i = args.index("--validate")
        amax = int(args[i + 1])
        for qs in args[:i]:
            validate(int(qs), amax)
        return
    for qs in args:
        if qs == "-v":
            continue
        explore(int(qs), verbose)


if __name__ == "__main__":
    main()
