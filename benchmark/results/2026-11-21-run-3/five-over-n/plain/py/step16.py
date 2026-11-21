"""Session 5: the classes of family I-cdk with 16 || k, which step.py cannot see.

step.py lists a class of I-cdk (parameters c, d, k; n = -k mod 5cd, n^2 = -5c^2 d mod k) under the
modulus 5cdk.  For k = 16*k0 (k0 odd) this modulus contains 2^4 and does not divide L (L contains
2^3 only).  But for odd n the residue n^2 mod 16 depends on n mod 8 only, so the class is a union of
classes modulo m = 5cd * 8 * k0 = 5cdk/2, and m can divide L.

usage: step16.py PREV.json OUT.json [BOUND] [MINHITS] [NPROC]
Same file formats as step.py (rows [m, rho, "K", k, 0, c, 3, c*d], read by gen.py).
"""
import json
import sys
from math import gcd
from multiprocessing import Pool

import step
from step import crt, divisors_f, sqrts

G = step.G


def classes16(m):
    """All (rho, tag) of I-cdk with k = 16*k0, modulus m = 40*c*d*k0 (m/8 odd)."""
    out = []
    if m % 40 or m % 16 == 0:
        return out
    n0 = m // 40
    dv = step.divisors(n0)
    for c in dv:
        for d in dv:
            if (n0 // c) % d:
                continue
            k0 = n0 // (c * d)
            if gcd(k0, 5 * c * d) != 1:
                continue
            k = 16 * k0
            v = -5 * c * c * d
            v16 = v % 16
            if v16 == 1:
                r8 = (1, 7)
            elif v16 == 9:
                r8 = (3, 5)
            else:
                continue
            for s in sqrts(v, k0):
                base = crt(-k, 5 * c * d, s, k0)
                for e in r8:
                    rho = crt(base, 5 * c * d * k0, e, 8)
                    for j in range(3):                      # brute-force check of the family condition
                        n = rho + j * m
                        x, rem = divmod(n + k, 5)
                        assert rem == 0 and x % (c * d) == 0
                        b = x // (c * d)
                        assert (c + b * n) % k == 0, (m, rho, c, d, k)
                    out.append((rho, ["K", k, 0, c, 3, c * d]))
    return out


def work(m):
    U = G["U"]
    cl = {}
    for rho, tag in classes16(m):
        cl.setdefault(rho, tag)
    if not cl:
        return []
    hits = {}
    for i, r in enumerate(U):
        x = r % m
        if x in cl:
            hits.setdefault(x, []).append(i)
    return [(m, rho, cl[rho], h) for rho, h in hits.items()]


def main():
    prev = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    bound = int(sys.argv[3]) if len(sys.argv) > 3 else 1000000
    minhits = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    nproc = int(sys.argv[5]) if len(sys.argv) > 5 else 14
    L, U = prev["L"], prev["todo"]
    found = {(row[0], row[1]): row[2:] for row in prev["found"]}
    primes = [p for p in range(2, 1000) if L % p == 0 and all(p % d for d in range(2, p))]
    fL = {p: next(k for k in range(1, 60) if L % p ** (k + 1)) for p in primes}
    assert fL[2] == 3
    ms = sorted(d for d in divisors_f(fL) if d % 40 == 0 and d % 16 and d <= bound)
    G.update(L=L, U=U, primes=primes)
    print("L=%d, open %d, moduli to scan %d" % (L, len(U), len(ms)), flush=True)
    cands = []
    ncl = 0
    with Pool(nproc) as pool:
        for res in pool.imap_unordered(work, ms, chunksize=2):
            cands.extend(res)
    print("candidate classes with hits: %d" % len(cands), flush=True)
    cands.sort(key=lambda c: (-len(c[3]), c[0], c[1]))
    print("largest hit counts:", [(c[0], c[1], len(c[3])) for c in cands[:12]])
    cov = bytearray(len(U))
    used = 0
    for m, rho, tag, hits in cands:
        new = [h for h in hits if not cov[h]]
        if len(new) >= minhits and (m, rho) not in found:
            for h in new:
                cov[h] = 1
            found[(m, rho)] = tag
            used += 1
    todo = [U[h] for h in range(len(U)) if not cov[h]]
    print("L=%d: uncovered %d (of %d); new theorems %d; theorems so far %d"
          % (L, len(todo), len(U), used, len(found)), flush=True)
    data = dict(L=L, chain=prev.get("chain", []) + ["k16"], amax=prev.get("amax"), todo=todo,
                found=[[M, r] + tag for (M, r), tag in sorted(found.items())])
    with open(out, "w") as f:
        json.dump(data, f)


if __name__ == "__main__":
    main()
