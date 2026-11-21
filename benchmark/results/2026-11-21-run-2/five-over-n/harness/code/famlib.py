"""Family classes of the two solution types, for an arbitrary modulus (library; exploration and generators).

A *family class* is a residue class rho mod W together with parameters c1, c2, q, s (and t for type one)
that are polynomials in k with non-negative integer coefficients such that for n = W*k + rho, k >= 0,
the hypotheses of `solvable_type_one` or `solvable_type_two` hold as polynomial identities:

    type one:   c1*t = c2 + s,   n*t + 1 = 5*c2*q*s
    type two:   n*s + c1 + c2 = 5*c1*c2*q*s

`families(M, keep)` enumerates candidates with W | M from the seven one-parameter families (see
code/gen_cover.py for their description); `valid` checks a candidate exactly.  Nothing here is trusted:
Lean checks every class that is used.
"""
from math import gcd


_SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n):
    """Deterministic Miller-Rabin; the bases 2..37 are enough for n < 3.3 * 10^24."""
    if n < 2:
        return False
    for p in _SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _SMALL_PRIMES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n):
    """A non-trivial factor of the odd composite n (Pollard rho, Brent's variant, deterministic seeds)."""
    for c in range(1, 200):
        y, r, q, g = 2, 1, 1, 1
        f = lambda v: (v * v + c) % n
        while g == 1:
            x = y
            for _ in range(r):
                y = f(y)
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(64, r - k)):
                    y = f(y)
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 64
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = f(ys)
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
    raise ArithmeticError("no factor of %d found" % n)


def factorize(n):
    """The prime factorisation of n >= 1 as a dict prime -> exponent."""
    out = {}
    for p in _SMALL_PRIMES:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    p = 41
    while p < 2000 and p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 2
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m < 4000000 or is_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        g = _rho(m)
        stack.append(g)
        stack.append(m // g)
    return out


_DIV_CACHE = {}


def divisors(n):
    """All positive divisors of n >= 1, sorted (by factorising n; the result is checked)."""
    if n in _DIV_CACHE:
        return _DIV_CACHE[n]
    ds = [1]
    for p, e in factorize(n).items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    ds.sort()
    assert all(n % d == 0 for d in ds) and ds[-1] == n
    if n < 10 ** 9:
        _DIV_CACHE[n] = ds
    return ds


# ---------------------------------------------------------------- polynomials in k (lists, low degree first)
def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def padd(p, q):
    n = max(len(p), len(q))
    return trim([(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)])


def pmul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def deg(p):
    return len(trim(p)) - 1


def prime_powers(n):
    """The prime power parts of n, e.g. 360 -> [8, 9, 5]."""
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            pk = 1
            while n % p == 0:
                n //= p
                pk *= p
            out.append(pk)
        p += 1
    if n > 1:
        out.append(n)
    return out


_PP_CACHE = {}


def sqrt_roots(e, o):
    """All beta in [0, e) with e | 1 + 5*o*beta^2 (prime power by prime power, then Chinese remainder)."""
    if e not in _PP_CACHE:
        _PP_CACHE[e] = prime_powers(e)
    sols = [0]
    mod = 1
    for pk in _PP_CACHE[e]:
        local = [b for b in range(pk) if (1 + 5 * o * b * b) % pk == 0]
        if not local:
            return []
        inv = pow(mod, -1, pk) if pk > 1 else 0
        sols = [x + mod * (((b - x) * inv) % pk) for x in sols for b in local]
        mod *= pk
    return sorted(sols)


def families(M, keep=None, base=None):
    """Yield candidates (type, W, rho, params, tag) with W | M.

    keep(W, rho) -> bool filters the classes that are of interest.  If `base` is given, classes are only
    produced when they are compatible with n = 1 mod gcd(W, base) (a faster filter applied early)."""
    if M % 5:
        return
    D = M // 5
    divD = divisors(D)

    def ok(W, rho):
        if base is not None and (rho - 1) % gcd(W, base):
            return False
        return keep is None or keep(W, rho)

    # A: type one, c2 = c, q, t fixed, u*t = 5c^2q + 1;  c1 runs;  n = 5cq*c1 - u
    for cq in divD:
        W = 5 * cq
        gb = gcd(W, base) if base else 1
        for c in divisors(cq):
            q = cq // c
            w = 5 * c * c * q + 1
            for u in divisors(w):
                if (u + 1) % gb:
                    continue
                t = w // u
                rho = (-u) % W
                if not ok(W, rho):
                    continue
                c10 = (rho + u) // W
                yield (1, W, rho, dict(c1=[c10, 1], c2=[c], q=[q], t=[t], s=[t * c10 - c, t]), "A")
    # A': type one, c1, c2 = c, t fixed, s = c1*t - c;  q runs;  n*t + 1 = 5*c*s*q
    for cs in divD:
        W = 5 * cs
        for c in divisors(cs):
            s = cs // c
            for t in divisors(s + c):
                if gcd(t, W) != 1:
                    continue
                rho = (-pow(t, -1, W)) % W
                if not ok(W, rho):
                    continue
                c1 = (s + c) // t
                q0 = (rho * t + 1) // W
                yield (1, W, rho, dict(c1=[c1], c2=[c], q=[q0, t], t=[t], s=[s]), "A'")
    for P in divD:
        gb = gcd(5 * P, base) if base else 1
        divP = divisors(P)
        for e in divisors(D // P):
            if (e + 1) % gb:
                continue
            W = 5 * P * e
            roots = {}
            for c1 in divP:
                o = P // c1
                # A'': type one, c1, q = o, e = 5*c1*c2*q - n fixed;  c2 = B + e*k with e | 1 + 5*B^2*q
                if gcd(5 * o, e) == 1:
                    if o % e not in roots:
                        roots[o % e] = sqrt_roots(e, o % e)
                    for beta in roots[o % e]:
                        base_ = 5 * P * beta - e
                        rho = base_ % W
                        if not ok(W, rho):
                            continue
                        B = beta + e * ((rho - base_) // W)
                        t = [(1 + 5 * o * B * B) // e, 10 * o * B, 5 * o * e]
                        s = [c1 * t[0] - B, c1 * t[1] - e, c1 * t[2]]
                        yield (1, W, rho, dict(c1=[c1], c2=[B, e], q=[o], t=t, s=s), "A''")
                    # A''': type one, c1, c2 = o, e fixed;  q = Q + e*k with e | 1 + 5*c2^2*Q
                    q0 = (-pow(5 * o * o, -1, e)) % e if e > 1 else 0
                    base_ = 5 * P * q0 - e
                    rho = base_ % W
                    if ok(W, rho):
                        Q = q0 + e * ((rho - base_) // W)
                        t = [(1 + 5 * o * o * Q) // e, 5 * o * o]
                        s = [c1 * t[0] - o, c1 * t[1]]
                        yield (1, W, rho, dict(c1=[c1], c2=[o], q=[Q, e], t=t, s=s), "A'''")
                # B'': type two, c1, q = o, e fixed;  c2 = -c1 + e*s, s runs
                base_ = -5 * c1 * c1 * o - e
                rho = base_ % W
                if ok(W, rho):
                    j0 = (rho - base_) // W
                    yield (2, W, rho, dict(c1=[c1], c2=[e * j0 - c1, e], q=[o], s=[j0, 1]), "B''")
    # B: type two, c1, c2, s fixed, s | c1 + c2;  q runs;  n = 5*c1*c2*q - (c1+c2)/s
    for P in divD:
        W = 5 * P
        for c1 in divisors(P):
            c2 = P // c1
            if c2 < c1:
                continue
            for s in divisors(c1 + c2):
                u = (c1 + c2) // s
                rho = (-u) % W
                if not ok(W, rho):
                    continue
                yield (2, W, rho, dict(c1=[c1], c2=[c2], q=[(u + rho) // W, 1], s=[s]), "B")
    # B': type two, c1, q, s fixed, W = 5*c1*q*s - 1;  c2 runs;  n*s + c1 = W*c2
    for W in divisors(M):
        if W % 5 != 4:
            continue
        P = (W + 1) // 5
        for c1 in divisors(P):
            for s in divisors(P // c1):
                q = P // (c1 * s)
                rho = (-c1 * pow(s, -1, W)) % W
                if not ok(W, rho):
                    continue
                c20 = (rho * s + c1) // W
                yield (2, W, rho, dict(c1=[c1], c2=[c20, s], q=[q], s=[s]), "B'")


def valid(typ, W, rho, P):
    """Exact check of the hypotheses of solvable_type_one / solvable_type_two for n = W*k + rho, k >= 0."""
    n = [rho, W]
    names = ["c1", "c2", "q", "s"] + (["t"] if typ == 1 else [])
    for name in names:
        p = trim(P[name])
        if any(a < 0 for a in p):
            return False
        if name != "t" and p[0] < 1:
            return False
    if rho < 2:
        return False
    if typ == 1:
        if trim(pmul(P["c1"], P["t"])) != padd(P["c2"], P["s"]):
            return False
        return padd(pmul(n, P["t"]), [1]) == pmul(pmul(pmul([5], P["c2"]), P["q"]), P["s"])
    lhs = padd(padd(pmul(n, P["s"]), P["c1"]), P["c2"])
    return lhs == pmul(pmul(pmul(pmul([5], P["c1"]), P["c2"]), P["q"]), P["s"])


def cost(typ, P):
    d = max(deg(p) for p in P.values())
    return (d, typ, sum(sum(p) for p in P.values()))


def family_table(M, keep=None, base=None):
    """(W, rho) -> (cost, type, params, tag): the cheapest valid candidate of each class."""
    best = {}
    for typ, W, rho, P, tag in families(M, keep, base):
        if not valid(typ, W, rho, P):
            continue
        key = (W, rho)
        c = cost(typ, P)
        if key not in best or c < best[key][0]:
            best[key] = (c, typ, P, tag)
    return best
