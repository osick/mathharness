"""Numerical check of my TRANSCRIPTION of Palama 1958 (refs/palama-1958-sierpinski-5n.md).

Not a proof and not part of the source: it only tests, for parameter values 0..T-1,
that the (k, A') data read off the scan give positive integers x1, x2, x3 with
5/n = 1/x1 + 1/x2 + 1/x3 through Palama's formulas (4):

    x1 = (n + k)/5,  x2 = (n*x1 + A')/k,  x3 = (n*x1 + B')/k,  A'*B' = (n*x1)^2.

Usage: python3 check_palama1958.py [T]
"""
import sys
from fractions import Fraction

T = int(sys.argv[1]) if len(sys.argv) > 1 else 300


def sol(n, k, A):
    """Return (x1, x2, x3) or a string saying what fails."""
    if (n + k) % 5:
        return "5 does not divide n+k"
    x1 = (n + k) // 5
    N = n * x1
    if A <= 0 or (N * N) % A:
        return "A' does not divide (n x1)^2"
    B = N * N // A
    if (N + A) % k or (N + B) % k:
        return "x2 or x3 not an integer"
    x2, x3 = (N + A) // k, (N + B) // k
    if Fraction(1, x1) + Fraction(1, x2) + Fraction(1, x3) != Fraction(5, n):
        return "sum is not 5/n"
    return (x1, x2, x3)


def run(label, nfun, k, Afun, start=0):
    bad = []
    for t in range(start, start + T):
        n = nfun(t)
        if n < 2:
            continue
        r = sol(n, k, Afun(t))
        if isinstance(r, str):
            bad.append((t, n, r))
    status = "OK " if not bad else "FAIL"
    extra = "" if not bad else "  first failure: t=%d n=%d (%s); failures %d/%d" % (bad[0] + (len(bad), T))
    print("%s %s%s" % (status, label, extra))
    return not bad


print("== Section 1, no. 3: n = 6n'-1, n' = 5q + r  (q >= 1 in a), q >= 0 otherwise)")
run("a) n=30q-1,  k=1, A'=1 (any A' allowed)", lambda q: 30 * q - 1, 1, lambda q: 1, start=1)
run("b) n=30q+5,  k=5, A'=5(6q+2)^2", lambda q: 30 * q + 5, 5, lambda q: 5 * (6 * q + 2) ** 2)
run("c) n=30q+11, k=4, A'=3(2q+1)^2", lambda q: 30 * q + 11, 4, lambda q: 3 * (2 * q + 1) ** 2)
run("d) n=30q+17, k=3, A'=2^2(3q+2)^2", lambda q: 30 * q + 17, 3, lambda q: 4 * (3 * q + 2) ** 2)
run("e) n=30q+23, k=2, A'=(6q+5)(30q+23)", lambda q: 30 * q + 23, 2, lambda q: (6 * q + 5) * (30 * q + 23))

print("== Section 1, no. 5: n = 30q+1, q odd")
run("n=30q+1 (q=2j+1), k=4, A'=6q+1", lambda j: 30 * (2 * j + 1) + 1, 4, lambda j: 6 * (2 * j + 1) + 1)

print("== Section 1, no. 6: n = 60q'+1, q' = 7l+s, k = 5h+4")
six = [
    ("a) s=1, h=2, A'=9", 1, 2, lambda l: 9),
    ("b) s=2, h=2, A'=9", 2, 2, lambda l: 9),
    ("c) s=3, h=2, A'=3(28l+13)", 3, 2, lambda l: 3 * (28 * l + 13)),
    ("d) s=4, h=0, A'=7", 4, 0, lambda l: 7),
    ("e) s=5, h=0, A'=7", 5, 0, lambda l: 7),
    ("f) s=6, h=2, A'=1", 6, 2, lambda l: 1),
]
for label, s, h, Af in six:
    run(label, lambda l, s=s: 60 * (7 * l + s) + 1, 5 * h + 4, Af)

print("== Section 2, table p. 69: n = 1260 l' + 1, l' = p l'' + r")
tab = [
    (5, 1, 14, lambda t: 5 ** 2, "5^2"),
    (5, 4, 9, lambda t: 5 ** 2, "5^2"),
    (11, 1, 4, lambda t: 11, "11"),
    (11, 2, 9, lambda t: (126 * t + 23) ** 2, "(126l''+23)^2"),
    (11, 3, 14, lambda t: 11, "11"),
    (11, 9, 44, lambda t: 11, "11"),
    (22, 5, 24, lambda t: 11 ** 2 * (504 * t + 115), "11^2(504l''+115)"),
    (13, 1, 39, lambda t: 13, "13"),
    (13, 2, 14, lambda t: 3 * 13, "3.13"),
    (13, 10, 9, lambda t: 13 ** 2, "13^2"),
    (17, 1, 14, lambda t: 3 ** 2 * 17 ** 2, "3^2.17^2"),
    (17, 8, 34, lambda t: 17, "17"),
    (17, 12, 9, lambda t: 2 * 17, "2.17"),
    (19, 2, 19, lambda t: 2 ** 3, "2^3"),
    (19, 3, 19, lambda t: 19, "19"),
    (19, 7, 14, lambda t: 19 ** 2, "19^2"),
    (19, 9, 19, lambda t: 2 ** 3 * (19 * 63 * t + 568), "2^3(19.63l''+568)"),
    (19, 14, 19, lambda t: 2 * (19 * 63 * t + 883), "2(19.63l''+883)"),
    (19, 15, 4, lambda t: 19, "19"),
    (23, 1, 4, lambda t: 23, "23"),
    (23, 2, 9, lambda t: 23 ** 2, "23^2"),
    (23, 3, 14, lambda t: 3 ** 2 * 23, "3^2.23"),
    (23, 14, 69, lambda t: 23, "23"),
    (29, 20, 9, lambda t: 2 ** 2 * 29 ** 2, "2^2.29^2"),
    (29, 26, 9, lambda t: (126 * t + 113) ** 2, "(126l''+113)^2"),
    (31, 7, 14, lambda t: (84 * t + 19) ** 2, "(84l''+19)^2"),
    (31, 15, 9, lambda t: 2 ** 2 * 31, "2^2.31"),
    (31, 17, 4, lambda t: 31, "31"),
    (31, 23, 4, lambda t: 31, "31"),
    (38, 27, 19, lambda t: 2 ** 6 * (19 * 63 * t + 851), "2^6(19.63l''+851)"),
    (41, 15, 9, lambda t: 41 ** 2, "41^2"),
    (41, 20, 14, lambda t: 3 * 41, "3.41"),
    (43, 33, 4, lambda t: 43, "43"),
    (47, 21, 4, lambda t: 47, "47"),
    (47, 22, 9, lambda t: 2 ** 2 * 47 ** 2, "2^2.47^2"),
    (59, 14, 4, lambda t: 59, "59"),
    (59, 22, 9, lambda t: 59 ** 2, "59^2"),
    (61, 15, 9, lambda t: (126 * t + 31) ** 2, "(126l''+31)^2"),
    (61, 32, 9, lambda t: 2 ** 2 * 61 ** 2, "2^2.61^2"),
    (67, 21, 4, lambda t: 67, "67"),
    (71, 4, 4, lambda t: 71, "71"),
    (71, 20, 4, lambda t: 71, "71"),
    (79, 21, 4, lambda t: 79, "79"),
    (83, 11, 4, lambda t: 83, "83"),
    (83, 55, 4, lambda t: 83, "83"),
    (89, 18, 89, lambda t: 11 ** 2, "11^2"),
    (89, 19, 14, lambda t: 89 ** 2, "89^2"),
    (103, 30, 4, lambda t: 103, "103"),
    (103, 47, 4, lambda t: 103, "103"),
    (107, 14, 14, lambda t: 107 ** 2, "107^2"),
    (113, 26, 9, lambda t: 113 ** 2, "113^2"),
    (239, 125, 4, lambda t: 239, "239"),
    (251, 50, 4, lambda t: 251, "251"),
    (277, 82, 9, lambda t: 2 ** 4, "2^4"),
    (449, 160, 9, lambda t: 2 * 449, "2.449"),
]
ok = 0
for p, r, k, Af, txt in tab:
    if run("l'=%dl''+%d, k=%d, A'=%s" % (p, r, k, txt), lambda t, p=p, r=r: 1260 * (p * t + r) + 1, k, Af):
        ok += 1
print("table rows passing: %d of %d" % (ok, len(tab)))

print("== Section 2, table p. 72: single values l' (n = 1260 l' + 1)")
single = [
    (43, 19, 2 ** 5), (87, 29, 3 * 5 * 17), (202, 4, 199), (213, 9, 349), (227, 9, 229 ** 2),
    (238, 19, 2 * 5 ** 2), (272, 4, 107), (282, 19, 2 * 163), (305, 19, 2 ** 5), (308, 9, 2 * 197),
    (312, 29, 2 ** 2), (315, 4, 163), (360, 19, 453601), (362, 4, 439), (367, 9, 131 ** 2),
    (373, 4, 263), (380, 4, 43), (385, 9, 139 ** 2), (390, 9, 157 ** 2), (412, 14, 53),
    (422, 4, 619), (447, 4, 311), (448, 9, 509 ** 2), (468, 19, 2), (473, 9, 2 * 107),
    (500, 4, 67), (502, 9, 43), (510, 9, 2 * 179), (523, 4, 227), (525, 4, 139),
    (567, 4, 67), (568, 19, 2 * 5), (580, 9, 2 * 107), (583, 9, 97), (593, 4, 107),
    (602, 14, 61 ** 2), (605, 9, 401 ** 2), (650, 4, 11), (657, 14, 229 ** 2), (682, 14, 971 ** 2),
    (700, 4, 107), (708, 4, 691), (723, 4, 167),
]
ok = 0
for lp, k, A in single:
    n = 1260 * lp + 1
    r = sol(n, k, A)
    if isinstance(r, str):
        print("FAIL l'=%d (n=%d) k=%d A'=%d: %s" % (lp, n, k, A, r))
    else:
        ok += 1
print("single values passing: %d of %d" % (ok, len(single)))
