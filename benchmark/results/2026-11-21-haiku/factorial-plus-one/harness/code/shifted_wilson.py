"""Check: for a prime p and 1 <= k < p, with n = p - k,
    n! + 1 == 1 + (-1)^k / (k-1)!   (mod p).
Exact arithmetic: compare n!+1 with the residue of the right side, computed
via modular inverses mod p. Primes are tested up to a bound."""
from math import factorial

def primes_upto(N):
    s = [True] * (N + 1)
    s[0] = s[1] = False
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            for j in range(i * i, N + 1, i):
                s[j] = False
    return [i for i in range(N + 1) if s[i]]

def rhs(p, k):
    f = factorial(k - 1) % p
    inv = pow(f, p - 2, p)
    sign = 1 if k % 2 == 0 else p - 1
    return (1 + sign * inv) % p

bad = []
checked = 0
for p in primes_upto(400):
    if p < 3:
        continue
    for k in range(1, min(p, 12)):
        n = p - k
        lhs = (factorial(n) + 1) % p
        checked += 1
        if lhs != rhs(p, k):
            bad.append((p, k))
print("checked", checked, "failures", bad)
