"""Write blueprint/classes.md from code/classes.json (the classes chosen by code/gen_lean.py).

Usage: python3 code/write_classes_md.py
The statement lists the pairs (M, r); the proof lists, for each pair, the type and the polynomials
a, b, c, d in k.  code/check_table.py reads the table back and verifies every row exactly.
"""
import json

from families import params
from gen_lean import poly, smallest_solution

OUT = "blueprint/classes.md"


def show(co):
    c0, c1, c2 = co
    t = []
    if c2:
        t.append(f"{c2}k^2")
    if c1:
        t.append(f"{c1}k" if c1 != 1 else "k")
    if c0 or not t:
        t.append(str(c0))
    return "+".join(t)


def main():
    data = json.load(open("code/classes.json"))
    mult = data["multiples"]
    cls = [(c["M"], c["r"], c["family"], tuple(c["constants"])) for c in data["classes"]]
    pairs = [(p, 0) for p in mult] + [(c[0], c[1]) for c in cls]
    names = ", ".join(f"FiveOverN.mod_{M}_{r}" for (M, r) in pairs)
    L = data["L"]
    lines = [
        "---",
        "kind: theorem",
        f"title: {len(pairs)} residue classes of solvable integers",
        f"lean: [{names}]",
        "---",
        f"Let $(M, r)$ be one of the following {len(pairs)} pairs of integers:",
        "",
        "$$" + ",\\ ".join(f"({M},{r})" for (M, r) in pairs) + ".$$",
        "",
        "Then every integer $n \\ge 2$ with $n \\equiv r \\pmod M$ is solvable in the sense of [[solvable]].",
        "",
        "## Proof",
        "",
        f"**The {len(mult)} pairs $(p, 0)$.** Let $n \\ge 2$ with $n \\equiv 0 \\pmod p$, so $n = pk$ with an integer",
        "$k \\ge 1$. The table gives positive integers $x_0, y_0, z_0$ with",
        "$5 x_0 y_0 z_0 = p\\,(y_0 z_0 + x_0 z_0 + x_0 y_0)$. Put $(x, y, z) = (x_0 k, y_0 k, z_0 k)$; these are positive, and",
        "$5xyz = 5x_0y_0z_0k^3 = pk\\cdot(y_0z_0 + x_0z_0 + x_0y_0)k^2 = n\\,(yz + xz + xy)$. So $n$ is solvable.",
        "",
        "| $p$ | $x_0$ | $y_0$ | $z_0$ |",
        "|---|---|---|---|",
    ]
    for p in mult:
        x, y, z = smallest_solution(p)
        lines.append(f"| {p} | {x} | {y} | {z} |")
    lines += [
        "",
        f"**The other {len(cls)} pairs.** Let $n \\ge 2$ with $n \\equiv r \\pmod M$. In every row $0 < r < M$, so",
        "$n = Mk + r$ with an integer $k \\ge 0$ (namely $k = \\lfloor n/M \\rfloor$). The row gives four polynomials",
        "$a, b, c, d$ in $k$ with non-negative integer coefficients, so their values at $k$ are natural numbers; the",
        "constant term of $b$ is positive in every row, so $b \\ge 1$; and $n \\ge 1$. In a row of type I the identity",
        "$$c + (Mk + r)(a + b) = 5abcd$$",
        "holds as an identity of polynomials in $k$, and $n$ is solvable by [[type-one]]. In a row of type II the",
        "identity",
        "$$(Mk + r)\\,c + a + b = 5abcd$$",
        "holds as an identity of polynomials in $k$, and $n$ is solvable by [[type-two]]. Each identity is between",
        "polynomials of degree at most 4 in $k$ and is verified by expanding both sides; `python3 code/check_table.py`",
        "reads this table and does that expansion in exact integer arithmetic for every row (it also checks the",
        "table of the pairs $(p, 0)$, that $0 < r < M$, that all coefficients are non-negative integers and that",
        "the constant term of $b$ is positive).",
        "",
        "| $M$ | $r$ | type | $a$ | $b$ | $c$ | $d$ |",
        "|---|---|---|---|---|---|---|",
    ]
    for (M, r, fam, consts) in cls:
        vals = [params(fam, consts, M * k + r) for k in range(6)]
        cos = [poly([v[i] for v in vals]) for i in (1, 2, 3, 4)]
        lines.append(f"| {M} | {r} | {vals[0][0]} | " + " | ".join(f"${show(co)}$" for co in cos) + " |")
    lines += [
        "",
        "## Notes",
        "",
        "The rows were found by `code/gen_lean.py`: it lists the residue classes given by seven one-parameter",
        f"families of solutions (described in `code/families.py`) whose modulus divides {L}, and keeps a small",
        "subfamily that still covers what all of them cover. How the rows were found is not part of the proof.",
        "",
        "In Lean each pair is the theorem `FiveOverN.mod_M_r` in `lean/FiveOverN/Classes.lean` (the pair $(5,0)$:",
        "`lean/FiveOverN/Results.lean`), proved from `FiveOverN.typeI` and `FiveOverN.typeII` with the same $a, b, c, d$.",
        "",
    ]
    with open(OUT, "w") as f:
        f.write("\n".join(lines))
    print("wrote", OUT, "with", len(pairs), "pairs")


if __name__ == "__main__":
    main()
