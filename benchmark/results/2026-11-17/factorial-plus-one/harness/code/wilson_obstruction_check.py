"""Sanity check of the Wilson-type obstructions for n!+1 = m^2 (exploration, not a proof).

For each n <= 3000 with n+1, n+2 or n+3 prime, compares the claimed residue of n!+1 mod p
with the direct computation, and checks that no n in {4,5,7} is excluded by the lemma.
"""


def isprime(k):
    if k < 2:
        return False
    d = 2
    while d * d <= k:
        if k % d == 0:
            return False
        d += 1
    return True


def fact_mod(n, m):
    r = 1
    for k in range(2, n + 1):
        r = r * k % m
    return r


bad = 0
for n in range(1, 3001):
    for j in (1, 2, 3):
        p = n + j
        if p < 3 or not isprime(p):
            continue
        r = (fact_mod(n, p) + 1) % p
        expect = {1: 0, 2: 2 % p, 3: pow(2, -1, p)}[j]
        if r != expect:
            bad += 1
            print("mismatch", n, p, r, expect)
    # excluded?
    excl = False
    if isprime(n + 1) and (fact_mod(n, (n + 1) ** 2) + 1) % (n + 1) ** 2 != 0:
        excl = True
    for j in (2, 3):
        p = n + j
        if p >= 3 and isprime(p) and p % 8 in (3, 5) and not (j == 3 and p < 5):
            excl = True
    if n in (4, 5, 7) and excl:
        print("lemma wrongly excludes a solution", n)
        bad += 1
print("mismatches:", bad)
