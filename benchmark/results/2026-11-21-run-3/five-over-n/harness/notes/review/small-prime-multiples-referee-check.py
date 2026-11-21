"""Referee scratch for `small-prime-multiples` (20261121T140204Z).

Three independent checks, none of which uses the proof's algebra:

A. the table of the proof, entry by entry (every intermediate number);
B. the scaled triple (k x, k y, k z) for every multiple n = p k up to a bound, checked both in
   the cleared-denominator form and as an exact identity of rational numbers;
C. a search that does not know the proof's triples: for every n in [2, N] divisible by one of
   2, 3, 7, 13, 17, find *some* x <= y <= z with 5/n = 1/x + 1/y + 1/z. If the statement were
   false for a small n, this search (which is exhaustive in x, y) would report it.
"""
from fractions import Fraction as F
from math import isqrt

PRIMES = (2, 3, 7, 13, 17)
ROWS = {2: (1, 1, 2), 3: (1, 2, 6), 7: (2, 7, 14), 13: (3, 39, 39), 17: (4, 34, 68)}

# what the table of the proof prints: xyz, 5xyz, (yz, xz, xy), their sum, p * sum
TABLE = {
    2: (2, 10, (2, 2, 1), 5, 10),
    3: (12, 60, (12, 6, 2), 20, 60),
    7: (196, 980, (98, 28, 14), 140, 980),
    13: (4563, 22815, (1521, 117, 117), 1755, 22815),
    17: (9248, 46240, (2312, 272, 136), 2720, 46240),
}


def check_table():
    ok = True
    for p in PRIMES:
        x, y, z = ROWS[p]
        terms = (y * z, x * z, x * y)
        mine = (x * y * z, 5 * x * y * z, terms, sum(terms), p * sum(terms))
        same = mine == TABLE[p]
        eq = 5 * x * y * z == p * sum(terms)
        frac = F(5, p) == F(1, x) + F(1, y) + F(1, z)
        pos = min(x, y, z) >= 1
        print(f"A  p={p:2d} (x,y,z)={ROWS[p]} computed={mine} table-entries-agree={same} "
              f"equation={eq} as-fractions={frac} positive={pos}")
        ok = ok and same and eq and frac and pos
    return ok


def check_scaling(bound):
    bad = []
    count = 0
    for n in range(2, bound + 1):
        for p in PRIMES:
            if n % p == 0:
                k = n // p
                x, y, z = ROWS[p]
                X, Y, Z = k * x, k * y, k * z
                count += 1
                if not (X >= 1 and Y >= 1 and Z >= 1):
                    bad.append((n, p, "not positive"))
                elif 5 * X * Y * Z != n * (Y * Z + X * Z + X * Y):
                    bad.append((n, p, "cleared equation fails"))
                elif F(5, n) != F(1, X) + F(1, Y) + F(1, Z):
                    bad.append((n, p, "fraction identity fails"))
    print(f"B  scaled triples checked for n in [2, {bound}]: {count} (n, p) pairs, failures: {bad}")
    return not bad


def has_solution(n):
    """Exhaustive: is 5/n = 1/x + 1/y + 1/z with 1 <= x <= y <= z?  (x <= 3n/5, y <= 2/(5/n-1/x).)"""
    target = F(5, n)
    x = n // 5 + 1  # need 1/x < 5/n, or 1/x <= 5/n with a remainder > 0
    while F(3, x) >= target:
        r = target - F(1, x)
        if r > 0:
            # 1/y + 1/z = r = a/b, y <= z, so 1/y < r <= 2/y
            a, b = r.numerator, r.denominator
            y = max(x, b // a + 1)
            while F(2, y) >= r:
                s = r - F(1, y)
                if s > 0 and s.numerator == 1 and s.denominator >= y:
                    return (x, y, s.denominator)
                y += 1
        x += 1
    return None


def check_search(bound):
    missing = []
    seen = 0
    for n in range(2, bound + 1):
        if any(n % p == 0 for p in PRIMES):
            seen += 1
            if has_solution(n) is None:
                missing.append(n)
    print(f"C  independent search, n in [2, {bound}] divisible by one of {PRIMES}: {seen} values, "
          f"without a solution: {missing}")
    return not missing


def boundary():
    # the degenerate values the hypothesis n >= 2 excludes, and the smallest ones it allows
    for n in (0, 1, 2, 3, 4, 6, 7, 13, 14, 17, 26, 34):
        divs = [p for p in PRIMES if n % p == 0]
        sol = has_solution(n) if n >= 1 else None
        print(f"D  n={n:2d} divisible by {divs} search finds {sol}")


if __name__ == "__main__":
    a = check_table()
    b = check_scaling(200000)
    c = check_search(1500)
    boundary()
    print("ALL OK" if (a and b and c) else "SOMETHING FAILED")
