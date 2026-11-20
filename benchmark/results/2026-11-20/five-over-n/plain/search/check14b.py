"""B2 classes through the integer core point P_x (x at q, 1 at all other primes).

B2 letters (e, f, t): by 12b e | f+t, s = (f+t)/e, class -1/s mod 5ft.  In "A1 notation"
(E, F, T) = (f, t, e), a = s = (E+F)/T, 5EF = Q*m2 (Q = q^k, q !| m2):
    the class contains P_x  iff  m2 | a + 1  and  Q | x*a + 1.

(i)  brute force over E <= F <= B;
(ii) parametrised search (see NOTES, session 6): i = (a+1)/m2, T + x*E = Q*h, with i, h, T small,
     for all levels k <= K.  Every hit is re-tested from the definition.

    python3 search/check14b.py 19 2000 8 40
"""
import sys

q = int(sys.argv[1])
B = int(sys.argv[2])
K = int(sys.argv[3])
S = int(sys.argv[4])


def test(E, F, T):
    """returns (x, Q) if the triple is a class through some P_x with 2 <= x < q, else None"""
    if E < 1 or F < 1 or T < 1 or (E + F) % T:
        return None
    a = (E + F) // T
    P = 5 * E * F
    Q = 1
    while P % (Q * q) == 0:
        Q *= q
    if Q == 1:
        return None
    m2 = P // Q
    if (a + 1) % m2 or a % q == 0:
        return None
    x = (-pow(a, -1, Q)) % Q
    if 2 <= x < q:
        return (x, Q)
    return None


brute = {}
for E in range(1, B + 1):
    for F in range(E, B + 1):
        if (E * F) % q:
            continue
        s = E + F
        m2 = 5 * E * F
        while m2 % q == 0:
            m2 //= q
        T = 1
        while T <= s:
            if s % T == 0:
                a = s // T
                if a + 1 < m2:
                    break
                r = test(E, F, T)
                if r:
                    brute.setdefault(r[0], set()).add((E, F, T, r[1]))
            T += 1
print("(i) brute force, E <= F <=", B)
for x in sorted(brute):
    print("  x =", x, sorted(brute[x]))

par = {}
for k in range(1, K + 1):
    Q = q ** k
    for x in range(2, q):
        for h in range(1, S + 1):
            for T in range(1, S + 1):
                if (Q * h - T) % x:
                    continue
                E = (Q * h - T) // x
                if E < 1:
                    continue
                for i in range(1, S + 1):
                    D = 5 * i * E * T - Q
                    if D < 1 or (5 * i * E * E + Q) % D:
                        continue
                    a = (5 * i * E * E + Q) // D
                    F = a * T - E
                    for (E1, F1) in ((E, F), (F, E)):
                        r = test(E1, F1, T)
                        if r and r[0] == x:
                            par.setdefault(x, set()).add((min(E, F), max(E, F), T, r[1]))
print("(ii) parametrised, levels k <=", K, ", i, h, T <=", S)
for x in sorted(par):
    print("  x =", x, sorted(par[x]))
miss = {x: sorted(t for t in brute[x] if t not in par.get(x, ()) and not (t[0] % q == 0 and t[1] % q == 0))
        for x in brute}
print("primitive brute-force triples missing in (ii):", {x: v for x, v in miss.items() if v})
print("x without any B2 class found:", [x for x in range(2, q) if x not in par and x not in brute])
