"""SUPERSEDED by explore_families.py (this first attempt only tries a = (n+m)/5 with small m and
finds fewer classes).  Kept only as a record of the first exploration.

Exploration (unchecked): which classes n = r mod M are covered by the divisor identity?

Identity: if a, s, d1, d2 are positive integers, d1 | n*a, d2 | n*a and (5a - n) * s = d1 + d2,
then 5/n = 1/a + 1/(s*n*a/d1) + 1/(s*n*a/d2).

A *rule* is (m, c1, t1, c2, t2): take a = (n + m)/5, d_i = c_i * n^t_i with c_i | a, t_i in {0, 1},
and it needs m | d1 + d2.  For n in a class r mod M with M = 5 * lcm-stuff it applies to the whole
class iff
    5 | r + m,   c1, c2 | (r+m)/5 mod (M/5)  [i.e. c_i | gcd-forced],   m | c1 r^t1 + c2 r^t2  forced.
We compute, for the modulus M, the set of classes r that some rule covers for *every* n in the class.
"""
import sys
from math import gcd

M = int(sys.argv[1]) if len(sys.argv) > 1 else 278460
MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 400


def divisors(n):
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i != n // i:
                ds.append(n // i)
        i += 1
    return sorted(ds)


def rule_for(r, M, mmax=MMAX):
    """Return a rule (m, c1, t1, c2, t2) valid for all n = r mod M, or None."""
    if M % 5:
        raise ValueError
    for m in range(1, mmax + 1):
        if (r + m) % 5:
            continue
        # a = (n+m)/5 ; a mod M/5 is fixed = ((r+m)/5) mod (M/5); forced divisors of a: divisors of g
        g = gcd((r + m) // 5, M // 5)
        # n mod m is forced only modulo gcd(m, M); need m | d1 + d2 for all n in class.
        gm = gcd(m, M)
        ds = divisors(g)
        for c1 in ds:
            for c2 in ds:
                if c2 < c1:
                    continue
                # both constants
                if (c1 + c2) % m == 0:
                    return (m, c1, 0, c2, 0)
        for c1 in ds:
            for c2 in ds:
                # d1 = c1, d2 = c2 * n : need m | c1 + c2 * n for all n = r mod M
                # n = r + M j: need m | c1 + c2 r and m | c2 M
                if (c1 + c2 * r) % m == 0 and (c2 * M) % m == 0:
                    return (m, c1, 0, c2, 1)
        for c1 in ds:
            for c2 in ds:
                if c2 < c1:
                    continue
                # d1 = c1 n, d2 = c2 n: m | (c1 + c2) n ; with gcd(n, m) possibly > 1 - only use if m | c1 + c2
                # (already covered by the constants case)
                pass
    return None


def main():
    unc = []
    cov = 0
    stats = {}
    for r in range(M):
        rule = rule_for(r, M)
        if rule is None:
            unc.append(r)
        else:
            cov += 1
            stats[rule[0]] = stats.get(rule[0], 0) + 1
    print("M =", M, "covered", cov, "uncovered", len(unc))
    print("uncovered (first 60):", unc[:60])
    print("uncovered coprime:", [r for r in unc if gcd(r, M) == 1][:60])
    print("m used:", sorted(stats.items()))


if __name__ == "__main__":
    main()
