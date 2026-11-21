"""Exploration (unchecked): coverage of the residue classes mod M by the two congruence families.

Family A (parameters c, q, t, u with u*t = 5*c*c*q + 1):   n = -u  (mod 5*c*q)
    solution: b = (n + u) / (5*c*q),  x = a = b*c*q,  s = b*t - c,
              d1 = b (divides a),  d2 = c*n,   (5a - n) s = d1 + d2.
Family B (parameters c1, c2, q, s with s | c1 + c2):       n = -(c1+c2)/s  (mod 5*c1*c2*q)
    solution: a = c1*c2*q*j with 5a - n = (c1+c2)/s,  d1 = c1, d2 = c2.

Usage: python3 code/explore_families.py M
Prints the classes r mod M (gcd(r, M) = 1) that no family class with modulus dividing M contains.
"""
import sys
from math import gcd


def divisors(n):
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i != n // i:
                ds.append(n // i)
        i += 1
    return sorted(ds)


def family_classes(M):
    """All (modulus, residue, tag) with modulus | M coming from families A and B."""
    out = set()
    if M % 5:
        return out
    D = M // 5
    for cq in divisors(D):
        for c in divisors(cq):
            q = cq // c
            w = 5 * c * c * q + 1
            for u in divisors(w):
                out.add((5 * cq, (-u) % (5 * cq)))
    for P in divisors(D):
        for c1 in divisors(P):
            for c2 in divisors(P // c1):
                if c2 < c1:
                    continue
                for s in divisors(c1 + c2):
                    out.add((5 * P, (-(c1 + c2) // s) % (5 * P)))
    # Family A': n*t = -1 (mod 5*c*e), where e = c1*t - c, gcd(t, 5*c*e) = 1   (q varies with n)
    for ce in divisors(D):
        for c in divisors(ce):
            e = ce // c
            W = 5 * ce
            for t in divisors(e + c):
                if gcd(t, W) != 1:
                    continue
                out.add((W, (-pow(t, -1, W)) % W if W > 1 else 0))
    # Family B': n*s = -c1 (mod 5*c1*q*s - 1)   (c2 varies with n)
    for W in divisors(M):
        if W % 5 != 4:
            continue
        P = (W + 1) // 5
        for c1 in divisors(P):
            for s in divisors(P // c1):
                out.add((W, (-c1 * pow(s, -1, W)) % W))
    # Families with fixed e = 5a - n and a = c1*c2*q (type one needs e | 1 + 5*c2^2*q,
    # type two needs e | c1 + c2):
    for P in divisors(D):                 # P = c1*q (A'', B'') or c1*c2 (A''')
        for e in divisors(D // P):
            W = 5 * P * e
            for c1 in divisors(P):
                o = P // c1               # o = q in A'', B'';  o = c2 in A'''
                # A'': c2 = beta (mod e) with e | 1 + 5*beta^2*q
                for beta in range(e):
                    if (1 + 5 * beta * beta * o) % e == 0:
                        out.add((W, (5 * P * beta - e) % W))
                # A''': q = q0 (mod e) with e | 1 + 5*c2^2*q0
                for q0 in range(e):
                    if (1 + 5 * o * o * q0) % e == 0:
                        out.add((W, (5 * P * q0 - e) % W))
                # B'': c2 = -c1 (mod e)
                out.add((W, (-5 * c1 * c1 * o - e) % W))
    return out


def main():
    M = int(sys.argv[1])
    fam = family_classes(M)
    covered = bytearray(M)
    for mod, res in fam:
        for r in range(res, M, mod):
            covered[r] = 1
    unc = [r for r in range(M) if not covered[r] and gcd(r, M) == 1]
    phi = sum(1 for r in range(M) if gcd(r, M) == 1)
    print("M =", M, " family classes:", len(fam), " phi(M) =", phi)
    print("uncovered coprime classes:", len(unc))
    print(unc[:200])


if __name__ == "__main__":
    main()
