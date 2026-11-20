"""Session 8.  COMPLETE list of the residues rho mod Q (Q = p*q, default 209 = 11*19) such that the ball
(Q, rho) is covered by a class of a pure type A1, B2, A2, B3 whose modulus has T-part exactly Q
(T = {p, q}).  Bounds: result.md 15b.  usage: python3 search/pure209.py [p q]
Control: a brute-force box search for the same classes must give a subset.
"""
import sys
from math import gcd
from itertools import permutations

p, q = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (11, 19)
Q = p * q; N = Q * Q


def tsplit(m):
    mt = 1
    for r in (p, q):
        while m % r == 0:
            m //= r; mt *= r
    return mt, m


def divisors(n):
    ds = [1]; d = 2; m = n
    while d * d <= m:
        if m % d == 0:
            k = 0
            while m % d == 0:
                m //= d; k += 1
            ds = [x * d ** i for x in ds for i in range(k + 1)]
        d += 1
    if m > 1:
        ds = [x * y for x in ds for y in (1, m)]
    return ds


found = {}   # rho -> list of (family, letters)


def a1(e, f, t):
    if (e + f) % t: return
    a = (e + f) // t; m = 5 * e * f
    mt, m2 = tsplit(m)
    if mt != Q or gcd(a, m) != 1 or (a + 1) % m2: return
    found.setdefault((-a) % Q, []).append(("A1", (e, f, t)))
    found.setdefault((-pow(a, -1, Q)) % Q, []).append(("B2", (t, e, f)))


def a2(e, w, t):
    m = 5 * e * w * t - 1
    mt, m2 = tsplit(m)
    if mt != Q or (e + t) % m2: return
    found.setdefault((-e * pow(t, -1, Q)) % Q, []).append(("A2", (e, w, t)))


def b3(a, f, w):
    if (1 + 5 * f * f * w) % a: return
    mt, m2 = tsplit(5 * f * w)
    if mt != Q or (a + 1) % m2: return
    found.setdefault((-a) % Q, []).append(("B3", (a, f, w)))


# A1 (and B2): 5 x y z i = Q (x + y + z), x <= y <= z  =>  5 x y i <= 3 Q
B = 3 * Q // 5
for x in range(1, B + 1):
    for y in range(x, B // x + 1):
        for i in range(1, B // (x * y) + 1):
            D = 5 * x * y * i - Q
            if D > 0 and (Q * (x + y)) % D == 0:
                z = Q * (x + y) // D
                if z >= y:
                    for e, f, t in set(permutations((x, y, z))):
                        a1(e, f, t)
# A2: (5 e w t - 1) g = Q (e + t); x = min(e, t), y = max:  y (5 x w g - Q) = Q x + g,  g (5 x w - 1) <= 2 Q
for x in range(1, 2 * Q + 1):
    for w in range(1, (2 * Q + 1) // (5 * x) + 2):
        if 5 * x * w - 1 > 2 * Q: break
        for g in range(1, 2 * Q // (5 * x * w - 1) + 1):
            D = 5 * x * w * g - Q
            if D > 0 and (Q * x + g) % D == 0:
                y = (Q * x + g) // D
                if y >= x:
                    a2(x, w, y); a2(y, w, x)
# B3: f (5 w j j' - N) = Q (j + j'), a = M'j - 1, a' = M'j' - 1, M' = 5fw/Q.  j = min(j, j').
def b3sol(f, w, j, jj):
    if f < 1 or jj < 1 or (5 * f * w) % Q: return
    M1 = 5 * f * w // Q
    a = M1 * j - 1; a2_ = M1 * jj - 1
    if a < 1 or a2_ < 1 or a * a2_ != 1 + 5 * f * f * w: return
    b3(a, f, w); b3(a2_, f, w)

nI = nII = 0
# case II: 5 w j <= 2Q:  D = 5wjf - Q divides Q (5 w j^2 + N)
for j in range(1, 2 * Q // 5 + 1):
    for w in range(1, 2 * Q // (5 * j) + 1):
        for D in divisors(Q * (5 * w * j * j + N)):
            if (D + Q) % (5 * w * j) == 0:
                f = (D + Q) // (5 * w * j)
                if (Q * j + N * f) % D == 0:
                    nII += 1
                    b3sol(f, w, j, (Q * j + N * f) // D)
# case I: 5 w j > 2Q: j' (5wj - 2Q) <= N, j <= j'
j = 1
while True:
    wmin = 2 * Q // (5 * j) + 1
    if j * (5 * wmin * j - 2 * Q) > N: break
    w = wmin
    while j * (5 * w * j - 2 * Q) <= N:
        c = 5 * w * j - 2 * Q
        for jj in range(j, N // c + 1):
            den = 5 * w * j * jj - N
            if den > 0 and (Q * (j + jj)) % den == 0:
                nI += 1
                b3sol(Q * (j + jj) // den, w, j, jj)
        w += 1
    j += 1

# control: brute-force box
ctrl = set()
keep = found; found = {}
UV = 2500
for e in range(1, UV + 1):
    for f in range(e, UV // e + 1):
        if (5 * e * f) % Q == 0:
            for t in divisors(e + f):
                a1(e, f, t); a1(f, e, t)
        if (5 * e * f) % Q == 0:
            for a in divisors(1 + 5 * e * e * f): b3(a, e, f)
            for a in divisors(1 + 5 * f * f * e): b3(a, f, e)
for e in range(1, 400):
    for w in range(1, 400 // e + 1):
        for t in range(1, 40000 // (e * w) + 1):
            if (5 * e * w * t - 1) % Q == 0:
                a2(e, w, t)
box = found; found = keep
missing = sorted(set(box) - set(found))
print("Q =", Q, "| residues covered by pure types with T-part exactly Q:", len(found), "of", (p - 1) * (q - 1))
print("B3 equation solutions: case I", nI, "case II", nII)
print("control (box search) residues:", len(box), "| in box but not in the complete list:", missing)
inv_closed = all(pow(r, -1, Q) in found for r in found)
print("list closed under inversion:", inv_closed)
print(sorted(found))
for r in [int(x) for x in sys.argv[3:]] or [192, 86, 102, 125, 159, 163, 135, 48, 97, 181]:
    print("  rho =", r, ":", found.get(r, "NOT covered by a pure type at this level")[:3] if r in found else "NOT covered by a pure type at this level")
