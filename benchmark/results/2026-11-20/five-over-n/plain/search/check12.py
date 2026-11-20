"""exact checks of the two single-class claims of result.md, Statement 12c."""
L = 121687020
n0 = 56805841
for j in range(47):
    n = n0 + L * j
    if n % 47 == 1:
        ok = []
        for k in range(4):
            nn = n + L * 47 * k; e, w, t = 316, 1, 13; mm = 5 * e * w * t - 1
            f, rem = divmod(nn * t + e, mm)
            ok.append(rem == 0 and f > 0 and 5 * e * f * w * t == nn * t + e + f)
        print("56805841: j =", j, "in class 14195 mod 20539:", n % 20539 == 14195, n % 19, n % 23, ok)
n0 = 95233321
for j in range(29):
    n = n0 + L * j
    if n % 29 == 1:
        ok = []
        for k in range(4):
            nn = n + L * 29 * k; a, e, w = 1449, 58, 1
            f, r1 = divmod(nn + a, 5 * e * w); t, r2 = divmod(e + nn * f, a)
            ok.append(r1 == 0 and r2 == 0 and 5 * e * f * w * t == nn * (t + f) + e)
        print("95233321: j =", j, "in class 164431 mod 420210:", n % 420210 == 164431, ok)
