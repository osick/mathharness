"""Arithmetic facts about the two bounds quoted in the literature (not a proof of anything).

Usage: python3 -I check_bounds.py
"""


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def factor(n: int) -> list[int]:
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def main() -> None:
    m = 278460
    print("278460 =", factor(m))
    for n in (1057438801, 922321, 900901):
        print()
        print("n =", n, "| prime:", is_prime(n), "| factors:", factor(n))
        print("  n mod 278460 =", n % m, "| (n-1)/278460 =", (n - 1) / m)
        print("  n mod 1260 =", n % 1260, "| (n-1) factors:", factor(n - 1))
        for q in (4, 9, 5, 7, 13, 17, 11, 19, 23, 25, 437):
            print("  n mod", q, "=", n % q)
    # the numbers 1 (mod 278460) just below and above 1057438801
    k = (1057438801 - 1) // m
    for j in (k - 1, k, k + 1):
        v = m * j + 1
        print("278460*%d + 1 = %d, prime: %s" % (j, v, is_prime(v)))


if __name__ == "__main__":
    main()
