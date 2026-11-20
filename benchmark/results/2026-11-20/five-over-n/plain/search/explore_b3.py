"""EXPLORATION (session 6, not a proof): B3 classes through an integer core point, case Q | f.

B3 letters (a, f, w), f = Q*y, m2 = 5wy, a | 1 + 5 w y^2 Q^2, a = -1 mod 5wy, a = -x mod Q.
With a = 5wy*j - 1, cofactor a' = 5wy*j' - 1, D = 5wjj' - Q^2 = (j + j')/y, z = (j + x j')/Q,
g = (a + x)/Q one gets (derivation in NOTES.md, session 6):
    M = 5wxyz - (x-1)g,  N = 5wz^2 + (x-1)^2,
    Xi = 5w (x(x-1)y + gz)(5wyz^2 - gz - (x-1)y) - M^2,     Q = M*N / Xi,   D = Q*N/M.
So (w, y, z, g) determine Q.  This script enumerates small (w, y, z, g), any integer Q >= 2 (not only
prime powers), verifies each hit from the definition and prints the largest Q per x.

    python3 search/explore_b3.py 10
"""
import sys

R = int(sys.argv[1])
for x in range(2, 19):
    best = (0, None)
    hits = 0
    pp = set()
    for w in range(1, R + 1):
        for y in range(1, R + 1):
            for z in range(1, R + 1):
                N = 5 * w * z * z + (x - 1) ** 2
                top = 5 * w * x * y * z
                for g in range(1, 5 * w * y * z):
                    M = top - (x - 1) * g
                    if M <= 0:
                        break
                    Xi = 5 * w * (x * (x - 1) * y + g * z) * (5 * w * y * z * z - g * z - (x - 1) * y) - M * M
                    if Xi <= 0 or (M * N) % Xi:
                        continue
                    Q = M * N // Xi
                    if Q < 2 or (Q * N) % M:
                        continue
                    D = Q * N // M
                    if (x * D * y - Q * z) % (x - 1) or (Q * z - D * y) % (x - 1):
                        continue
                    j = (x * D * y - Q * z) // (x - 1)
                    j2 = (Q * z - D * y) // (x - 1)
                    if j < 1 or j2 < 1:
                        continue
                    a = 5 * w * y * j - 1
                    S0 = 1 + 5 * w * y * y * Q * Q
                    if S0 % a or (a + x) % Q or (a + x) // Q != g:
                        continue
                    hits += 1
                    if Q > best[0]:
                        best = (Q, (w, y, z, g, a))
                    if Q % 19 == 0:
                        pp.add((Q, w, y, a))
    print("x = %2d: %4d solutions, largest Q = %s at (w,y,z,g,a) = %s; Q divisible by 19: %s"
          % (x, hits, best[0], best[1], sorted(pp)[:6]))
