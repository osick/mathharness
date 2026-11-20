"""Numerical check of Statement 14b (A1 classes through an integer core point).

A1 letters (e, f, t), t | e+f, a = (e+f)/t, class -a mod 5ef.  Write 5ef = Q*m2, Q = q^k, q !| m2.
The class contains the point (x at q, 1 at all other primes) iff m2 | a+1 and Q | a+x.
Claim: if 0 < x < q, x != 1, and q does not divide gcd(e, f, t) (primitive triple), then Q <= 2x^2 + 3x.

    python3 search/check14.py 19 3000
"""
import sys

q = int(sys.argv[1])
B = int(sys.argv[2])
found = {}
worst = 0
for e in range(1, B + 1):
    for f in range(e, B + 1):
        if (e * f) % q:
            continue
        P = 5 * e * f
        Q = 1
        while P % (Q * q) == 0:
            Q *= q
        m2 = P // Q
        s = e + f
        t = 1
        while True:
            if s % t == 0:
                a = s // t
                if a + 1 < m2:
                    break
                if (a + 1) % m2 == 0:
                    x = (-a) % Q
                    if 2 <= x < q:
                        prim = not (e % q == 0 and f % q == 0 and t % q == 0)
                        found.setdefault(x, []).append((e, f, t, a, Q, prim))
                        if prim:
                            assert Q <= 2 * x * x + 3 * x, (e, f, t, a, Q, x)
                            worst = max(worst, Q / (2 * x * x + 3 * x))
            t += 1
            if t > s:
                break
for x in sorted(found):
    L = found[x]
    print("x =", x, ":", len(L), "triples; levels Q:", sorted({l[4] for l in L}),
          "primitive Q:", sorted({l[4] for l in L if l[5]}), "e.g.", L[0][:5])
print("residues x in 2..%d with no A1 class through the integer point:" % (q - 1),
      [x for x in range(2, q) if x not in found])
print("max Q/(2x^2+3x) over primitive triples: %.3f" % worst)
