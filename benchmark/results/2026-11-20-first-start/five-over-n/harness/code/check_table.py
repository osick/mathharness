"""Verify the two tables in the proof of blueprint/classes.md, exactly.

For every row (M, r, type, a, b, c, d) with a, b, c, d polynomials in k:
  * 0 < r < M; all coefficients are non-negative integers; the constant term of b is positive;
  * type I :  c + (M k + r)(a + b) = 5 a b c d   as polynomials in k;
  * type II:  (M k + r) c + a + b  = 5 a b c d   as polynomials in k.
For every row (p, x0, y0, z0): x0, y0, z0 > 0 and 5 x0 y0 z0 = p (y0 z0 + x0 z0 + x0 y0).
Also: the pairs listed in the statement are exactly the pairs of the two tables.

Polynomials are lists of integer coefficients; nothing is evaluated numerically.  Exit status 0 iff all hold.
"""
import re
import sys

PATH = "blueprint/classes.md"


def parse_poly(s):
    s = s.strip().strip("$").replace(" ", "")
    co = [0, 0, 0]
    for term in s.split("+"):
        m = re.fullmatch(r"(\d*)k(\^2)?", term)
        if m:
            co[2 if m.group(2) else 1] += int(m.group(1) or 1)
        elif re.fullmatch(r"\d+", term):
            co[0] += int(term)
        else:
            sys.exit(f"cannot read the polynomial {s!r}")
    return co


def mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def add(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def norm(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def main():
    text = open(PATH, encoding="utf-8").read()
    statement, proof = text.split("## Proof", 1)
    proof = proof.split("## Notes", 1)[0]
    stated = [(int(M), int(r)) for (M, r) in re.findall(r"\((\d+),(\d+)\)", statement.split("$$")[1])]
    pairs, rows, mults = [], 0, 0
    for line in proof.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and cells[0].isdigit():
            p, x, y, z = map(int, cells)
            assert min(x, y, z) > 0 and p >= 2, line
            assert 5 * x * y * z == p * (y * z + x * z + x * y), line
            pairs.append((p, 0))
            mults += 1
        elif len(cells) == 7 and cells[0].isdigit():
            M, r, typ = int(cells[0]), int(cells[1]), cells[2]
            a, b, c, d = (parse_poly(s) for s in cells[3:])
            assert 0 < r < M, line
            assert all(x >= 0 for p in (a, b, c, d) for x in p) and b[0] > 0, line
            n = [r, M]
            rhs = mul(mul(mul(mul([5], a), b), c), d)
            if typ == "I":
                lhs = add(c, mul(n, add(a, b)))
            elif typ == "II":
                lhs = add(add(mul(n, c), a), b)
            else:
                sys.exit(f"unknown type in {line}")
            assert norm(lhs) == norm(rhs), f"identity fails in the row {line}"
            pairs.append((M, r))
            rows += 1
    assert len(set(pairs)) == len(pairs), "a pair occurs twice"
    assert sorted(pairs) == sorted(stated), "the statement and the tables list different pairs"
    print(f"{mults} rows (p, x0, y0, z0) and {rows} rows (M, r, type, a, b, c, d) verified;"
          f" they are the {len(stated)} pairs of the statement")


if __name__ == "__main__":
    main()
