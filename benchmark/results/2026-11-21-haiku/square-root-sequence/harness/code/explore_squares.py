"""Exploration: which perfect squares occur in a_1=1, a_{k+1}=a_k+floor(sqrt(a_k)).

Exact integer arithmetic only (math.isqrt). Prints squares found up to a bound
and the first index where each square appears.
"""
from math import isqrt

LIMIT = 10**12  # sequence values are checked up to this bound


def main():
    a = 1
    k = 1
    squares = []
    while a <= LIMIT:
        r = isqrt(a)
        if r * r == a:
            squares.append((k, a, r))
        a = a + isqrt(a)
        k += 1
    for k, a, r in squares:
        print(f"index {k}: square {a} = {r}^2")
    print("first 12 terms:", end=" ")
    b, out = 1, []
    for _ in range(12):
        out.append(b)
        b = b + isqrt(b)
    print(out)


if __name__ == "__main__":
    main()
