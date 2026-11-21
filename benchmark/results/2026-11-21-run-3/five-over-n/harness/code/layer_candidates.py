"""Exploration (not a checked computation): candidate identities for a layer modulo a further prime q
inside the class n = 1 (mod 278460), with no bound on a (candidates for a as in code/explore_complete.py).

For a target - a residue rho of n modulo q, or a pair (rho23, rho) of residues modulo 23 and modulo q - it
lists the divisor-pair identities on the class, each with the smallest modulus M on which it holds and with
x, d1, d2, s, y, z written out as polynomials in t (n = M t + r).  Only identities whose s = (d1 + d2)/a has
integer coefficients are listed (no parity split).

Usage: python3 code/layer_candidates.py q [top]            residues of n mod q, class 1 mod 278460
       python3 code/layer_candidates.py q [top] --joint    pairs (n mod 23, n mod q) for n mod 23 in 1,4,6,12
"""
import sys
from math import gcd

sys.path.insert(0, "code")
from explore_structural import reached, divisors

L0 = 278460
KEEP = (1, 4, 6, 12)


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


def pairs_for_a(r, L, a):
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
    """If the identity holds on r mod M with s in Z[t], return (rM, n, x, d1, d2, s, y, z) as polynomials."""
    rM = r % M
    if (rM + a) % 5:
        return None
    x0 = (rM + a) // 5
    step = M // 5
    GM = gcd(x0, step)
    n = [rM, M]
    x = [x0, step]
    ds = []
    cof = []
    for (num, den, i, j) in (d1, d2):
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


def candidates_for_class(r, L, cands, require=1):
    """Rows (M, deg, a, rM, x, d1, d2, s, y, z) as strings; M ranges over divisors of L that are multiples
    of 5 * require."""
    mods = [M for M in divisors(L) if M % 5 == 0 and M % require == 0]
    rows = []
    for a in cands:
        if (r + a) % 5:
            continue
        for d1, d2 in pairs_for_a(r, L, a):
            for M in mods:
                res = on_modulus(r, M, a, d1, d2)
                if res is not None:
                    rM, n, x, p1, p2, s, y, z = res
                    deg = len(y) + len(z)
                    rows.append((M, deg, a, rM, pstr(x), pstr(p1), pstr(p2), pstr(s), pstr(y), pstr(z)))
                    break
    return sorted(set(rows))


def crt(L, conds):
    for j in range(L // L0):
        r = 1 + L0 * j
        if all(r % m == v for m, v in conds):
            return r
    raise AssertionError


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    joint = "--joint" in sys.argv
    q = int(args[0])
    top = int(args[1]) if len(args) > 1 else 4
    if not joint:
        L = L0 * q
        structural, whole = reached(q)
        cands = sorted({a for _, _, _, a, _ in structural} | {a for a in divisors(8 * L) if a % 5 == 4})
        for rho in range(2, q):
            r = crt(L, [(q, rho)])
            rows = candidates_for_class(r, L, cands, require=q)
            print(f"rho = {rho}: {len(rows)} identities with s in Z[t]")
            for M, deg, a, rM, x, p1, p2, s, y, z in rows[:top]:
                print(f"    n = {M}t + {rM} (M = {q}*{M // q}), a = {a}, x = {x}, d1 = {p1}, d2 = {p2}, s = {s}")
                print(f"        y = {y};  z = {z}")
    else:
        L = L0 * 23 * q
        structural, whole = reached(23 * q)
        cands = sorted({a for _, _, _, a, _ in structural} | {a for a in divisors(8 * L) if a % 5 == 4})
        for rho23 in KEEP:
            for rho in range(1, q):
                r = crt(L, [(23, rho23), (q, rho)])
                rows = candidates_for_class(r, L, cands, require=23 * q)
                if not rows:
                    continue
                print(f"(n mod 23, n mod {q}) = ({rho23}, {rho}): {len(rows)} identities with s in Z[t] "
                      f"that need both residues")
                for M, deg, a, rM, x, p1, p2, s, y, z in rows[:top]:
                    print(f"    n = {M}t + {rM} (M = {23 * q}*{M // (23 * q)}), a = {a}, x = {x}, d1 = {p1}, "
                          f"d2 = {p2}, s = {s}")
                    print(f"        y = {y};  z = {z}")


if __name__ == "__main__":
    main()
