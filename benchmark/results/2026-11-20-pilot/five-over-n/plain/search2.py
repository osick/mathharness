"""Staged search. Usage: python3 search2.py L0 m1 m2 ...  (L0 = 278460 base, then multiply by m_i)
Certificates (coprime classes only need pairwise coprime u, v, s):
  A: (s,u,v), gcd(u,v)=1, s | u+v, gcd(s,5uv)=1 : n = -s mod 5uv
  B: (s,u,v) pairwise coprime, gcd(s,5)=1     : n = -s mod 5uv, n = -u/v mod s
Writes cover2.json with all chosen classes (including the stages before).
"""
import sys, json
from math import gcd


def divisors(n):
    ds = [1]
    m = n
    p = 2
    while p * p <= m:
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            ds = [d * p ** i for d in ds for i in range(e + 1)]
        p += 1
    if m > 1:
        ds = [d * q for d in ds for q in (1, m)]
    return sorted(ds)


def phi(n):
    r = n
    for p in set(q for q in divisors(n) if q > 1 and all(q % t for t in range(2, int(q ** .5) + 1))):
        r = r // p * (p - 1)
    return r


def cands_for(L):
    D = divisors(L // 5)
    cands = {}
    for u in D:
        for v in D:
            if gcd(u, v) != 1 or (L // 5) % (u * v):
                continue
            M1 = 5 * u * v
            if u <= v:
                for s in divisors(u + v):
                    if gcd(s, M1) == 1:
                        cands.setdefault((M1, (-s) % M1), ("A", s, u, v))
            rest = (L // 5) // (u * v)
            for s in divisors(L):
                if s == 1 or gcd(s, M1) != 1 or L % (M1 * s):
                    continue
                r2 = (-u * pow(v, -1, s)) % s
                M = M1 * s
                # crt
                t = ((r2 + s) * pow(M1, -1, s)) % s   # n = -s + M1*t,  -s + M1 t = r2 mod s
                r = (-s + M1 * t) % M
                assert r % s == r2 and (r + s) % M1 == 0
                if gcd(r, M) == 1:
                    cands.setdefault((M, r), ("B", s, u, v))
    return cands


def stage(L, U, chosen):
    """U: uncovered coprime residues mod L. Returns the still uncovered ones."""
    cands = cands_for(L)
    Ms = sorted(set(M for M, _ in cands))
    left = []
    have = set((M, r) for M, r, _ in chosen)
    for t in sorted(U):
        ok = False
        for M in Ms:
            if (M, t % M) in have:
                ok = True
                break
        if not ok:
            for M in Ms:
                if (M, t % M) in cands:
                    chosen.append((M, t % M, cands[(M, t % M)]))
                    have.add((M, t % M))
                    ok = True
                    break
        if not ok:
            left.append(t)
    return left


def main():
    L = 5
    U = [1, 2, 3, 4]
    chosen = []
    mults = [int(a) for a in sys.argv[1:]]
    U = stage(L, U, chosen)
    for m in mults:
        L2 = L * m
        U = [t + L * j for t in U for j in range(m) if gcd(t + L * j, L2) == 1]
        L = L2
        U = stage(L, U, chosen)
        print(f"L={L} phi={phi(L)} uncovered={len(U)} share_uncovered={len(U)/phi(L):.6%} theorems={len(chosen)}", file=sys.stderr)
    json.dump({"L": L, "chosen": chosen, "uncovered": U}, open("cover2.json", "w"))


if __name__ == '__main__':
    main()
