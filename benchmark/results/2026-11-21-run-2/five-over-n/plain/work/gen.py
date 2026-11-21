"""Families of congruence classes on which 5/n = 1/x + 1/y + 1/z, and Lean generation.

Two parametrisations (see result.md, Statements 1 and 2):

 Type II:  Y + Z = h k,  n + k   = 5 w Y Z   ->  (x,y,z) = (w Y Z, n w h Y, n w h Z)
 Type I :  X + Y = h k,  n k + 1 = 5 w X Y   ->  (x,y,z) = (w h X, w h Y, n w X Y)

Fixing all parameters but one gives a residue class of n in which every parameter is a linear
polynomial A*q + B (A, B >= 0 integers) in q, where n = M q + r:

 IIa (Y,Z,k fixed, k | Y+Z):   n = -k            mod 5YZ        (w free)
 IIb (w,Y,k fixed):            n = -k - 5wY^2    mod 5wYk       (h free, Z = hk - Y)
 IIc (w,Y,h fixed):            n = -5wY^2        mod 5wYh - 1   (k free, Z = hk - Y)
 Ia  (X,Y,k fixed, k | X+Y):   n = -1/k          mod 5XY        (w free)
 Ib  (w,X,d fixed, d | 1+5wX^2, k = (1+5wX^2)/d):
                               n = -d            mod 5wX        (h free, Y = hk - X)

A family is a tuple (typ, M, r, params) where params is the tuple of 5 pairs (A, B) for
(w, Y, Z, h, k) [type II] or (w, X, Y, h, k) [type I].

usage: python3 gen.py L [--emit]
"""
import sys
from math import gcd


def lcm(a, b):
    return a * b // gcd(a, b)


_PRIMES = None


def _primes():
    global _PRIMES
    if _PRIMES is None:
        N = 200000
        sieve = bytearray([1]) * (N + 1)
        sieve[0:2] = b'\x00\x00'
        for i in range(2, int(N ** 0.5) + 1):
            if sieve[i]:
                sieve[i * i::i] = bytearray(len(range(i * i, N + 1, i)))
        _PRIMES = [i for i in range(N + 1) if sieve[i]]
    return _PRIMES


def _is_prime(n):
    """deterministic Miller-Rabin for n < 3.3e24."""
    if n < 2:
        return False
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for p in bases:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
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


def _rho(n):
    """a non-trivial factor of the composite odd n (Pollard rho, Brent-free simple version)."""
    c = 1
    while True:
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = gcd(abs(x - y), n)
        if d != n:
            return d
        c += 1


def _factor_big(m, out):
    if m == 1:
        return
    if _is_prime(m):
        out[m] = out.get(m, 0) + 1
        return
    d = _rho(m)
    _factor_big(d, out)
    _factor_big(m // d, out)


def divisors(n):
    """sorted list of the divisors of n (trial division by primes < 2e5, then Pollard rho)."""
    assert 0 < n < 3 * 10 ** 24
    fac = {}
    m = n
    for p in _primes():
        if p * p > m:
            break
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            fac[p] = e
    if m > 1:
        if m < 4 * 10 ** 10:
            fac[m] = fac.get(m, 0) + 1
        else:
            _factor_big(m, fac)
    divs = [1]
    for p, e in fac.items():
        divs = [d * p ** i for d in divs for i in range(e + 1)]
    assert all(n % d == 0 for d in divs)
    return sorted(divs)


def lin(f, M, r):
    """f: n -> tuple of 5 ints or None.  Return 5 coefficient tuples, (A, B) for A q + B or
    (Q, A, B) for Q q^2 + A q + B (all coefficients >= 0, B >= 1), or None."""
    vs = [f(r + M * q) for q in range(4)]
    if any(v is None for v in vs):
        return None
    out = []
    for p0, p1, p2, p3 in zip(*vs):
        d2 = p2 - 2 * p1 + p0
        if p0 < 1 or d2 < 0 or d2 % 2:
            return None
        Q = d2 // 2
        A = p1 - p0 - Q
        if A < 0 or Q * 9 + A * 3 + p0 != p3:
            return None
        out.append((A, p0) if Q == 0 else (Q, A, p0))
    return tuple(out)


def ev(c, q):
    v = 0
    for a in c:
        v = v * q + a
    return v


def check(typ, M, r, P):
    """exact verification of the polynomial identities for n = M q + r (q = 0,1,2 suffices:
    all identities have degree <= 2 in q)."""
    for q in range(6):
        n = M * q + r
        w, A, B, h, k = [ev(c, q) for c in P]
        if A + B != h * k:
            return False
        if typ == 'II':
            if n + k != 5 * w * A * B:
                return False
            x, y, z = w * A * B, n * w * h * A, n * w * h * B
        else:
            if n * k + 1 != 5 * w * A * B:
                return False
            x, y, z = w * h * A, w * h * B, n * w * A * B
        if min(x, y, z) < 1 or 5 * x * y * z != n * (y * z + x * z + x * y):
            return False
    return True


def families(L):
    D5 = divisors(L // 5) if L % 5 == 0 else []
    fams = []

    def add(typ, M, r, f):
        if r < 2:
            return
        P = lin(f, M, r)
        if P is None:
            return
        assert check(typ, M, r, P), (typ, M, r, P)
        fams.append((typ, M, r, P))

    def idiv(a, b):
        return a // b if a % b == 0 else None

    def pack(*vals):
        return None if any(v is None for v in vals) else vals

    # IIa
    for Y in D5:
        for Z in D5:
            if Z < Y or (L // 5) % (Y * Z):
                continue
            M = 5 * Y * Z
            for k in divisors(Y + Z):
                h = (Y + Z) // k
                add('II', M, (-k) % M,
                    lambda n, Y=Y, Z=Z, h=h, k=k, M=M: pack(idiv(n + k, M), Y, Z, h, k))
    # IIb
    for w in D5:
        for Y in divisors(L // 5 // w):
            for k in divisors(L // 5 // w // Y):
                M = 5 * w * Y * k

                def f(n, w=w, Y=Y, k=k, M=M):
                    h = idiv(n + k + 5 * w * Y * Y, M)
                    if h is None:
                        return None
                    return (w, Y, h * k - Y, h, k)
                add('II', M, (-k - 5 * w * Y * Y) % M, f)
    # IIc
    for M in divisors(L):
        if M % 5 != 4:
            continue
        m = (M + 1) // 5
        for w in divisors(m):
            for Y in divisors(m // w):
                h = m // w // Y

                def f(n, w=w, Y=Y, h=h, M=M):
                    k = idiv(n + 5 * w * Y * Y, M)
                    if k is None:
                        return None
                    return (w, Y, h * k - Y, h, k)
                add('II', M, (-5 * w * Y * Y) % M, f)
    # Ia
    for X in D5:
        for Y in D5:
            if Y < X or (L // 5) % (X * Y):
                continue
            M = 5 * X * Y
            for k in divisors(X + Y):
                if gcd(k, M) != 1:
                    continue
                h = (X + Y) // k
                r = (-pow(k, -1, M)) % M
                add('I', M, r,
                    lambda n, X=X, Y=Y, h=h, k=k, M=M: pack(idiv(n * k + 1, M), X, Y, h, k))
    # Ib
    for w in D5:
        for X in divisors(L // 5 // w):
            M = 5 * w * X
            N = 1 + 5 * w * X * X
            for d in divisors(N):
                k = N // d

                def f(n, w=w, X=X, k=k, d=d, M=M):
                    h = idiv(n + d, M)
                    if h is None:
                        return None
                    return (w, X, h * k - X, h, k)
                add('I', M, (-d) % M, f)
    # Id: X, h, c fixed, w free with c | 1 + 5 w X^2;  n = 5 w X h - c, k = (1+5wX^2)/c, Y = hk - X
    # Ic: w, h, c fixed, X free with c | 1 + 5 w X^2;  n = 5 w h X - c, same k, Y (quadratic in q)
    for u in D5:                     # u = X (Id) or w (Ic)
        for h in divisors(L // 5 // u):
            for c in divisors(L // 5 // u // h):
                if gcd(c, 5 * u) != 1:
                    continue
                M = 5 * u * h * c

                def fd(n, X=u, h=h, c=c):
                    w = idiv(n + c, 5 * X * h)
                    if w is None:
                        return None
                    k = idiv(1 + 5 * w * X * X, c)
                    if k is None:
                        return None
                    return (w, X, h * k - X, h, k)
                for w0 in range(1, c + 1):
                    if (1 + 5 * w0 * u * u) % c == 0:
                        add('I', M, (5 * w0 * u * h - c) % M, fd)

                def fc(n, w=u, h=h, c=c):
                    X = idiv(n + c, 5 * w * h)
                    if X is None:
                        return None
                    k = idiv(1 + 5 * w * X * X, c)
                    if k is None:
                        return None
                    return (w, X, h * k - X, h, k)
                for X0 in range(1, c + 1):
                    if (1 + 5 * u * X0 * X0) % c == 0:
                        add('I', M, (5 * u * h * X0 - c) % M, fc)
    return fams


def coverage(L, fams):
    cov = bytearray(L)
    for typ, M, r, P in fams:
        cov[r::M] = b'\x01' * len(range(r, L, M))
    return cov


def greedy(L, fams, targets):
    """greedy set cover of the target residues mod L; returns chosen families."""
    todo = set(targets)
    # dedupe classes, prefer small modulus
    best = {}
    for f in fams:
        key = (f[1], f[2])
        if key not in best:
            best[key] = f
    cands = sorted(best.values(), key=lambda f: (f[1], f[2]))
    chosen = []
    # first pass: by increasing modulus, take a class if it covers something new
    for f in cands:
        M, r = f[1], f[2]
        hit = [i for i in range(r, L, M) if i in todo]
        if hit:
            chosen.append(f)
            todo.difference_update(hit)
        if not todo:
            break
    # second pass: drop classes made redundant by later ones
    cnt = {}
    for f in chosen:
        for i in range(f[2], L, f[1]):
            cnt[i] = cnt.get(i, 0) + 1
    tset = set(targets)
    final = []
    for f in sorted(chosen, key=lambda f: -f[1]):
        cl = [i for i in range(f[2], L, f[1]) if i in tset]
        if all(cnt[i] > 1 for i in cl):
            for i in range(f[2], L, f[1]):
                cnt[i] -= 1
        else:
            final.append(f)
    final.sort(key=lambda f: (f[1], f[2]))
    return final, todo


def poly(*c):
    if len(c) == 3:
        Q, A, B = c
        return f'({Q} * q * q + {A} * q + {B})'
    A, B = c
    if A == 0:
        return str(B)
    if B == 0:
        return f'({A} * q)'
    return f'({A} * q + {B})'


def lean_theorem(f):
    typ, M, r, P = f
    args = ' '.join(poly(*c) for c in P)
    tac = 'grind' if any(len(c) == 3 for c in P) else 'omega'
    lem = 'typeII' if typ == 'II' else 'typeI'
    names = 'w Y Z h k' if typ == 'II' else 'w X Y h k'
    return (f'/-- {lem} with ({names}) = ({", ".join(poly(*c) for c in P)}), n = {M} q + {r}. -/\n'
            f'theorem mod_{M}_{r} (n : Nat) (hn : 2 ≤ n) (h : n % {M} = {r}) : Solvable n := by\n'
            f'  obtain ⟨q, rfl⟩ : ∃ q, n = {M} * q + {r} := ⟨n / {M}, by omega⟩\n'
            f'  exact {lem} _ {args} (by omega) (by {tac}) (by {tac})\n')


def solve_prime(p):
    for x in range(1, 3 * p + 1):
        if 5 * x <= p:
            continue
        for y in range(x, 20 * p * p):
            num, den = 5 * x * y - p * (x + y), p * x * y
            if num <= 0:
                continue
            if 2 * y * num < den * 1 and False:
                break
            if den % num == 0 and den // num >= y:
                return x, y, den // num
            if y * num > 2 * den:
                continue
            if (y + 1) * num < den and y > 2 * den // num + 2:
                break
    raise ValueError(p)


def lean_prime(p):
    x, y, z = solve_prime(p)
    assert 5 * x * y * z == p * (y * z + x * z + x * y)
    return (f'/-- 5/{p} = 1/{x} + 1/{y} + 1/{z}. -/\n'
            f'theorem mod_{p}_0 (n : Nat) (hn : 2 ≤ n) (h : n % {p} = 0) : Solvable n := by\n'
            f'  obtain ⟨k, rfl⟩ : ∃ k, n = {p} * k := ⟨n / {p}, by omega⟩\n'
            f'  exact ⟨{x} * k, {y} * k, {z} * k, by omega, by omega, by omega, by grind⟩\n')


def prime_factors(n):
    out, p = [], 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


if __name__ == '__main__':
    L = int(sys.argv[1])
    fams = families(L)
    print(len(fams), 'families')
    cov = coverage(L, fams)
    cop = [i for i in range(L) if gcd(i, L) == 1]
    unc = [i for i in cop if not cov[i]]
    print('L =', L, 'coprime classes', len(cop), 'uncovered', len(unc), unc[:80])
    if '--emit' in sys.argv:
        chosen, left = greedy(L, fams, [i for i in cop if cov[i]])
        assert not left
        print(len(chosen), 'classes chosen; moduli lcm =', end=' ')
        l = 1
        for f in chosen:
            l = lcm(l, f[1])
        print(l)
        import os
        base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lean', 'FiveOverN')
        chunk = 150
        names = []
        for i in range(0, len(chosen), chunk):
            name = f'Gen{i // chunk:03d}'
            names.append(name)
            with open(os.path.join(base, name + '.lean'), 'w') as fh:
                fh.write('import FiveOverN.Families\n\n/-! Generated by work/gen.py; do not edit. -/\n\n'
                         'namespace FiveOverN\n\n')
                for f in chosen[i:i + chunk]:
                    fh.write(lean_theorem(f) + '\n')
                fh.write('end FiveOverN\n')
        with open(os.path.join(base, 'Primes.lean'), 'w') as fh:
            fh.write('import FiveOverN.Solvable\n\n/-! Multiples of small primes. Generated by work/gen.py. -/\n\n'
                     'namespace FiveOverN\n\n')
            for p in prime_factors(L):
                if p != 5:
                    fh.write(lean_prime(p) + '\n')
            fh.write('end FiveOverN\n')
        with open(os.path.join(base, '..', 'FiveOverN.lean'), 'w') as fh:
            fh.write('import FiveOverN.Solvable\nimport FiveOverN.Results\nimport FiveOverN.Families\n'
                     'import FiveOverN.Primes\nimport FiveOverN.Anchors\n')
            for name in names:
                fh.write(f'import FiveOverN.{name}\n')
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chosen.txt'), 'w') as fh:
            for f in chosen:
                fh.write(repr(f) + '\n')

        def mp(*c):
            if len(c) == 3:
                return f'{c[0]}q²+{c[1]}q+{c[2]}'
            A, B = c
            return str(B) if A == 0 else (f'{A}q' if B == 0 else f'{A}q+{B}')
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'classes.md'), 'w') as fh:
            fh.write('| M | r | type | w | Y (II) / X (I) | Z (II) / Y (I) | h | k |\n|---|---|---|---|---|---|---|---|\n')
            for typ, M, r, P in chosen:
                fh.write(f'| {M} | {r} | {typ} | ' + ' | '.join(mp(*c) for c in P) + ' |\n')
            fh.write('\nUncovered residues coprime to L = %d: %s\n' % (L, unc))
