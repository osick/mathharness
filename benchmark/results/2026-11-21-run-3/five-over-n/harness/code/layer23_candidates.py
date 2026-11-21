"""Exploration (not a checked computation): for each residue rho of n modulo 23, the divisor-pair
identities on the class n = 1 (mod 278460), n = rho (mod 23), each with the smallest modulus M | 6404580
on which it holds, and with x, s, y, z written out as polynomials in t (n = M t + r).  Used to choose the
table of the layer 23; code/check_layer23.py then tests the chosen table on its own.

Only identities whose s = (d1 + d2)/a has integer coefficients in t are listed (no parity split).

Usage: python3 code/layer23_candidates.py AMAX [how many per class]
"""
import sys
from math import gcd

sys.path.insert(0, "code")
from explore_identities2 import divisors

L0 = 278460
P = 23
L = L0 * P


def padd(p, q):
    m = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(m)]


def pmul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def pstr(p):
    terms = []
    for i in range(len(p) - 1, -1, -1):
        c = p[i]
        if c == 0:
            continue
        if i == 0:
            terms.append(f"{c}")
        elif i == 1:
            terms.append(f"{c}t" if c != 1 else "t")
        else:
            terms.append(f"{c}t^{i}" if c != 1 else f"t^{i}")
    return " + ".join(terms) if terms else "0"


def pairs_for_a(r, a):
    """All (d1, d2) on the class r mod L for this a; d = (num, den, i, j) meaning (num/den) n^i x^j."""
    x0 = (r + a) // 5
    step = L // 5
    G = gcd(x0, step)
    cands = {}
    for c in divisors(G):
        for i in (0, 1):
            for j in (0, 1):
                key = []
                for t in (0, 1, 2):
                    n = r + L * t
                    x = x0 + step * t
                    key.append((c * (n if i else 1) * ((x // G) if j else 1)) % a)
                g = gcd(c, G) if j else 1
                d = (c // g, (G // g) if j else 1, i, j)
                cands.setdefault(tuple(key), []).append(d)
    out = []
    for key, lst in cands.items():
        neg = tuple((-v) % a for v in key)
        if neg in cands and key <= neg:
            for d1 in lst:
                for d2 in cands[neg]:
                    out.append((d1, d2))
    return out


def on_modulus(r, M, a, d1, d2):
    """If the identity holds on r mod M with s in Z[t], return (rM, n, x, s, y, z) as polynomials."""
    rM = r % M
    if (rM + a) % 5:
        return None
    x0 = (rM + a) // 5
    step = M // 5
    GM = gcd(x0, step)
    n = [rM, M]
    x = [x0, step]
    nx = pmul(n, x)
    ds = []
    cof = []
    for (num, den, i, j) in (d1, d2):
        # d = (num/den) n^i x^j must be c * n^i * (x/GM)^j with c | GM  <=>  den | GM (if j) and
        # c = num * GM / den divides GM (if j); c = num divides GM (if not j)
        if j:
            if GM % den:
                return None
            c = num * (GM // den)
        else:
            c = num
        if GM % c:
            return None
        xr = [x0 // GM, step // GM]
        d = [c]
        if i:
            d = pmul(d, n)
        if j:
            d = pmul(d, xr)
        ds.append(d)
        # cofactor n x / d = (GM/c) n^(1-i) (x/GM)^(1-j)
        e = [GM // c]
        if not i:
            e = pmul(e, n)
        if not j:
            e = pmul(e, xr)
        cof.append(e)
    tot = padd(ds[0], ds[1])
    if any(v % a for v in tot):
        return None
    s = [v // a for v in tot]
    y = pmul(cof[0], s)
    z = pmul(cof[1], s)
    return (rM, n, x, ds[0], ds[1], s, y, z)


def main():
    amax = int(sys.argv[1])
    top = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    mods = [M for M in divisors(L) if M % 5 == 0 and M % P == 0]
    for rho in range(2, P):
        k = (1 - rho) % P          # 278460 = -1 mod 23
        r = 1 + L0 * k
        assert r % L0 == 1 and r % P == rho
        rows = []
        a = (-r) % 5
        while a <= amax:
            for d1, d2 in pairs_for_a(r, a):
                for M in mods:
                    res = on_modulus(r, M, a, d1, d2)
                    if res is not None:
                        rM, n, x, p1, p2, s, y, z = res
                        deg = len(y) + len(z)
                        rows.append((M, deg, a, rM, pstr(x), pstr(p1), pstr(p2), pstr(s), pstr(y), pstr(z)))
                        break
            a += 5
        rows = sorted(set(rows))
        print(f"rho = {rho}: {len(rows)} identities with a <= {amax} and s in Z[t]")
        for M, deg, a, rM, x, p1, p2, s, y, z in rows[:top]:
            print(f"    n = {M}t + {rM} (M = 23*{M // 23}), a = {a}, x = {x}, d1 = {p1}, d2 = {p2}, s = {s}")
            print(f"        y = {y};  z = {z}")


if __name__ == "__main__":
    main()
