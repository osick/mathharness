"""Find n >= 1 with gcd(n^17+9, (n+1)^17+9) > 1. Pure Python, exact integers.

Any common prime p of f(n)=n^17+9 and g(n)=(n+1)^17+9 divides R = Res(f, g).
1. R is computed as the Sylvester determinant (Bareiss, exact).
2. The candidate prime p = R / (small factors) is found, and the common root of f, g
   mod p as the gcd of the polynomials over F_p.
3. The final check is the direct one: gcd(n^17+9, (n+1)^17+9) computed on the integers.
"""
from math import comb, gcd

DEG = 17
f = [1] + [0] * (DEG - 1) + [9]                      # coefficients, highest first
g = [comb(DEG, k) for k in range(DEG + 1)]
g[-1] += 9                                            # (x+1)^17 + 9


def sylvester_det(a, b):
    m, n = len(a) - 1, len(b) - 1
    N = m + n
    M = []
    for i in range(n):
        M.append([0] * i + a + [0] * (N - m - 1 - i))
    for i in range(m):
        M.append([0] * i + b + [0] * (N - n - 1 - i))
    # Bareiss fraction-free elimination
    sign, prev = 1, 1
    for k in range(N - 1):
        if M[k][k] == 0:
            for r in range(k + 1, N):
                if M[r][k] != 0:
                    M[k], M[r] = M[r], M[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, N):
            for j in range(k + 1, N):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[N - 1][N - 1]


def is_probable_prime(n):
    if n < 2:
        return False
    for q in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
        if n % q == 0:
            return n == q
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def polymod_gcd(a, b, p):
    def trim(c):
        c = [v % p for v in c]
        while c and c[0] == 0:
            c.pop(0)
        return c
    a, b = trim(a), trim(b)
    while b:
        while len(a) >= len(b) and a:
            q = a[0] * pow(b[0], -1, p) % p
            for i in range(len(b)):
                a[i] = (a[i] - q * b[i]) % p
            a = trim(a)
        a, b = b, a
    return a


R = sylvester_det(f, g)
print("Res(f,g) =", R)
rest, small = abs(R), {}
for q in range(2, 10**6):
    while rest % q == 0:
        small[q] = small.get(q, 0) + 1
        rest //= q
print("small factors (< 10^6):", small)
print("cofactor =", rest, "probable prime:", is_probable_prime(rest))

p = rest
h = polymod_gcd(f, g, p)
print("gcd(f,g) mod p has degree", len(h) - 1)
assert len(h) == 2
n = (-h[1] * pow(h[0], -1, p)) % p
print("n =", n)
d = gcd(n**DEG + 9, (n + 1)**DEG + 9)
print("gcd(n^17+9, (n+1)^17+9) =", d)
print("equals p:", d == p)
# smaller candidates from the small primes of R
for q in small:
    roots = [r for r in range(q) if (r**DEG + 9) % q == 0 and ((r + 1)**DEG + 9) % q == 0]
    print("small prime", q, "common roots mod q:", roots)
