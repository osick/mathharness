"""Exact check of the n = p-5 filter: for primes 7 <= p < 400 with n = p-5,
if n!+1 is a perfect square then 552 is a square mod p.
Also records every n = p-5 with n!+1 a square (expected: none beyond small n)."""
from math import factorial, isqrt


def is_prime(q):
    if q < 2:
        return False
    i = 2
    while i * i <= q:
        if q % i == 0:
            return False
        i += 1
    return True


def is_square_mod(a, p):
    a %= p
    if a == 0:
        return True
    return pow(a, (p - 1) // 2, p) == 1


violations = []
squares = []
checked = 0
for p in range(7, 400):
    if not is_prime(p):
        continue
    n = p - 5
    checked += 1
    v = factorial(n) + 1
    r = isqrt(v)
    if r * r == v:
        squares.append(n)
        if not is_square_mod(552, p):
            violations.append((p, n))

print("primes checked:", checked)
print("n = p-5 with n!+1 square:", squares)
print("violations (552 non-residue):", violations)
