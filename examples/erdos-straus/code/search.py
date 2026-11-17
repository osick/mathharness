"""For every n in [2, N], find positive integers x <= y, z with 4/n = 1/x + 1/y + 1/z. Exact integer arithmetic.

For each x with n/4 < x <= 3n/4 write 4/n - 1/x = p/q in lowest terms. Then 1/y + 1/z = p/q is equivalent to
(p*y - q)(p*z - q) = q^2, so a representation exists for this x exactly when q^2 has a divisor d with
d = -q (mod p); then y = (d + q)/p and z = (q^2/d + q)/p.
"""
import sys
from math import gcd


def factor(m: int) -> dict[int, int]:
    out: dict[int, int] = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            out[d] = out.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        out[m] = out.get(m, 0) + 1
    return out


def divisors(factors: dict[int, int]):
    divs = [1]
    for prime, exp in factors.items():
        divs = [d * prime**e for d in divs for e in range(exp + 1)]
    return divs


def represent(n: int):
    fn = factor(n)
    for x in range(n // 4 + 1, 3 * n // 4 + 1):
        p, q = 4 * x - n, n * x
        g = gcd(p, q)
        p, q = p // g, q // g
        fq: dict[int, int] = {}
        for src in (fn, factor(x)):
            for prime, exp in src.items():
                fq[prime] = fq.get(prime, 0) + exp
        for prime, exp in factor(g).items():  # q = n*x / g
            fq[prime] -= exp
        square = {prime: 2 * exp for prime, exp in fq.items() if exp}
        for d in divisors(square):
            if (d + q) % p == 0:
                y, z = (d + q) // p, (q * q // d + q) // p
                return x, y, z
    return None


def main() -> int:
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    for n in range(2, N + 1):
        rep = represent(n)
        if rep is None:
            print(f"no representation found for n = {n}")
            return 1
        x, y, z = rep
        assert min(x, y, z) > 0 and 4 * x * y * z == n * (y * z + x * z + x * y), (n, rep)
    print(f"all solvable: 2 <= n <= {N}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
