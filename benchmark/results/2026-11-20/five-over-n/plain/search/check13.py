# Session 5.  Independent wide direct search for level-1 q-core classes (check of Statement 13):
# two small letters <= U, third letter a <= A with the only filter a = -1 mod (q-free part of 5uv),
# every candidate tested from the definition of the family.  No parametrisation is used.
# usage: python3 check13.py q FAMILY U A        FAMILY in B1 B4 A3 B3
import sys

q = int(sys.argv[1])
fam = sys.argv[2]
U = int(sys.argv[3])
A = int(sys.argv[4])


def vq(m):
    k = 0
    while m % q == 0:
        m //= q
        k += 1
    return k


def core_residues(inS, P):
    k = vq(P)
    if k == 0:
        return set()
    P2 = P // q ** k
    qk = q ** k
    inv = pow(P2, -1, qk)
    res = set()
    for c in range(2, q):
        ok = True
        for h in range(q ** (k - 1)):
            n = 1 + P2 * (((c + q * h - 1) * inv) % qk)
            if not inS(n):
                ok = False
                break
        if ok:
            res.add(c)
    return res


hits = {}
for u in range(1, U + 1):
    for v in range(1, U + 1):
        M = 5 * u * v
        M2 = M // q ** vq(M)
        a = M2 - 1
        while a <= A:
            if a >= 1:
                if fam == 'B1':
                    e, f = u, v
                    P = M * a
                    if vq(P) and vq(P) <= 3:
                        res = core_residues(lambda n: (n + a) % M == 0 and (e + n * f) % a == 0, P)
                    else:
                        res = ()
                elif fam == 'B4':
                    e, w = u, v
                    P = M * a

                    def inS(n):
                        if (n + a) % M:
                            return False
                        return (e + n * ((n + a) // M)) % a == 0
                    res = core_residues(inS, P) if vq(P) and vq(P) <= 3 else ()
                elif fam == 'A3':
                    f, w = u, v
                    P = M * a
                    r = (-a - 5 * f * f * w) % P
                    res = core_residues(lambda n: (n - r) % P == 0, P) if vq(P) == 1 else ()
                else:  # B3 general (a need not divide S)
                    f, w = u, v
                    S = 1 + 5 * f * f * w
                    from math import gcd
                    a1 = a // gcd(a, S)
                    P = M * a1
                    r = (-a) % P
                    # n = -a mod 5fw and e = (n+a)/(5fw) = 0 mod a1
                    res = core_residues(lambda n: (n + a) % P == 0, P) if vq(P) == 1 else ()
                for c in res:
                    hits.setdefault(c, []).append((a, u, v))
            a += M2
print('q =', q, fam, 'U =', U, 'A =', A)
for c in sorted(hits):
    print('   ', c, sorted(hits[c]))
print('residues:', sorted(hits))
