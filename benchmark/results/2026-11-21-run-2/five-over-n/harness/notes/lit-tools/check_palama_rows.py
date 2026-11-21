"""Sanity check (not a proof) of rows of the table in Palama 1958, p. 69.

Palama's formulas (4): for n = 1 (mod 5) and an integer k with 5 | n + k,
    x1 = (n + k)/5,  x2 = (n*x1 + A')/k,  x3 = (n*x1 + B')/k,  A'*B' = (n*x1)^2,
give 5/n = 1/x1 + 1/x2 + 1/x3 whenever x2, x3 are integers.

The table lists, for n = 1260*l' + 1, linear forms of l' with a value of k and of A'.
This script checks a few rows with constant A' for many values of the parameter,
with exact rational arithmetic. Usage: python3 -I check_palama_rows.py

The rows were read from a scanned page. Two entries failed as first read
(19l''+2 with A' = 2^2, and 23l''+14 with A' = 23); the exponent and a factor are
hard to read in the scan. The values A' = 2^3 and A' = 2*23 are tried below as
"re-read" rows: they are guesses forced by the congruence A' = -n*x1 (mod k),
not readings of the source.
"""
from fractions import Fraction

# (modulus of l', residue of l', k, A', note) - rows read from the table, constant A' only
ROWS = [
    (5, 1, 14, 5**2, ""),
    (5, 4, 9, 5**2, ""),
    (11, 1, 4, 11, ""),
    (11, 3, 14, 11, ""),
    (11, 9, 44, 11, ""),
    (13, 1, 39, 13, ""),
    (13, 2, 14, 3 * 13, ""),
    (13, 10, 9, 13**2, ""),
    (17, 1, 14, 3**2 * 17**2, ""),
    (17, 8, 34, 17, ""),
    (17, 12, 9, 2 * 17, ""),
    (19, 2, 19, 2**2, "as first read from the scan"),
    (19, 2, 19, 2**3, "re-read guess"),
    (19, 3, 19, 19, ""),
    (19, 7, 14, 19**2, ""),
    (19, 15, 4, 19, ""),
    (23, 1, 4, 23, ""),
    (23, 2, 9, 23**2, ""),
    (23, 3, 14, 3**2 * 23, ""),
    (23, 14, 69, 23, "as first read from the scan"),
    (23, 14, 69, 2 * 23, "re-read guess"),
]


def check_row(mod: int, res: int, k: int, a1: int, count: int = 500) -> str:
    for t in range(count):
        lp = mod * t + res
        n = 1260 * lp + 1
        if (n + k) % 5:
            return f"FAIL x1 not an integer at n={n}"
        x1 = (n + k) // 5
        prod = (n * x1) ** 2
        if prod % a1:
            return f"FAIL A' does not divide (n*x1)^2 at n={n}"
        b1 = prod // a1
        if (n * x1 + a1) % k or (n * x1 + b1) % k:
            return f"FAIL x2 or x3 not an integer at n={n}"
        x2 = (n * x1 + a1) // k
        x3 = (n * x1 + b1) // k
        if min(x1, x2, x3) < 1:
            return f"FAIL non-positive denominator at n={n}"
        if Fraction(1, x1) + Fraction(1, x2) + Fraction(1, x3) != Fraction(5, n):
            return f"FAIL identity at n={n}"
    return f"ok for {count} values"


def main() -> None:
    for mod, res, k, a1, note in ROWS:
        n_mod = (1260 * res + 1) % mod
        extra = ""
        if mod == 5:
            extra = f" (n = {(1260 * res + 1) % 25} mod 25)"
        tag = f" [{note}]" if note else ""
        print(f"l' = {mod}l''+{res}, k={k}, A'={a1}{tag}: n = {n_mod} mod {mod}{extra}: "
              + check_row(mod, res, k, a1))


if __name__ == "__main__":
    main()
