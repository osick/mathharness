"""Referee scratch: look for a counterexample to `outside-residual` by brute force, without using
any identity of the project.

For n and x with a = 5x - n > 0 and b = n*x:
    5/n - 1/x = a/b,  and  a/b = 1/y + 1/z  <=>  (a*y - b)(a*z - b) = b^2.
So we look for a divisor d of b^2 with a | b + d and a | b + b^2/d, and put
y = (b + d)/a, z = (b + b^2/d)/a.  Every hit is verified in exact integers against
5xyz = n(yz + xz + xy), x, y, z > 0.  A miss for all x in (n/5, 3n/5] would be a proof that n is
not solvable (x is the smallest of the three, so n/5 < x <= 3n/5).

Usage: outside_residual_search.py LO HI [STEP]    (n = LO, LO+STEP, ... <= HI)
"""
import sys

M = 278460


def factor(m, spf):
    f = {}
    if spf is not None and m < len(spf):
        while m > 1:
            p = spf[m]
            f[p] = f.get(p, 0) + 1
            m //= p
        return f
    p = 2
    while p * p <= m:
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
        p += 1 if p == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def divisors_of_square(fn, fx):
    f = dict(fn)
    for p, e in fx.items():
        f[p] = f.get(p, 0) + e
    ds = [1]
    for p, e in f.items():
        new = []
        pk = 1
        for _ in range(2 * e + 1):
            new.extend(d * pk for d in ds)
            pk *= p
        ds = new
    return ds


def solve(n, spf):
    fn = factor(n, spf)
    x = n // 5 + 1
    while 5 * x <= 3 * n:
        a = 5 * x - n
        b = n * x
        b2 = b * b
        for d in divisors_of_square(fn, factor(x, spf)):
            if (b + d) % a == 0 and (b + b2 // d) % a == 0:
                y = (b + d) // a
                z = (b + b2 // d) // a
                assert x > 0 and y > 0 and z > 0
                assert 5 * x * y * z == n * (y * z + x * z + x * y), (n, x, y, z)
                return x, y, z
        x += 1
    return None


def main():
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    step = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    spf = None
    if hi <= 5_000_000:
        spf = list(range(hi + 1))
        i = 2
        while i * i <= hi:
            if spf[i] == i:
                for j in range(i * i, hi + 1, i):
                    if spf[j] == j:
                        spf[j] = i
            i += 1
    tested = 0
    skipped = []
    bad = []
    worst = (0, None)
    for n in range(lo, hi + 1, step):
        if n < 2:
            continue
        if n % M == 1:
            skipped.append(n)
            continue
        s = solve(n, spf)
        tested += 1
        if s is None:
            bad.append(n)
            print("NOT SOLVABLE:", n, flush=True)
        else:
            a = 5 * s[0] - n
            if a > worst[0]:
                worst = (a, (n,) + s)
    print(f"range {lo}..{hi} step {step}: tested {tested}, excluded (n = 1 mod {M}): {skipped}")
    print("largest 5x-n needed:", worst)
    print("counterexamples:", bad)


if __name__ == "__main__":
    main()
