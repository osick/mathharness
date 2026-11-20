"""Case-split search: prove a class t mod L by splitting it into its lifts mod L*m (m an auxiliary factor,
possibly nested) and solving every lift by a certificate whose modulus divides L*m, or, for lifts divisible
by a new prime p, by "multiples of p are solvable".  The modulus of the *theorem* stays L.
Usage: python3 tree.py DEPTH  -> trees.json
"""
import sys, json
from math import gcd
from search2 import divisors

AUX = [2, 3, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]
PR = lambda p: all(p % q for q in range(2, int(p ** .5) + 1))
_div = {}


def divs(n):
    if n not in _div:
        _div[n] = divisors(n)
    return _div[n]


def find_cert(t, N):
    """certificate (typ, s, u, v) valid for every n = t mod N, or None"""
    N5 = N // 5
    # type A: s | u+v, 5uv | t+s, 5uv | N
    for s in range((-t) % 5 or 5, 300, 5):
        g = gcd((t + s) // 5, N5)
        if g == 1:
            if 2 % s == 0:
                return ("A", s, 1, 1)
            continue
        for u in divs(g):
            for v in divs(g // u):
                if u <= v and gcd(u, v) == 1 and (u + v) % s == 0:
                    return ("A", s, u, v)
    # type B: s | u + n v, 5uv | t+s, lcm(5uv, s) | N
    for s in divs(N5):
        if (t + s) % 5 or s == 1:
            continue
        g = gcd((t + s) // 5, N5 // s)
        for u in divs(g):
            for v in divs(g // u):
                if gcd(u, v) == 1 and (u + t * v) % s == 0 and (v * N) % s == 0:
                    return ("B", s, u, v)
    return None


def solve(t, N, depth):
    """returns a proof tree for the class t mod N, or None"""
    for p in divs(gcd(t, N)):
        if p > 1 and PR(p) and p != 5:
            return ("mult", p)
    if gcd(t, N) % 5 == 0:
        return ("mult", 5)
    c = find_cert(t, N)
    if c:
        return ("cert",) + c
    if depth == 0:
        return None
    best = None
    for m in AUX:
        if N * m > 4 * 10 ** 12:
            continue
        subs = []
        ok = True
        # cheap pass first: depth 0 for all lifts, remember failures
        pending = []
        for j in range(m):
            a = t + N * j
            r = solve(a, N * m, 0)
            subs.append(r)
            if r is None:
                pending.append(j)
                if len(pending) > (1 if depth > 1 else 0):
                    break
        if len(pending) > (1 if depth > 1 else 0):
            continue
        for j in pending:
            r = solve(t + N * j, N * m, depth - 1)
            if r is None:
                ok = False
                break
            subs[j] = r
        if ok:
            return ("split", m, subs)
    return None


if __name__ == "__main__":
    depth = int(sys.argv[1])
    d = json.load(open("cover_final.json"))
    L, U = d["L"], d["uncovered"]
    out = {}
    for i, t in enumerate(U):
        if t == 1:
            continue
        r = solve(t, L, depth)
        if r:
            out[t] = r
        if i % 20 == 0:
            print(i, len(out), file=sys.stderr, flush=True)
    print("proved", len(out), "of", len(U), file=sys.stderr)
    json.dump({"L": L, "trees": out}, open(f"trees{depth}.json", "w"))
