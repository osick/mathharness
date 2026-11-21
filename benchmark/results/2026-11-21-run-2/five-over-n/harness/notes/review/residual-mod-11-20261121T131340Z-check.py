"""Referee scratch for residual-mod-11 (report residual-mod-11-20261121T131340Z.md).

Four independent things:
  A. the arithmetic facts of the statement (278460, coprimality, the allowed residues);
  B. the table of the proof, read as polynomials in k: side conditions and identities
     (coefficient comparison done by my own polynomial arithmetic, not by evaluation);
  C. the construction of the proof, evaluated on every n of the class up to a bound, checked
     against the definition 5xyz = n(yz+xz+xy), x,y,z > 0;
  D. a search for a solution that does not use the table at all, on the first members.
Nothing here is imported from the project's code/.
"""
from math import gcd
from itertools import product

M = 278460
P = 11
EXCLUDED = {1, 3, 4, 5, 9, 10}
ALLOWED = [a for a in range(P) if a not in EXCLUDED]


def solvable_witness(n, x, y, z):
    return x > 0 and y > 0 and z > 0 and 5 * x * y * z == n * (y * z + x * z + x * y)


# ---------------------------------------------------------------- A
def part_a():
    assert M == 2**2 * 3**2 * 5 * 7 * 13 * 17, "factorisation of 278460"
    assert gcd(M, P) == 1
    assert ALLOWED == [0, 2, 6, 7, 8], ALLOWED
    assert len(EXCLUDED) == 6 and len(ALLOWED) == 5
    # the hypothesis is not vacuous: first member of each allowed residue
    first = {}
    j = 1
    while len(first) < len(ALLOWED):
        n = M * j + 1
        if n % P in ALLOWED and n % P not in first:
            first[n % P] = n
        j += 1
    print("A: first n >= 2 of each allowed residue:", dict(sorted(first.items())))
    # n = 1 is the only n < 2 in the class 1 mod M; it is not solvable (5 > 3 >= 1/x+1/y+1/z)
    print("A: n = 1 has residue", 1 % P, "mod 11 (excluded twice: by n >= 2 and by the residue)")


# ---------------------------------------------------------------- B
# polynomials in k as coefficient lists, lowest degree first
def padd(p, q):
    m = max(len(p), len(q))
    r = [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(m)]
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def pmul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def pev(p, k):
    return sum(c * k**i for i, c in enumerate(p))


# rows exactly as printed in the proof's table: a, W, g, rho, type, c1, c2, q, t, s
ROWS = [
    (2, 110, 10, 101, "one", [1, 1], [22], [1], [269], [247, 269]),
    (6, 110, 10, 61, "one", [3, 1], [22], [1], [9], [5, 9]),
    (7, 44, 4, 29, "two", [1], [2, 3], [3], None, [3]),
    (8, 44, 4, 41, "two", [3], [1, 1], [3], None, [1]),
]


def part_b():
    assert sorted(r[0] for r in ROWS) == [a for a in ALLOWED if a != 0], "one row per non-zero allowed residue"
    for a, W, g, rho, typ, c1, c2, q, t, s in ROWS:
        assert W == P * g
        assert M % g == 0 and gcd(g, P) == 1
        assert 0 <= rho < W and rho % g == 1 % g and rho % P == a
        n = [rho, W]
        for name, pol in (("c1", c1), ("c2", c2), ("q", q), ("s", s)):
            assert all(c >= 0 for c in pol) and pol[0] > 0, (a, name)
        if typ == "one":
            assert all(c >= 0 for c in t)
            assert pmul(c1, t) == padd(c2, s), (a, "c1 t = c2 + s")
            lhs = padd(pmul(n, t), [1])
            rhs = pmul([5], pmul(c2, pmul(q, s)))
            assert lhs == rhs, (a, lhs, rhs)
        else:
            assert t is None
            lhs = padd(pmul(n, s), padd(c1, c2))
            rhs = pmul([5], pmul(c1, pmul(c2, pmul(q, s))))
            assert lhs == rhs, (a, lhs, rhs)
        print(f"B: row a={a}: side conditions and identity hold; both sides = {lhs}")
    # the two worked lines of the proof
    assert pmul([1, 1], [269]) == [269, 269] == padd([22], [247, 269])
    assert padd(pmul([101, 110], [269]), [1]) == [27170, 29590] == pmul([5 * 22 * 1], [247, 269])
    assert padd(pmul([29, 44], [3]), padd([1], [2, 3])) == [90, 135] == pmul([5 * 1 * 3 * 3], [2, 3])
    # the case a = 0
    assert 5 * 3 * 9 * 99 == 13365 and 9 * 99 + 3 * 99 + 3 * 9 == 1215 and 11 * 1215 == 13365
    print("B: worked lines for a=2, a=7 and the numbers of the case a=0 are right")
    # control: a deliberately wrong row must be caught by the same test
    bad = padd(pmul([101, 110], [268]), [1]) == pmul([5 * 22], [247, 269])
    assert not bad
    print("B: control (t=268 instead of 269 in row a=2) is rejected")


# ---------------------------------------------------------------- C
def witness_from_proof(n):
    a = n % P
    if a == 0:
        k = n // 11
        return 3 * k, 9 * k, 99 * k
    for ra, W, g, rho, typ, c1, c2, q, t, s in ROWS:
        if ra == a:
            assert n % g == 1 % g, "n = 1 mod g must follow from n = 1 mod 278460"
            assert n % W == rho, "the congruence step of the proof"
            k = (n - rho) // W
            assert k >= 0 and n == W * k + rho
            C1, C2, Q, S = pev(c1, k), pev(c2, k), pev(q, k), pev(s, k)
            assert min(C1, C2, Q, S) > 0
            if typ == "one":
                T = pev(t, k)
                assert T >= 0 and C1 * T == C2 + S and n * T + 1 == 5 * C2 * Q * S
                # the lemma type-one is used as a black box; its witness, for my own check:
                return C1 * C2 * Q, S * n * C2 * Q, S * C1 * Q
            assert n * S + C1 + C2 == 5 * C1 * C2 * Q * S
            return C1 * C2 * Q, S * n * C2 * Q, S * n * C1 * Q
    raise KeyError(a)


def part_c(jmax):
    count = {a: 0 for a in ALLOWED}
    for j in range(1, jmax + 1):
        n = M * j + 1
        a = n % P
        if a in EXCLUDED:
            continue
        x, y, z = witness_from_proof(n)
        assert solvable_witness(n, x, y, z), n
        count[a] += 1
    print(f"C: all {sum(count.values())} members n = {M}j+1, 1 <= j <= {jmax}, with allowed residue:"
          f" the proof's x,y,z satisfy the definition. per residue: {count}")
    # degenerate ends of the families themselves (k = 0, and the smallest multiples of 11)
    for n in (11, 22, 33, 29, 41, 61, 101, 44 + 29, 44 + 41, 110 + 61, 110 + 101):
        a = n % P
        if a == 0:
            k = n // 11
            x, y, z = 3 * k, 9 * k, 99 * k
        else:
            row = next(r for r in ROWS if r[0] == a)
            _, W, g, rho, typ, c1, c2, q, t, s = row
            if n % W != rho:
                print("C: (n =", n, "not in the row's class, skipped)")
                continue
            k = (n - rho) // W
            C1, C2, Q, S = pev(c1, k), pev(c2, k), pev(q, k), pev(s, k)
            if typ == "one":
                x, y, z = C1 * C2 * Q, S * n * C2 * Q, S * C1 * Q
            else:
                x, y, z = C1 * C2 * Q, S * n * C2 * Q, S * n * C1 * Q
        assert solvable_witness(n, x, y, z), n
        print(f"C: boundary n={n}: 5/{n} = 1/{x} + 1/{y} + 1/{z}")


# ---------------------------------------------------------------- D
def factor(m):
    f = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def independent_solution(n, xspan=4000):
    """Search 5/n = 1/x + 1/y + 1/z with x just above n/5, by divisors of (q')^2; no table."""
    fn = factor(n)
    x0 = n // 5 + 1
    for x in range(x0, x0 + xspan):
        p = 5 * x - n
        q = n * x
        g = gcd(p, q)
        p1, q1 = p // g, q // g
        fq = dict(fn)
        for pr, e in factor(x).items():
            fq[pr] = fq.get(pr, 0) + e
        for pr, e in factor(g).items():
            fq[pr] -= e
        primes = [pr for pr in fq if fq[pr] > 0]
        target = (-q1) % p1
        for exps in product(*[range(2 * fq[pr] + 1) for pr in primes]):
            d = 1
            for pr, e in zip(primes, exps):
                d *= pr**e
            if d % p1 == target:
                e2 = q1 * q1 // d
                y, z = (d + q1) // p1, (e2 + q1) // p1
                if (d + q1) % p1 == 0 and (e2 + q1) % p1 == 0 and solvable_witness(n, x, y, z):
                    return x, y, z
    return None


def part_d(members):
    found = 0
    j = 1
    while found < members:
        n = M * j + 1
        j += 1
        if n % P in EXCLUDED:
            continue
        sol = independent_solution(n)
        assert sol is not None, ("no solution found by the independent search", n)
        x, y, z = sol
        print(f"D: n={n} (mod 11: {n % P}): independent search gives x={x}, y={y}, z={z}")
        found += 1


if __name__ == "__main__":
    part_a()
    part_b()
    part_c(200000)
    part_d(12)
    print("all checks done")
