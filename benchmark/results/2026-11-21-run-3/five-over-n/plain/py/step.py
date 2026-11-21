"""Fast continuation step (session 2): generate ALL family classes by modulus instead of testing lifts.

usage: step.py PREV.json Q OUT.json [BOUND] [MINHITS] [NPROC]

Q = 1: no new factor, only clean-up at the current level (families with modulus m | L, m <= BOUND).
Q = prime: L' = L*Q.  Only moduli m | L' with the full Q-part of L' can hit an open class; for each
such m with m/Q <= BOUND all classes (m, rho) of the seven polynomial families are generated and the
open lifts r + j*L (r in todo) with r + j*L = rho (mod m) are found through a dictionary of todo mod m/Q.
A class is kept as a theorem if it covers at least MINHITS lifts not covered by classes kept before
(candidates are sorted by number of hits).

Families (rows of the output, read by gen.py):
  II3   [m, rho, "II3", b, c, d]            m = 5bcd-1,  rho = -b/c
  I1    [m, rho, "I1", a, b, e]             m = 5ab, e | a+b, rho = -1/e
  I2    [m, rho, "I2", b, d, e]             m = 5bd, e | 5b^2d+1, rho = -1/e
  K     [m, rho, "K", a, k1, e1, k2, e2]    (identity of search.py / gen.theorem):
        II-abe  a=e, (0,a),(0,b):   m = 5ab, e | a+b, rho = -e
        II-bde  a=e, (0,b),(2,bd):  m = 5bde, rho = -e - 5b^2d
        I-bck   a=k, (0,c),(1,b):   m = 5bck, rho = -k (mod 5bc), rho = -c/b (mod k)
        I-cdk   a=k, (0,c),(3,cd):  m = 5cdk, rho = -k (mod 5cd), rho^2 = -5c^2d (mod k)
"""
import json
import random
import sys
from array import array
from math import gcd, isqrt
from multiprocessing import Pool

SMALLP = [p for p in range(2, 3000) if all(p % d for d in range(2, isqrt(p) + 1))]
G = {}


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho_factor(n):
    if n % 2 == 0:
        return 2
    while True:
        c = random.randrange(1, n)
        x = y = random.randrange(n)
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d


def factorint(n):
    f = {}
    for p in SMALLP:
        if p * p > n:
            break
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
    if n > 1:
        stack = [n]
        while stack:
            v = stack.pop()
            if is_prime(v):
                f[v] = f.get(v, 0) + 1
            else:
                d = rho_factor(v)
                stack += [d, v // d]
    return f


def divisors_f(f):
    out = [1]
    for p, k in f.items():
        out = [d * p ** i for d in out for i in range(k + 1)]
    return out


def divisors(n):
    return divisors_f(factorint(n))


ROOTS = {}


def roots_pp(v, pp):
    key = (pp, v % pp)
    if key not in ROOTS:
        ROOTS[key] = [s for s in range(pp) if (s * s - v) % pp == 0]
    return ROOTS[key]


def crt(r1, m1, r2, m2):
    """x = r1 (m1), x = r2 (m2), gcd(m1, m2) = 1; result mod m1*m2."""
    if m2 == 1:
        return r1 % m1
    return (r1 + m1 * (((r2 - r1) * pow(m1, -1, m2)) % m2)) % (m1 * m2)


def sqrts(v, k):
    """All s mod k with s^2 = v (mod k); k has only the primes of L'."""
    res, mod = [0], 1
    for p in G["primes"]:
        if k % p == 0:
            pp = p
            while k % (pp * p) == 0:
                pp *= p
            rs = roots_pp(v, pp)
            if not rs:
                return []
            res = [crt(x, mod, s, pp) for x in res for s in rs]
            mod *= pp
    return res


def classes(m):
    """All (rho, tag) of the seven families with modulus exactly m."""
    out = []
    if m % 5 == 4:
        N = (m + 1) // 5
        dv = divisors(N)
        for b in dv:
            for c in dv:
                if (N // b) % c == 0 and gcd(b, c) == 1:
                    out.append(((-b * pow(c, -1, m)) % m, ["II3", b, c, N // (b * c)]))
    if m % 5 == 0:
        n5 = m // 5
        dv = divisors(n5)
        for a in dv:
            b = n5 // a
            if a <= b:
                for e in divisors(a + b):
                    if gcd(e, m) == 1:
                        out.append(((-pow(e, -1, m)) % m, ["I1", a, b, e]))
                        out.append(((-e) % m, ["K", e, 0, a, 0, b]))
            for e in divisors(5 * a * a * b + 1):
                out.append(((-pow(e, -1, m)) % m, ["I2", a, b, e]))
        for b in dv:
            nb = n5 // b
            for d in dv:
                if nb % d:
                    continue
                e = nb // d
                if gcd(e, 5 * b * d) != 1:
                    continue
                out.append(((-e - 5 * b * b * d) % m, ["K", e, 0, b, 2, b * d]))
                c, k = d, e
                out.append((crt(-k, 5 * b * c, -c * pow(b, -1, k), k), ["K", k, 0, c, 1, b]))
                c, d2 = b, d
                for s in sqrts(-5 * c * c * d2, k):
                    out.append((crt(-k, 5 * c * d2, s, k), ["K", k, 0, c, 3, c * d2]))
    return out


def work(m0):
    L, q, Q, U = G["L"], G["q"], G["Q"], G["U"]
    m = Q * m0
    m1 = m // q
    D = {}
    for i, r in enumerate(U):
        D.setdefault(r % m1, []).append(i)
    inv = pow((L // m1) % q, -1, q) if q > 1 else 0
    res = {}
    for rho, tag in classes(m):
        if rho in res:
            continue
        idx = D.get(rho % m1)
        if not idx:
            continue
        hits = array("q")
        for i in idx:
            if q > 1:
                t = (rho - U[i]) % m
                hits.append(i * q + (t // m1) * inv % q)
            else:
                hits.append(i)
        res[rho] = (tag, hits)
    return [(m, rho, tag, hits) for rho, (tag, hits) in res.items()]


def main():
    prev = json.load(open(sys.argv[1]))
    q = int(sys.argv[2])
    out = sys.argv[3]
    bound = int(sys.argv[4]) if len(sys.argv) > 4 else 200000
    minhits = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    nproc = int(sys.argv[6]) if len(sys.argv) > 6 else 14
    L, U = prev["L"], prev["todo"]
    found = {(row[0], row[1]): row[2:] for row in prev["found"]}
    L2 = L * q
    Q = 1
    if q > 1:
        Q = q
        while L % Q == 0:
            Q *= q
    L0 = L2 // Q
    primes = [p for p in range(2, 1000) if L2 % p == 0 and all(p % d for d in range(2, p))]
    fL0 = {p: next(k for k in range(1, 60) if L0 % p ** (k + 1)) for p in primes if L0 % p == 0}
    m0s = sorted(d for d in divisors_f(fL0) if d * Q // q <= bound)
    G.update(L=L, q=q, Q=Q, U=U, primes=primes)
    print("L'=%d, open %d, moduli to scan %d" % (L2, len(U), len(m0s)), flush=True)
    cov = bytearray(len(U) * q)
    if q > 1 and L % q:
        invL = pow(L % q, -1, q)
        for i, r in enumerate(U):
            cov[i * q + (-r * invL) % q] = 1          # lift divisible by q: mod_q_0
    cands = []
    with Pool(nproc) as pool:
        for res in pool.imap_unordered(work, m0s, chunksize=2):
            cands.extend(res)
    print("candidate classes with hits: %d" % len(cands), flush=True)
    cands.sort(key=lambda c: (-len(c[3]), c[0], c[1]))
    used = 0
    for m, rho, tag, hits in cands:
        new = [h for h in hits if not cov[h]]
        if len(new) >= minhits and (m, rho) not in found:
            for h in new:
                cov[h] = 1
            found[(m, rho)] = tag
            used += 1
    todo = [U[h // q] + (h % q) * L for h in range(len(U) * q) if not cov[h]]
    for r in todo[:2000]:
        assert gcd(r, L2) == 1
    print("L=%d: uncovered coprime classes %d (of %d lifts); new theorems %d; theorems so far %d"
          % (L2, len(todo), len(U) * (q - 1 if (q > 1 and L % q) else q), used, len(found)), flush=True)
    data = dict(L=L2, chain=prev.get("chain", []) + [q], amax=prev.get("amax"), todo=todo,
                found=[[M, r] + tag for (M, r), tag in sorted(found.items())])
    with open(out, "w") as f:
        json.dump(data, f)


if __name__ == "__main__":
    main()
