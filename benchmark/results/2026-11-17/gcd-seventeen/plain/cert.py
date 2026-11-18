import random
from math import gcd, isqrt
from root import fac, mr

def prove(n, depth=0):
    """Recursive Pocklington proof; asserts if anything fails."""
    if n < 10**12:
        assert n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
        return
    F = []
    fac(n - 1, F)
    assert eval('*'.join(map(str, F))) == n - 1
    Fpart = 1
    used = []
    for q in sorted(set(F), reverse=True):
        e, m = 0, n - 1
        while m % q == 0:
            m //= q
            e += 1
        Fpart *= q**e
        used.append(q)
        if Fpart * Fpart > n:
            break
    assert Fpart * Fpart > n and (n - 1) % Fpart == 0
    for q in used:
        prove(q, depth + 1)
        for a in range(2, 1000):
            if pow(a, n - 1, n) == 1 and gcd(pow(a, (n - 1) // q, n) - 1, n) == 1:
                break
        else:
            raise Exception("no witness")
        print("  " * depth + f"n={n}: q={q}, witness a={a}")
    print("  " * depth + f"PRIME {n}  (factored part F={Fpart}, F^2>n)")

prove(8936582237915716659950962253358945635793453256935559)
