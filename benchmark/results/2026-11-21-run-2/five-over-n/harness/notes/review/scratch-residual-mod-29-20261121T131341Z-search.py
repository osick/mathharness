"""Referee scratch (residual-mod-29): try to REFUTE the statement by an independent search.

Independent of the table in the proof: for n in the class, look for any x <= y <= z with
5xyz = n(yz + xz + xy) by the divisor method.  For x with 5x > n put A/B = 5/n - 1/x in lowest
terms; 1/y + 1/z = A/B iff (Ay - B)(Az - B) = B^2, so we need a divisor d of B^2 with
d = -B (mod A).

Usage: python3 this.py <how many members of the class> <max number of x tried per n>
"""
import sys
from math import gcd

M = 278460
EXCL = {1, 2, 5, 6, 8, 11, 15, 18, 21, 22}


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


def divisors_of_square(fn, fx):
    # divisors of (n*x)^2 given factorisations of the coprime-or-not parts
    f = dict(fn)
    for p, e in fx.items():
        f[p] = f.get(p, 0) + e
    divs = [1]
    for p, e in f.items():
        new = []
        pe = 1
        for _ in range(2 * e + 1):
            for d in divs:
                new.append(d * pe)
            pe *= p
        divs = new
    return divs


def search(n, max_x):
    """Return (x, y, z) or None; tries x = floor(n/5)+1, ... (at most max_x values, x <= 3n/5)."""
    fn = factor(n)
    x = n // 5 + 1
    tried = 0
    while 5 * x <= 3 * n and tried < max_x:
        A = 5 * x - n
        B = n * x
        g = gcd(A, B)
        A1, B1 = A // g, B // g
        # divisors of B1^2: B1 = n*x/g ; factor via fn, fx and g
        fx = factor(x)
        f = dict(fn)
        for p, e in fx.items():
            f[p] = f.get(p, 0) + e
        for p, e in factor(g).items():
            f[p] -= e
        divs = [1]
        for p, e in f.items():
            if e == 0:
                continue
            new = []
            pe = 1
            for _ in range(2 * e + 1):
                for d in divs:
                    new.append(d * pe)
                pe *= p
            divs = new
        for d in divs:
            if d <= B1 and (d + B1) % A1 == 0:
                e = B1 * B1 // d
                y = (B1 + d) // A1
                z = (B1 + e) // A1
                assert (B1 + e) % A1 == 0
                assert x > 0 and y > 0 and z > 0
                assert 5 * x * y * z == n * (y * z + x * z + x * y), (n, x, y, z)
                return (x, y, z)
        x += 1
        tried += 1
    return None


def main():
    count = int(sys.argv[1])
    max_x = int(sys.argv[2])
    done = 0
    fails = []
    n = 1
    seen_res = {}
    while done < count:
        n += M
        a = n % 29
        if a in EXCL:
            continue
        done += 1
        sol = search(n, max_x)
        seen_res[a] = seen_res.get(a, 0) + 1
        if sol is None:
            fails.append(n)
            print("NO SOLUTION FOUND within bound:", n, "residue mod 29 =", a)
    print("members tested:", done, "largest n:", n)
    print("residues mod 29 met (count):", dict(sorted(seen_res.items())))
    print("failures:", fails)


if __name__ == "__main__":
    main()
