"""Exploration (not a checked computation): a search for divisor-pair identities that does not bound a.

Setting: n = 1 (mod 278460) and a further modulus q (a prime not dividing 278460, or a product of such
primes).  5x = n + a.  The polynomial divisors of n*x on a class are c, c*n, x/c, n*x/c with c a constant
dividing x on the whole class.  Up to a common factor, a pair (d1, d2) with a | d1 + d2 is one of

  T1  (c1, c2)        a | c1 + c2
  TB  (c1*n, x/c2)    a | 1 + 5*c1*c2          (5*c2*(c1*n + x/c2) = (1 + 5*c1*c2)*n + a)
  T2  (c1, c2*n)      a | c1 + c2*n
  T3  (c1, x/c2)      a | 5*c1*c2 + n
  T4  (c1, n*x/c2)    a | 5*c1*c2 + n^2

In T2, T3, T4 the residue of n modulo a is restricted, so a divides 4*L (L the modulus of the class): those a
are few and code/explore_identities2.identities_for_a tests each of them.  In T1 and TB a is any divisor
= 4 (mod 5) of c1 + c2 or of 1 + 5*c1*c2, and it can be very large; this file enumerates them.

For T1 and TB: c1, c2 divide x for every n of the class.  Let m = lcm(c1, c2) = m0 * mq with m0 | 55692
(= 278460/5) and mq | q.  x = (n + a)/5 is divisible by m0 for every n = 1 (mod 278460) iff a = -1 (mod m0),
and by a prime p | q iff n = -a (mod p).  So the identity lives on the class
    n = 1 (mod 278460),  n = -a (mod p) for each prime p | mq,
and says nothing about n modulo the other primes of q.

Usage: python3 code/explore_structural.py q [q2 ...]     for each q: the residues of n mod q reached
"""
import sys
from math import gcd
from itertools import product

L0 = 278460
M0 = L0 // 5          # 55692 = 2^2 * 3^2 * 7 * 13 * 17


def is_probable_prime(n):
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:          # deterministic for n < 3.3e24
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


def pollard_rho(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        x = y = 2
        d = 1
        f = lambda v: (v * v + c) % n
        while d == 1:
            # Brent-style batching
            q = 1
            for _ in range(128):
                x = f(x)
                y = f(f(y))
                q = q * abs(x - y) % n
            d = gcd(q, n)
        if d != n:
            return d
        # fall back to step by step with this c
        x = y = 2
        d = 1
        while d == 1:
            x = f(x)
            y = f(f(y))
            d = gcd(abs(x - y), n)
        if d != n:
            return d
        c += 1


_SMALL_PRIMES = [p for p in range(2, 2000) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def factorint(n):
    fac = {}
    for p in _SMALL_PRIMES:
        if p * p > n:
            break
        while n % p == 0:
            fac[p] = fac.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_probable_prime(m):
            fac[m] = fac.get(m, 0) + 1
            continue
        d = pollard_rho(m)
        stack.append(d)
        stack.append(m // d)
    return fac


def divisors_from_factorization(fac):
    ds = [1]
    for p, e in fac.items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return ds


def divisors(n):
    return sorted(divisors_from_factorization(factorint(n)))


def lcm(a, b):
    return a * b // gcd(a, b)


def prime_factors(n):
    return sorted(factorint(n))


def reached(q, extra0=1):
    """All (kind, c1, c2, a, residues) with residues = {p: -a mod p for p | mq}, mq > 1.

    extra0: an extra factor allowed in m0 beyond 55692 (not used by default)."""
    qprimes = prime_factors(q)
    D0 = divisors(M0 * extra0)
    Dq = divisors(q)
    cs = [d0 * dq for d0 in D0 for dq in Dq]
    out = []
    whole_class = []
    for c1 in cs:
        for c2 in cs:
            m = lcm(c1, c2)
            mq = gcd(m, q)
            m0 = m // mq
            for kind in ("T1", "TB"):
                if kind == "T1":
                    if c1 > c2 or gcd(c1, c2) != 1:
                        continue
                    N = c1 + c2
                else:
                    N = 1 + 5 * c1 * c2
                for a in divisors_from_factorization(factorint(N)):
                    if a % 5 != 4:
                        continue
                    if (a + 1) % m0:
                        continue
                    if gcd(a, m) != 1:
                        continue
                    res = tuple((p, (-a) % p) for p in qprimes if mq % p == 0)
                    if not res:
                        whole_class.append((kind, c1, c2, a))
                        continue
                    out.append((kind, c1, c2, a, res))
    return out, whole_class


def main():
    for qs in sys.argv[1:]:
        q = int(qs)
        out, whole = reached(q)
        print(f"q = {q}: {len(out)} identities of type T1 or TB; identities on the whole class: {whole}")
        qprimes = prime_factors(q)
        if len(qprimes) == 1:
            by = {}
            for kind, c1, c2, a, res in out:
                rho = res[0][1]
                cur = by.get(rho)
                if cur is None or a < cur[3]:
                    by[rho] = (kind, c1, c2, a)
            print(f"    residues of n mod {q} reached by T1/TB: {sorted(by)}")
            for rho in sorted(by):
                print(f"        {rho}: {by[rho]}")
        else:
            by = {}
            for kind, c1, c2, a, res in out:
                cur = by.get(res)
                if cur is None or a < cur[3]:
                    by[res] = (kind, c1, c2, a)
            for res in sorted(by):
                print(f"        {res}: {by[res]}")


if __name__ == "__main__":
    main()
