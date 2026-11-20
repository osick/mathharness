"""The tables of blueprint/cover-278460.md, generated and checked with exact integers.

usage: python3 code/cover_table.py

1. The 22 family classes that code/gen_lean.py 278460 --base 420 chooses, each with its parameters
   as polynomials in t (n = M t + r) and the identities that make it a case of four-families.
   The identities are checked as polynomial identities (coefficients of 1 and t), and the solution
   is checked for t = 0..20.
2. The grid of the residues modulo 278460 with n = 1 (mod 1260), by (n mod 13, n mod 17):
   which class solves each, and the residue where none does.  The residues left are compared
   with the list E_1 of blueprint/leftover-278460.md, and the whole covering is checked again
   by brute force over all 278460 residues.
"""
from families import classes, solution, is_solution

L = 278460
E1 = [1, 13861, 22681, 25201, 32761, 46621, 47881, 64261, 65521, 71821, 88201, 90721, 97021,
      98281, 107101, 114661, 120961, 128521, 129781, 131041, 139861, 153721, 161281, 162541, 163801,
      172621, 194041, 195301, 196561, 219241, 221761, 228061, 235621, 238141, 243181, 259561, 260821,
      262081, 270901]

# (modulus, residue, family) exactly as lean/FiveOverN/Classes278460.lean has them
CHOSEN = [
    (9, 4, ("B", 2, 1, 2)), (9, 7, ("B", 2, 2, 1)),
    (34, 27, ("B", 7, 7, 1)), (34, 29, ("B", 7, 1, 7)), (34, 33, ("B", 7, 1, 1)),
    (39, 19, ("B", 8, 1, 2)), (39, 31, ("B", 8, 8, 1)), (39, 34, ("B", 8, 1, 8)), (39, 37, ("B", 8, 2, 1)),
    (65, 51, ("A", 1, 13, 14)),
    (85, 66, ("C", 1, 17, 9)), (85, 76, ("A", 1, 17, 9)),
    (119, 99, ("B", 24, 1, 6)), (119, 113, ("B", 24, 6, 1)),
    (130, 101, ("C", 1, 26, 9)), (130, 121, ("A", 1, 26, 9)),
    (6630, 6481, ("C", 3, 442, 89)), (6630, 6541, ("A", 3, 442, 89)),
    (9945, 2746, ("C", 17, 117, 134)), (9945, 9811, ("A", 17, 117, 134)),
    (19890, 8011, ("D", 234, 1, 17)), (19890, 15661, ("D", 234, 17, 1)),
]


class Lin:
    """u t + v with integers u, v."""
    def __init__(self, u, v):
        self.u, self.v = u, v

    def __add__(self, o):
        o = o if isinstance(o, Lin) else Lin(0, o)
        return Lin(self.u + o.u, self.v + o.v)
    __radd__ = __add__

    def __mul__(self, k):
        assert isinstance(k, int)
        return Lin(self.u * k, self.v * k)
    __rmul__ = __mul__

    def __eq__(self, o):
        return (self.u, self.v) == (o.u, o.v)

    def div(self, k):
        assert self.u % k == 0 and self.v % k == 0
        return Lin(self.u // k, self.v // k)

    def __str__(self):
        if self.u == 0:
            return str(self.v)
        return (f"{self.u}t" if self.u != 1 else "t") + (f"+{self.v}" if self.v else "")


def row(m, c, fam):
    n = Lin(m, c)
    t, p, q, r = fam
    if t in "AC":
        a, b, k = p, q, r
        cc = (a + b) // k
        assert a + b == cc * k
        lhs = n + k if t == "A" else n * k + 1
        d = lhs.div(5 * a * b)
        assert d * (5 * a * b) == lhs and d.v >= 1 and d.u >= 0
        left = "n+k" if t == "A" else "nk+1"
        return (f"| ${c} \\bmod {m}$ | ${n}$ | {t} | $a={a},\\ b={b},\\ c={cc},\\ k={k},\\ d={d}$ | "
                f"$a+b = {a + b} = ck$; ${left} = {lhs} = 5abd$ |")
    if t == "B":
        w, e1, e2 = p, q, r
        f1, f2 = w // e1, w // e2
        assert w == e1 * f1 == e2 * f2
        s = (n * e2 + e1).div(5 * w - 1)
        assert n * e2 + e1 + s == s * (5 * w) and s.v >= 1 and s.u >= 0
        return (f"| ${c} \\bmod {m}$ | ${n}$ | B | $w={w},\\ e_1={e1},\\ f_1={f1},\\ e_2={e2},\\ f_2={f2},\\ s={s}$ | "
                f"$e_1 + ne_2 + s = {n * e2 + e1 + s} = 5ws$ |")
    if t == "D":
        mm, e1, e2 = p, q, r
        x = (n + mm).div(5)
        f1, f2 = x.div(e1), x.div(e2)
        s = (n * e2 + e1).div(mm)
        assert x * 5 == n + mm and f1 * e1 == x and f2 * e2 == x and s * mm == n * e2 + e1
        assert x.v >= 1 and s.v >= 1
        return (f"| ${c} \\bmod {m}$ | ${n}$ | D | $m={mm},\\ x={x},\\ e_1={e1},\\ f_1={f1},\\ e_2={e2},\\ f_2={f2},\\ s={s}$ | "
                f"$5x = {x * 5} = n+m$; $e_1f_1 = e_2f_2 = x$; $e_1 + ne_2 = {n * e2 + e1} = ms$ |")
    raise ValueError(fam)


def main():
    allc = {(m, c, fam) for m, c, fam in classes(L)}
    print("| class | $n$ | case | parameters | check |")
    print("|---|---|---|---|---|")
    for m, c, fam in CHOSEN:
        assert L % m == 0 and (m, c, fam) in allc
        for t in range(0, 21):
            assert is_solution(m * t + c, solution(fam, m * t + c)), (fam, t)
        print(row(m, c, fam))
    print()

    # the grid: n = 1 (mod 1260), a = n mod 13, b = n mod 17
    names = [(m, c) for m, c, _ in CHOSEN]
    left = []
    # the classes that, for n = 1 (mod 420), only look at n mod 9, n mod 13 or n mod 17
    for n in range(1, L, 420):
        assert n % 9 in (1, 4, 7)
    solved_a = {6: (39, 19), 5: (39, 31), 8: (39, 34), 11: (39, 37), 12: (65, 51), 10: (130, 101), 4: (130, 121)}
    solved_b = {10: (34, 27), 12: (34, 29), 16: (34, 33), 15: (85, 66), 8: (85, 76), 14: (119, 99), 11: (119, 113)}
    for a, (m, c) in solved_a.items():
        assert (m, c) in names and all(n % m == c for n in range(1, L, 420) if n % 13 == a)
    for b, (m, c) in solved_b.items():
        assert (m, c) in names and all(n % m == c for n in range(1, L, 420) if n % 17 == b)
    ra = [a for a in range(1, 13) if a not in solved_a]
    rb = [b for b in range(1, 17) if b not in solved_b]
    print("n mod 13 not settled:", ra, "  n mod 17 not settled:", rb)
    print()
    print("| $a \\backslash b$ | " + " | ".join(f"${b}$" for b in rb) + " |")
    print("|---|" + "---|" * len(rb))
    for a in ra:
        cells = []
        for b in rb:
            (n,) = [n for n in range(1, L, 1260) if n % 13 == a and n % 17 == b]
            hit = [(m, c) for m, c in names if n % m == c]
            if hit:
                (m, c), = hit
                cells.append(f"*{c} mod {m}*")
            else:
                cells.append(f"${n}$")
                left.append(n)
        print(f"| ${a}$ | " + " | ".join(cells) + " |")
    print()
    assert sorted(left) == E1, "the residues left are not E_1"
    print(f"residues left: {len(left)}, equal to E_1")

    # the whole statement once more, by brute force over all residues mod L
    base = [(2, 0), (3, 0), (5, 0), (7, 0), (4, 3), (5, 2), (5, 3), (5, 4), (14, 9), (14, 11), (14, 13),
            (15, 11), (35, 26), (35, 31)]
    every = base + [(13, 0), (17, 0)] + names
    bad = [r for r in range(L) if not any(r % m == c for m, c in every)]
    assert bad == E1
    print(f"brute force over all {L} residues: exactly E_1 lies in none of the {len(every)} classes")


main()
