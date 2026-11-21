"""Referee scratch for the statement layer-7 (not part of any proof).

Written by the referee, independently of code/check_layer7.py (which the referee did not run or read).

A. Independent brute force: for every n in the statement up to a bound, search for x <= y <= z with
   5/n = 1/x + 1/y + 1/z WITHOUT using any formula of the proof.  A failure would refute the statement.
B. Step 1, exhaustively: the hypotheses depend only on n mod 70; every residue class mod 70 is checked,
   and then again every n up to a bound.
C. Step 2: for every class, for t = 0 .. T and a few huge t, the data (a, x, d1, d2) of the prose proof are
   checked against the hypotheses of the divisor-pair lemma, the triple against the table, against the Lean
   witnesses (in u = n // 70 where the Lean proof splits), and against the equation, in exact arithmetic.
D. Polynomial identity: 5xyz - n(yz+xz+xy) for the Lean witnesses is a polynomial of degree <= 8 in the
   parameter; it vanishes at more than 9 points, hence identically (this is what Lean's `grind` certifies).
E. Negative controls: the checker must reject wrong data (so that A-D are not vacuous).
"""
from fractions import Fraction
from math import gcd
import random
import sys


def is_solution(n, x, y, z):
    return (x > 0 and y > 0 and z > 0
            and 5 * x * y * z == n * (y * z + x * z + x * y)
            and Fraction(5, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z))


def brute(n):
    """Some x <= y <= z with 5/n = 1/x + 1/y + 1/z, by search only; None if there is none."""
    # 1/x < 5/n <= 3/x  =>  n/5 < x <= 3n/5
    for x in range(n // 5 + 1, (3 * n) // 5 + 1):
        r = Fraction(5, n) - Fraction(1, x)          # = 1/y + 1/z, r > 0
        if r <= 0:
            continue
        p, q = r.numerator, r.denominator
        # 1/y < r <= 2/y  =>  q/p < y <= 2q/p
        y_lo = max(x, q // p + 1)
        y_hi = (2 * q) // p
        for y in range(y_lo, y_hi + 1):
            num = p * y - q                           # 1/z = (p*y - q) / (q*y)
            if num > 0 and (q * y) % num == 0:
                z = (q * y) // num
                if z >= y:
                    return x, y, z
    return None


def in_statement(n):
    return n >= 2 and n % 10 == 1 and n % 7 not in (0, 1)


CLASSES = [(35, 16), (35, 31), (70, 11), (35, 26), (35, 6)]
CASE = {2: (35, 16), 3: (35, 31), 4: (70, 11), 5: (35, 26), 6: (35, 6)}


def prose_data(M, r, t):
    """(a, x, d1, d2) as the prose proof names them for n = M t + r."""
    n = M * t + r
    if (M, r) == (35, 16):
        x = 7 * t + 6
        return 14, x, n, n * x
    if (M, r) == (35, 31):
        x = 7 * t + 7
        return 4, x, 1, 7
    if (M, r) == (70, 11):
        x = 14 * t + 5
        return 14, x, 1, n * x
    if (M, r) == (35, 26):
        x = 7 * t + 7
        return 9, x, t + 1, n
    if (M, r) == (35, 6):
        x = 7 * t + 4
        return 14, x, x, n * x
    raise ValueError


def prose_triple(M, r, t):
    """Runs the divisor-pair recipe on the prose data, checking every hypothesis of the lemma."""
    n = M * t + r
    a, x, d1, d2 = prose_data(M, r, t)
    assert n > 0 and a > 0, "n, a positive"
    assert 5 * x == n + a, "5x = n + a"
    assert d1 > 0 and d2 > 0, "d positive"
    assert (n * x) % d1 == 0 and (n * x) % d2 == 0, "d | nx"
    assert (d1 + d2) % a == 0, "a | d1 + d2"
    s = (d1 + d2) // a
    return x, (n * x // d1) * s, (n * x // d2) * s


def table_triple(M, r, t):
    """The table 'The five triples' of the proof, read literally (halves checked to be integers)."""
    n = M * t + r
    if (M, r) == (35, 16):
        assert (n * (t + 1)) % 2 == 0
        h = n * (t + 1) // 2
        return 7 * t + 6, (7 * t + 6) * h, h
    if (M, r) == (35, 31):
        return 7 * (t + 1), 14 * n * (t + 1), 2 * n * (t + 1)
    if (M, r) == (70, 11):
        s = 70 * t * t + 36 * t + 4
        return 14 * t + 5, n * (14 * t + 5) * s, s
    if (M, r) == (35, 26):
        return 7 * (t + 1), 7 * n * (4 * t + 3), 7 * (t + 1) * (4 * t + 3)
    if (M, r) == (35, 6):
        assert ((7 * t + 4) * (5 * t + 1)) % 2 == 0
        h = (7 * t + 4) * (5 * t + 1) // 2
        return 7 * t + 4, n * h, h
    raise ValueError


def lean_triple(M, r, n):
    """The witnesses exactly as typed in lean/FiveOverN/Layer7.lean (transcribed by the referee)."""
    if (M, r) == (35, 16):
        u = n // 70
        if n % 70 == 16:
            assert n == 70 * u + 16
            return 14 * u + 6, (14 * u + 6) * ((35 * u + 8) * (2 * u + 1)), (35 * u + 8) * (2 * u + 1)
        assert n % 70 == 51 and n == 70 * u + 51
        return 14 * u + 13, (14 * u + 13) * ((70 * u + 51) * (u + 1)), (70 * u + 51) * (u + 1)
    if (M, r) == (35, 31):
        t = n // 35
        assert n == 35 * t + 31
        return 7 * (t + 1), 14 * ((35 * t + 31) * (t + 1)), 2 * ((35 * t + 31) * (t + 1))
    if (M, r) == (70, 11):
        t = n // 70
        assert n == 70 * t + 11
        return (14 * t + 5, (70 * t + 11) * (14 * t + 5) * (70 * t * t + 36 * t + 4),
                70 * t * t + 36 * t + 4)
    if (M, r) == (35, 26):
        t = n // 35
        assert n == 35 * t + 26
        return 7 * (t + 1), 7 * ((35 * t + 26) * (4 * t + 3)), 7 * ((t + 1) * (4 * t + 3))
    if (M, r) == (35, 6):
        u = n // 70
        if n % 70 == 6:
            assert n == 70 * u + 6
            return 14 * u + 4, (70 * u + 6) * ((7 * u + 2) * (10 * u + 1)), (7 * u + 2) * (10 * u + 1)
        assert n % 70 == 41 and n == 70 * u + 41
        return 14 * u + 11, (70 * u + 41) * ((14 * u + 11) * (5 * u + 3)), (14 * u + 11) * (5 * u + 3)
    raise ValueError


def main():
    ok = True

    # ---- A. brute force, independent of the proof ------------------------------------------------
    NA = 3000
    count = 0
    for n in range(2, NA + 1):
        if in_statement(n):
            count += 1
            sol = brute(n)
            if sol is None:
                print("A: COUNTEREXAMPLE, no triple for n =", n)
                ok = False
            else:
                assert is_solution(n, *sol)
    print(f"A: brute force found a triple for all {count} n <= {NA} of the statement"
          f" (smallest: n = 11 -> {brute(11)})")
    # the brute force is not vacuous: it finds nothing for n = 1 (5/1 > 3) and it is exhaustive for n = 2
    assert brute(1) is None
    print("   sanity: brute(2) =", brute(2), " brute(6) =", brute(6))

    # ---- B. Step 1 ------------------------------------------------------------------------------
    # exhaustive over residues mod 70 (the hypotheses and all five classes are unions of classes mod 70)
    hyp_res = [c for c in range(70) if c % 10 == 1 and c % 7 not in (0, 1)]
    for c in hyp_res:
        M, r = CASE[c % 7]
        assert c % M == r, (c, M, r)
        assert sum(1 for (M2, r2) in CLASSES if c % M2 == r2) == 1
    print("B: residues mod 70 in the statement:", hyp_res, "-> each in the class the proof names")
    for n in range(2, 10 ** 6):
        if in_statement(n):
            M, r = CASE[n % 7]
            if n % M != r:
                print("B: Step 1 fails for n =", n)
                ok = False
    print("B: Step 1 confirmed for every n < 10^6 as well")
    # the witnesses 16, 31, 11, 26, 6 of Step 1
    for k, (M, r) in CASE.items():
        assert r % 7 == k and r % 5 == 1 and gcd(5, 7) == 1 and gcd(10, 7) == 1
        if M == 70:
            assert r % 10 == 1

    # ---- C. Step 2 ------------------------------------------------------------------------------
    T = 20000
    rng = random.Random(7)
    huge = [rng.randrange(10 ** 30, 10 ** 40) for _ in range(50)]
    for (M, r) in CLASSES:
        for t in list(range(0, T + 1)) + huge:
            n = M * t + r
            assert n >= 2 and n % M == r
            p = prose_triple(M, r, t)
            tb = table_triple(M, r, t)
            ln = lean_triple(M, r, n)
            if not (p == tb == ln):
                print("C: prose / table / Lean triples differ", (M, r, t), p, tb, ln)
                ok = False
            if not (5 * ln[0] * ln[1] * ln[2] == n * (ln[1] * ln[2] + ln[0] * ln[2] + ln[0] * ln[1])
                    and min(ln) > 0):
                print("C: not a solution", (M, r, t), ln)
                ok = False
            if t <= 300 and not is_solution(n, *ln):
                print("C: fraction check fails", (M, r, t), ln)
                ok = False
        print(f"C: class {r} mod {M}: prose = table = Lean triple and equation hold for t = 0..{T}"
              f" and 50 huge t; t = 0: n = {r}, (x, y, z) = {lean_triple(M, r, r)}")

    # every n >= 2 of each class is reached with t >= 0 (the class has no element below r)
    for (M, r) in CLASSES:
        assert [n for n in range(0, M) if n % M == r] == [r] and 0 < r < M

    # ---- D. polynomial identity -----------------------------------------------------------------
    # degrees: x <= 1, y <= 4, z <= 2, n = 1: both sides have degree <= 8; 20001 zeros >= 9.  Done in C.
    print("D: the residual 5xyz - n(yz+xz+xy) of each Lean witness has degree <= 8 in its parameter and"
          " vanishes at > 9 integer points (C), hence identically")

    # ---- E. negative controls -------------------------------------------------------------------
    bad = 0
    # (i) the 11 mod 70 recipe on n = 46 mod 70 (same residue 4 mod 7, 1 mod 5, but even)
    for t in range(0, 50):
        n = 70 * t + 46
        x = (n + 14) // 5
        if (1 + n * x) % 14 != 0:
            bad += 1
    assert bad == 50
    # (ii) a perturbed witness is rejected
    x, y, z = lean_triple(35, 31, 31)
    assert is_solution(31, x, y, z) and not is_solution(31, x, y + 1, z)
    # (iii) the 16 mod 35 formula with the wrong parity branch gives a non-integer half
    assert all(((35 * t + 17) * (t + 1)) % 2 == 1 for t in range(0, 50, 2))
    # (iv) the excluded residues: is the statement's exclusion needed for THIS proof?  n = 71 (1 mod 7)
    #      and n = 91 (0 mod 7) lie in none of the five classes
    for n in (71, 91, 141, 161):
        assert not any(n % M == r for (M, r) in CLASSES)
    print("E: negative controls behave (wrong data rejected; 46 mod 70 fails for the 11-mod-70 recipe)")

    print("RESULT:", "no counterexample, all checks passed" if ok else "FAILURE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
