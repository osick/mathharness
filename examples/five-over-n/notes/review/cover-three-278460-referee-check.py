"""Referee scratch check for cover-three-278460 (written by the referee, independent of the author's code)."""
L = 278460
E = [1, 13861, 22681, 25201, 32761, 46621, 47881, 64261, 65521, 71821, 88201, 90721, 97021,
     98281, 107101, 114661, 120961, 128521, 129781, 131041, 139861, 153721, 161281, 162541, 163801,
     172621, 194041, 195301, 196561, 219241, 221761, 228061, 235621, 238141, 243181, 259561, 260821,
     262081, 270901]
assert len(E) == 39 and len(set(E)) == 39 and all(0 <= e < L for e in E)
assert L == 2**2 * 3**2 * 5 * 7 * 13 * 17

# (M, r, b, d, k, (a1, a0), (c1, c0)) : n = M t + r, a = a1 t + a0, c = c1 t + c0
rows = [
    (130, 41, 13, 2, 19, (19, 6), (1, 1)),
    (130, 61, 26, 1, 49, (49, 23), (1, 1)),
    (130, 81, 26, 1, 69, (69, 43), (1, 1)),
    (130, 111, 13, 2, 89, (89, 76), (1, 1)),
    (170, 111, 17, 2, 49, (49, 32), (1, 1)),
    (170, 121, 17, 2, 59, (59, 42), (1, 1)),
    (255, 91, 51, 1, 14, (14, 5), (1, 4)),
    (255, 241, 51, 1, 929, (929, 878), (1, 1)),
    (510, 211, 17, 6, 29, (29, 12), (1, 1)),
    (510, 481, 17, 6, 299, (299, 282), (1, 1)),
]
# the "check" column of the table, as printed: (coefficient of t, constant) of a+b and of nk+1
printed = [
    ((19, 19), (2470, 780)), ((49, 49), (6370, 2990)), ((69, 69), (8970, 5590)), ((89, 89), (11570, 9880)),
    ((49, 49), (8330, 5440)), ((59, 59), (10030, 7140)), ((14, 56), (3570, 1275)), ((929, 929), (236895, 223890)),
    ((29, 29), (14790, 6120)), ((299, 299), (152490, 143820)),
]
for (M, r, b, d, k, (a1, a0), (c1, c0)), ((s1, s0), (p1, p0)) in zip(rows, printed):
    assert M == 5 * b * d and L % M == 0 and 0 <= r < M
    assert (5 * b * b * d + 1) % k == 0
    m = (5 * b * b * d + 1) // k
    assert (-m) % M == r, (M, r, m)
    # Step 1 formulas: c = (n+m)/(5bd), a = ck - b
    assert (r + m) % M == 0 and c0 == (r + m) // M and c1 == 1
    assert a1 == c1 * k and a0 == c0 * k - b
    # identities in t, coefficientwise
    assert (a1, a0 + b) == (s1, s0) == (c1 * k, c0 * k)
    assert (M * k, r * k + 1) == (p1, p0) == (5 * a1 * b * d, 5 * a0 * b * d)
    assert a0 > 0 and c0 > 0 and b > 0 and d > 0 and k > 0
    # and the actual decomposition of case (C)
    for t in range(0, 200):
        n = M * t + r
        a = a1 * t + a0
        c = c1 * t + c0
        assert a + b == c * k and n * k + 1 == 5 * a * b * d
        x, y, z = a * b * d * n, a * c * d, b * c * d
        assert x > 0 and y > 0 and z > 0
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
print("Step 2: ten rows ok")

cls = [(row[0], row[1]) for row in rows]
unc = [e for e in E if not any(e % M == r for M, r in cls)]
print("residues of E1 in none of the ten classes:", unc)
assert unc == [1, 98281, 114661]

tab = """13861 130 106 81|22681 130 174 61|25201 130 193 111|32761 170 192 121|46621 130 358 81|47881 130 368 41
64261 130 494 41|65521 255 256 241|71821 130 552 61|88201 130 678 61|90721 130 697 111|97021 130 746 41
107101 130 823 111|120961 130 930 61|128521 130 988 81|129781 130 998 41|131041 510 256 481|139861 130 1075 111
153721 130 1182 61|161281 130 1240 81|162541 130 1250 41|163801 255 642 91|172621 130 1327 111|194041 130 1492 81
195301 130 1502 41|196561 510 385 211|219241 130 1686 61|221761 130 1705 111|228061 130 1754 41|235621 130 1812 61
238141 130 1831 111|243181 130 1870 81|259561 130 1996 81|260821 130 2006 41|262081 170 1541 111|270901 130 2083 111"""
S = set()
for it in tab.replace("\n", "|").split("|"):
    e, M, q, r = map(int, it.split())
    assert e == M * q + r and (M, r) in cls and e in E, it
    S.add(e)
assert S == set(E) - {1, 98281, 114661} and len(S) == 36
print("Step 3: 36 entries ok")


# Refutation attempt: brute-force search for a solution of 5xyz = n(yz+xz+xy) for sample n covered by the claim.
def solvable(n):
    # x <= y <= z, 1/x < 5/n <= 3/x  => n/5 < x <= 3n/5
    from math import isqrt
    for x in range(n // 5 + 1, 3 * n // 5 + 1):
        # 5/n - 1/x = (5x - n)/(nx) = p/q ; 1/y + 1/z = p/q, y <= 2q/p
        p, q = 5 * x - n, n * x
        if p <= 0:
            continue
        y = max(x, q // p + 1)
        while p * y <= 2 * q:
            num, den = q * y, p * y - q
            if den > 0 and num % den == 0:
                return (x, y, num // den)
            y += 1
    return None


bad = []
excl = {1, 98281, 114661}
for n in range(2, 1500):
    if n % L in excl:
        continue
    s = solvable(n)
    if s is None:
        bad.append(n)
    else:
        x, y, z = s
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
print("n in [2,1500) claimed solvable but with no solution found:", bad)
