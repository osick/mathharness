"""Referee scratch for `divisor-identity`: try to break the statement by exhaustive search.

Part A. Enumerate every tuple (n, a, s, d1, e1, d2, e2) in a box that satisfies the hypotheses as
        written (n, d1, d2 >= 0; a, s, e1, e2 >= 1; d1 e1 = n a; d2 e2 = n a; d1 + d2 + n s = 5 a s)
        and test the conclusion with the stated witnesses, both in the cleared form and as an exact
        equation of fractions 5/n = 1/x + 1/y + 1/z.
Part B. Drop one positivity hypothesis at a time (allow that variable to be 0) and look for
        tuples that satisfy the remaining hypotheses but for which the conclusion fails: this shows
        which hypotheses are really used, and that none is missing.
Part C. Degenerate corners: n = 0, d1 = 0, d2 = 0, n = 1.
"""
from fractions import Fraction
from itertools import product


def divisor_pairs(m, allow_zero_e=False, bound=None):
    """All (d, e) with d >= 0, e >= 1 (or e >= 0) and d * e == m; if m == 0, d or e ranges to bound."""
    out = []
    if m == 0:
        for e in range(0 if allow_zero_e else 1, bound + 1):
            out.append((0, e))
        if allow_zero_e:
            for d in range(1, bound + 1):
                out.append((d, 0))
        return out
    for d in range(1, m + 1):
        if m % d == 0:
            out.append((d, m // d))
    return out


def conclusion(n, a, s, e1, e2):
    x, y, z = a, s * e1, s * e2
    pos = x > 0 and y > 0 and z > 0
    eq = 5 * x * y * z == n * (y * z + x * z + x * y)
    return pos, eq, (x, y, z)


def part_a(N=60, A=40, S=12):
    count = 0
    seen_n = set()
    for n in range(0, N + 1):
        for a in range(1, A + 1):
            pairs = divisor_pairs(n * a, bound=8)
            for s in range(1, S + 1):
                target = 5 * a * s - n * s
                if target < 0:
                    continue
                for (d1, e1) in pairs:
                    for (d2, e2) in pairs:
                        if d1 + d2 != target:
                            continue
                        count += 1
                        seen_n.add(n)
                        pos, eq, (x, y, z) = conclusion(n, a, s, e1, e2)
                        if not (pos and eq):
                            print("COUNTEREXAMPLE", (n, a, s, d1, e1, d2, e2), (x, y, z))
                            return False
                        if n >= 1:
                            if Fraction(5, n) != Fraction(1, x) + Fraction(1, y) + Fraction(1, z):
                                print("FRACTION MISMATCH", (n, a, s, d1, e1, d2, e2))
                                return False
    print(f"Part A: {count} tuples satisfy the hypotheses, conclusion holds for all;")
    print(f"        values of n that occur: {sorted(seen_n)[:25]} ... ({len(seen_n)} values, 0 in set: {0 in seen_n})")
    return True


def part_b(B=6):
    """Small box, every variable in 0..B; classify by which of a, s, e1, e2 is zero."""
    fails = {}
    for n, a, s, d1, e1, d2, e2 in product(range(B + 1), repeat=7):
        if d1 * e1 != n * a or d2 * e2 != n * a or d1 + d2 + n * s != 5 * a * s:
            continue
        zero = tuple(name for name, v in (("a", a), ("s", s), ("e1", e1), ("e2", e2)) if v == 0)
        pos, eq, _ = conclusion(n, a, s, e1, e2)
        # the statement claims solvability *with these witnesses*
        ok_witness = pos and eq
        # weaker: is n solvable at all (search)?
        if not ok_witness:
            fails.setdefault(zero, []).append((n, a, s, d1, e1, d2, e2))
    for zero, lst in sorted(fails.items()):
        print(f"Part B: zero variables {zero or '(none)'}: {len(lst)} tuples where the witnesses fail, e.g. {lst[0]}")
    if () in fails:
        print("COUNTEREXAMPLE with all positivity hypotheses satisfied")
        return False
    print("Part B: no failure when a, s, e1, e2 are all positive (box 0..%d)" % B)
    return True


def part_c():
    # n = 0 with all hypotheses: need d1 e1 = 0 = d2 e2 with e1, e2 >= 1, so d1 = d2 = 0, then 0 = 5 a s.
    found = False
    for a, s, d1, e1, d2, e2 in product(range(1, 8), range(1, 8), range(0, 8), range(1, 8), range(0, 8), range(1, 8)):
        if d1 * e1 == 0 and d2 * e2 == 0 and d1 + d2 == 5 * a * s:
            found = True
    print("Part C: instance with n = 0 exists:", found)
    # d1 = 0 or d2 = 0 with n >= 1 is impossible (d e = n a > 0); check.
    found = False
    for n, a, s, e1, d2, e2 in product(range(1, 8), range(1, 8), range(1, 8), range(1, 8), range(0, 8), range(1, 8)):
        if 0 * e1 == n * a:
            found = True
    print("Part C: instance with d1 = 0, n >= 1 exists:", found)
    # n = 1: 5/1 = 1/x + 1/y + 1/z has no solution (sum <= 3). Hypotheses must be unsatisfiable.
    found = []
    for a in range(1, 60):
        for s in range(1, 60):
            # d1, d2 divide a; d1 + d2 = (5a - 1) s >= 4a > 2a >= d1 + d2
            for d1 in range(1, a + 1):
                if a % d1:
                    continue
                d2 = (5 * a - 1) * s - d1
                if d2 >= 1 and a % d2 == 0:
                    found.append((a, s, d1, d2))
    print("Part C: instances with n = 1:", found)
    # n = 2, 3, 4 (5/n > 1): which instances exist
    for n in (2, 3, 4):
        inst = []
        for a in range(1, 30):
            for s in range(1, 30):
                for d1 in range(1, n * a + 1):
                    if (n * a) % d1:
                        continue
                    d2 = (5 * a - n) * s - d1
                    if d2 >= 1 and (n * a) % d2 == 0:
                        inst.append((a, s, d1, d2))
        print(f"Part C: n = {n}: {len(inst)} instances, first {inst[:3]}")
        for (a, s, d1, d2) in inst:
            e1, e2 = n * a // d1, n * a // d2
            pos, eq, _ = conclusion(n, a, s, e1, e2)
            assert pos and eq
    return not found


if __name__ == "__main__":
    ok = part_a()
    ok = part_b() and ok
    ok = part_c() and ok
    print("ALL OK" if ok else "PROBLEM FOUND")
