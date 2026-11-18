"""Exploration check for the lemma prime-shift-obstruction.

For every n <= NMAX and every prime p with n < p <= n + KMAX, compare
  (a) n! + 1 mod p computed directly, and
  (b) the prediction 1 + (-1)^k / (k-1)!  mod p, k = p - n,
and check that the known solutions n = 4, 5, 7 are never excluded by the
criterion  legendre(c_k, p) != -1, c_k = (k-1)! * ((k-1)! + (-1)^k).
"""

NMAX, KMAX = 2000, 60


def is_prime(q):
    if q < 2:
        return False
    i = 2
    while i * i <= q:
        if q % i == 0:
            return False
        i += 1
    return True


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


fact = [1]
for i in range(1, NMAX + KMAX + 2):
    fact.append(fact[-1] * i)

mismatch = 0
for n in range(1, NMAX + 1):
    for k in range(1, KMAX + 1):
        p = n + k
        if not is_prime(p):
            continue
        direct = (fact[n] + 1) % p
        f = fact[k - 1] % p
        if f == 0:
            continue  # k-1 >= p impossible since k <= p, but keep safe
        pred = (1 + (-1) ** k * pow(f, -1, p)) % p
        if direct != pred:
            mismatch += 1
        # criterion: legendre of c_k equals legendre of direct (f nonzero)
        c = f * (f + (-1) ** k)
        if legendre(c, p) != legendre(direct, p):
            mismatch += 1
        if n in (4, 5, 7) and legendre(c, p) == -1:
            print("known solution excluded!", n, p)
            mismatch += 1
print("mismatches:", mismatch)
