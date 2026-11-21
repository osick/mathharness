"""Referee scratch for `type-one`: try to find a counterexample.

Part 1: every parameter tuple (n, c1, c2, q, s, t) in a box that satisfies the two
hypotheses; check the witness the proof names, x = c1 c2 q, y = s n c2 q, z = s c1 q.
Part 2: independent of the proof's witness: collect every n for which the hypotheses
can be met at all (box search), and test each by a direct search for x <= y <= z.
"""
from fractions import Fraction


def part1():
    count = 0
    for n in range(1, 60):
        for c1 in range(1, 16):
            for c2 in range(1, 16):
                for s in range(1, 16):
                    if (c2 + s) % c1:
                        continue
                    t = (c2 + s) // c1
                    v = n * t + 1
                    if v % (5 * c2 * s):
                        continue
                    q = v // (5 * c2 * s)
                    assert q >= 1 and c1 * t == c2 + s and n * t + 1 == 5 * c2 * q * s
                    count += 1
                    x, y, z = c1 * c2 * q, s * n * c2 * q, s * c1 * q
                    assert x > 0 and y > 0 and z > 0
                    assert 5 * x * y * z == n * (y * z + x * z + x * y), (n, c1, c2, q, s, t)
                    assert Fraction(1, x) + Fraction(1, y) + Fraction(1, z) == Fraction(5, n)
    return count


def solvable_direct(n):
    """Search 5/n = 1/x + 1/y + 1/z with x <= y <= z, exhaustively."""
    target = Fraction(5, n)
    x = 1
    while Fraction(3, x) >= target:
        r1 = target - Fraction(1, x)
        if r1 > 0:
            y = x
            while Fraction(2, y) >= r1:
                r2 = r1 - Fraction(1, y)
                if r2 > 0 and r2.numerator == 1:
                    return (x, y, r2.denominator)
                y += 1
        x += 1
    return None


def part2():
    hit = set()
    for n in range(1, 60):
        for c1 in range(1, 40):
            for c2 in range(1, 40):
                for s in range(1, 40):
                    if (c2 + s) % c1:
                        continue
                    t = (c2 + s) // c1
                    if (n * t + 1) % (5 * c2 * s) == 0:
                        hit.add(n)
    bad = [n for n in sorted(hit) if solvable_direct(n) is None]
    return sorted(hit), bad


def edge_cases():
    out = []
    # t = 0 forces c2 + s = 0: impossible with c2, s >= 1.
    out.append(all(c2 + s != 0 for c2 in range(1, 5) for s in range(1, 5)))
    # n = 1: hypotheses can hold (t = 4, c2 = q = s = 1, c1 * 4 = 2 fails; try others)
    sols = []
    for c1 in range(1, 30):
        for c2 in range(1, 30):
            for s in range(1, 30):
                if (c2 + s) % c1 == 0:
                    t = (c2 + s) // c1
                    if (1 * t + 1) % (5 * c2 * s) == 0:
                        sols.append((c1, c2, s, t, (t + 1) // (5 * c2 * s)))
    out.append(sols[:5])
    return out


if __name__ == "__main__":
    print("part 1: instances checked:", part1())
    hit, bad = part2()
    print("part 2: n reached:", hit)
    print("part 2: reached but not solvable by direct search:", bad)
    print("edge cases:", edge_cases())
    print("direct search sanity: n=1 ->", solvable_direct(1), " n=2 ->", solvable_direct(2))
