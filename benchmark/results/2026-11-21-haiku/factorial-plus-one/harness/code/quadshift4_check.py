"""Sanity check for the n = p-4 filter: if p >= 11 prime, n = p-4, and n!+1 is a
square, then 42 is a quadratic residue mod p. Exact integer arithmetic."""
from math import isqrt, factorial


def is_prime(q):
    if q < 2:
        return False
    i = 2
    while i * i <= q:
        if q % i == 0:
            return False
        i += 1
    return True


def is_square(a):
    return a >= 0 and isqrt(a) ** 2 == a


def is_qr(a, p):
    return pow(a % p, (p - 1) // 2, p) == 1


LIMIT = 400
violations = []
solutions = []
checked = 0
for p in range(11, LIMIT):
    if not is_prime(p):
        continue
    n = p - 4
    val = factorial(n) + 1
    checked += 1
    if is_square(val):
        solutions.append((p, n))
    if not is_qr(42, p) and is_square(val):
        violations.append((p, n))

print("primes checked:", checked)
print("n with n!+1 square (n = p-4):", solutions)
print("violations (square but 42 non-residue):", violations)
