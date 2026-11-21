"""Full search: congruence families (Type I / Type II parametrisations) + constant-a search.

usage: search2.py CHAIN AMAX OUT.json     e.g.  search2.py 1,4,3,3,7,13,17 400 found.json

Families (all for the Lean lemmas keyI / keyII, parameters as in result.md):
  II3 (b,c,d): m = 5bcd-1,  n = -b/c mod m          (a = (cn+b)/m, e = (n+5b^2d)/m)
  I1  (a,b,e): e | a+b,     n = -1/e mod 5ab        (d = (ne+1)/(5ab), c = (a+b)/e)
  I2  (b,d,e): e | 5b^2d+1, n = -1/e mod 5bd        (a = (ne+1)/(5bd), c = (a+b)/e)
Fallback "K": search.find_identity (lemma key, constant a).
"""
import sys
import json
from math import gcd
from search import divisors, find_identity, minimize


CAP = 10**7   # families I1/I2 are only tabulated for a*b (resp. b*d) up to CAP (speed)


def family_table(L, emax=3000):
    """All congruence families with modulus dividing L:  {modulus: {residue: tag}}."""
    table = {}

    def put(m, rho, tag):
        table.setdefault(m, {}).setdefault(rho, tag)

    for m in divisors(L):
        if m % 5 == 4:
            K = (m + 1) // 5
            for b in divisors(K):
                for c in divisors(K // b):
                    d = K // (b * c)
                    put(m, (-b * pow(c, -1, m)) % m, ["II3", b, c, d])
    if L % 5 == 0:
        div5 = divisors(L // 5)
        for a in div5:
            for b in div5:
                if b < a or (L // 5) % (a * b) or a * b > CAP:
                    continue
                m = 5 * a * b
                for e in divisors(a + b):
                    if gcd(e, m) == 1:
                        put(m, (-pow(e, -1, m)) % m, ["I1", a, b, e])
        for b in div5:
            for d in div5:
                if (L // 5) % (b * d) or b * d > CAP:
                    continue
                m = 5 * b * d
                N = 5 * b * b * d + 1
                es = set()
                for e in range(1, min(N, emax) + 1):
                    if N % e == 0:
                        es.add(e)
                        es.add(N // e)
                for e in es:
                    put(m, (-pow(e, -1, m)) % m, ["I2", b, d, e])
    return table


def lookup(table, mods, r):
    for m in mods:
        tag = table[m].get(r % m)
        if tag is not None:
            return m, r % m, tag
    return None


def run(chain, amax, verbose=True, use_k=True, start=None):
    """start = (L, todo, found) continues an earlier run with the further steps in `chain`."""
    L = 5
    todo = [1, 2, 3, 4]
    found = {}
    if start is not None:
        L, todo, found = start
    for step in chain:
        newL = L * step
        table = family_table(newL)
        mods = sorted(table)
        nxt = []
        for r0 in todo:
            for j in range(step):
                r = r0 + j * L
                if gcd(r, newL) != 1:
                    continue
                hit = lookup(table, mods, r)
                if hit is not None:
                    found.setdefault((hit[0], hit[1]), hit[2])
                    continue
                ident = find_identity(r, newL, amax) if use_k else None
                if ident is None:
                    nxt.append(r)
                else:
                    r2, M2 = minimize(r, newL, ident)
                    a, (k1, e1), (k2, e2) = ident
                    found.setdefault((M2, r2), ["K", a, k1, e1, k2, e2])
        L = newL
        todo = nxt
        if verbose:
            print("L=%d: uncovered coprime classes %d; theorems so far %d; first: %s"
                  % (L, len(todo), len(found), todo[:8]), flush=True)
    return L, todo, found


def main():
    # optional 4th argument: an earlier OUT.json to continue from (CHAIN then lists only the new steps)
    chain = [int(s) for s in sys.argv[1].split(",")]
    amax = int(sys.argv[2])
    out = sys.argv[3]
    start = None
    if len(sys.argv) > 4:
        prev = json.load(open(sys.argv[4]))
        start = (prev["L"], prev["todo"], {(row[0], row[1]): row[2:] for row in prev["found"]})
        L, todo, found = run(chain, amax, start=start)
        chain = prev.get("chain", []) + chain
    else:
        L, todo, found = run(chain, amax)
    data = dict(L=L, chain=chain, amax=amax, todo=todo,
                found=[[M, r] + tag for (M, r), tag in sorted(found.items())])
    with open(out, "w") as f:
        json.dump(data, f)


if __name__ == "__main__":
    main()
