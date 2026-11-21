"""Session 5.  COMPLETE lists of the {5}-anchored classes of level P = 5^v of the families IIb, Ic, Id
(result.md Statement 14), cross-checked against the brute-force enumerator of reach2.py up to Mmax.

A class c mod M of Statement 4 is {5}-anchored of level P = 5^v if M = P*M', 5 does not divide M', c = 1 mod M'.

IIb (w, Y, k; M = 5wYk; c = -k - 5wY^2) and Ic (w, h, c0, X0; M = 5whc0; c = 5whX0 - c0), with Y := h, K := k or c0:
  M' = A*B, 5wY = A*P1, K = B*P2, P1*P2 = P (powers of 5; for Ic P2 = 1 and X0 = -h mod c0),
  A s = B P2 + 1,  B t = 1 + 5wY^2,  e := s t - P Y >= 1,  A e = t + P2,
  D := 5weY - P >= 1,  s D = P1 (e + P Y),  D | P1 (5we^2 + P^2),  D | P1 P (1 + 5wY^2),
  R1: 5wY <= P1, or R2: 5we <= P1 P, or R3: (5wY - P1)(5we - P1 P) <= P (5w + P1^2), both factors positive.
Id (X, h, c0, w0; M = 5Xhc0; c = 5 w0 X h - c0):
  M' = A*B, B = c0, 5Xh = A*P, B + 1 = A s, X + h = B t, m = min(X, h), m2 = B t - m:
  m t <= 4P/5,  (5 m t s - P) * m2 = P (m + t).
Every candidate is tested directly (membership in the family, level, anchoring), so the lists can only be
incomplete if the derivation is wrong; the brute-force comparison tests that.

usage: python3 level5.py v [Mmax]
"""
import sys
from math import gcd, isqrt

v = int(sys.argv[1])
Mmax = int(sys.argv[2]) if len(sys.argv) > 2 else 0
P = 5 ** v


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b'\x00\x00'
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


PR = primes_upto(300000)


def divisors(parts):
    """all divisors of the product of the integers in parts (each < 9e10)"""
    f = {}
    for n in parts:
        for p in PR:
            if p * p > n:
                break
            while n % p == 0:
                f[p] = f.get(p, 0) + 1
                n //= p
        if n > 1:
            assert n < 9 * 10 ** 10
            f[n] = f.get(n, 0) + 1
    ds = [1]
    for p, e in f.items():
        ds = [d * p ** j for d in ds for j in range(e + 1)]
    return ds


iib, ic = {}, {}
ncand = 0


def check(P1, w, Y, e):
    global ncand
    D = 5 * w * e * Y - P
    if D < 1:
        return
    num = P1 * (e + P * Y)
    if num % D:
        return
    ncand += 1
    s = num // D
    if (5 * w * Y) % P1:
        return
    A = 5 * w * Y // P1
    if A % 5 == 0:
        return
    P2 = P // P1
    t = A * e - P2
    if t < 1:
        return
    B, rem = divmod(A * s - 1, P2)
    if rem or B < 1 or B % 5 == 0:
        return
    K = B * P2
    M = 5 * w * Y * K
    assert M == P * A * B
    c = (-K - 5 * w * Y * Y) % M
    if (c - 1) % (A * B) == 0:
        iib[(M, c)] = (w, Y, K)
    if P2 == 1 and gcd(K, 5 * w) == 1:
        X0 = (-Y) % K if K > 1 else 1
        if (1 + 5 * w * X0 * X0) % K == 0:
            c = (5 * w * Y * X0 - K) % M
            if (c - 1) % (A * B) == 0:
                ic[(M, c)] = (w, Y, K, X0)


for i in range(0, v + 1):
    P1 = 5 ** i
    # R1
    for w in range(1, P1 // 5 + 1):
        for Y in range(1, P1 // (5 * w) + 1):
            for D in divisors([P1, P, 1 + 5 * w * Y * Y]):
                if (D + P) % (5 * w * Y) == 0:
                    check(P1, w, Y, (D + P) // (5 * w * Y))
    # R2
    for w in range(1, P1 * P // 5 + 1):
        for e in range(1, P1 * P // (5 * w) + 1):
            for D in divisors([P1, 5 * w * e * e + P * P]):
                if (D + P) % (5 * w * e) == 0:
                    check(P1, w, (D + P) // (5 * w * e), e)
    # R3
    for w in range(1, (P1 + P1 * P + P) // 5 + 2):
        lim = P * (5 * w + P1 * P1)
        for Y in range(P1 // (5 * w) + 1, (lim + P1) // (5 * w) + 1):
            f1 = 5 * w * Y - P1
            for e in range(P1 * P // (5 * w) + 1, (lim // f1 + P1 * P) // (5 * w) + 1):
                D = 5 * w * e * Y - P
                if (P1 * (e + P * Y)) % D == 0:
                    check(P1, w, Y, e)

idd = {}
for m in range(1, 4 * P // 5 + 1):
    for t in range(1, 4 * P // (5 * m) + 1):
        for s in range(P // (5 * m * t) + 1, (P * (m + t) + P) // (5 * m * t) + 1):
            G = 5 * m * t * s - P
            if G < 1 or (P * (m + t)) % G:
                continue
            m2 = P * (m + t) // G
            if (m2 + m) % t:
                continue
            B = (m2 + m) // t
            if B % 5 == 0 or (B + 1) % s:
                continue
            A = (B + 1) // s
            if A % 5 == 0:
                continue
            for X, h in {(m, m2), (m2, m)}:
                if 5 * X * h != A * P or gcd(B, 5 * X) != 1:
                    continue
                w0 = (-pow(5 * X * X, -1, B)) % B if B > 1 else 1
                if w0 == 0:
                    w0 = B
                M = 5 * X * h * B
                c = (5 * w0 * X * h - B) % M
                if (c - 1) % (A * B) == 0:
                    idd[(M, c)] = (X, h, B, w0)

print('level P = %d; candidates (w, Y, e) passing the divisibility s: %d' % (P, ncand))
allres = {}
for name, sol in (('IIb', iib), ('Ic', ic), ('Id', idd)):
    res = sorted({c % P for M, c in sol})
    r1 = [r for r in res if r % 5 == 1]
    print('%s: %d anchored classes of level %d; largest modulus %d; %d residues mod %d reached; those = 1 mod 5: %s'
          % (name, len(sol), P, max([M for M, c in sol] + [0]), len(res), P, r1))
    for (M, c), par in sorted(sol.items()):
        if c % 5 == 1:
            allres.setdefault(c % P, []).append((M // P, name, par))
print('classes through residues = 1 mod 5 (residue: smallest cofactors M\', family, parameters):')
for r in sorted(allres):
    lst = sorted(allres[r])
    print('  %d mod %d: %d classes; %s' % (r, P, len(lst), lst[:3]))

if Mmax:
    import reach2
    brute = {'IIb': set(), 'Ic': set(), 'Id': set()}

    def want(M):
        return M % P == 0 and (M // P) % 5 != 0

    def rec(c, M, fam, params):
        if fam in brute and (c - 1) % (M // P) == 0:
            brute[fam].add((M, c % M))

    reach2.enum_classes(Mmax, want, rec, lambda M: M // P)
    for name, sol in (('IIb', iib), ('Ic', ic), ('Id', idd)):
        tg = {k for k in sol if k[0] <= Mmax}
        print('%s: brute force up to %d: %d classes; targeted in that range: %d; equal: %s; only brute: %s; only targeted: %s'
              % (name, Mmax, len(brute[name]), len(tg), brute[name] == tg, sorted(brute[name] - tg)[:6],
                 sorted(tg - brute[name])[:6]))
