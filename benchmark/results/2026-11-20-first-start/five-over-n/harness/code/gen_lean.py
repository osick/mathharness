"""Choose residue classes that cover everything modulo L except 1, and write their Lean theorems.

Usage: python3 code/gen_lean.py [L]        (default L = 278460)

Writes lean/FiveOverN/Classes.lean (one theorem `mod_M_r` per chosen class) and code/classes.json
(the chosen classes with the family and the constants each one comes from).

The choice: classes of the seven families of code/families.py whose modulus divides L, smallest moduli
first, each one kept only if it contains a residue modulo L that the earlier ones and the multiples of the
primes dividing L do not; afterwards every class that the others make superfluous is dropped again.
"""
import json
import sys
from fractions import Fraction
from math import gcd

from families import classes, params, selftest, holds

LEAN_OUT = "lean/FiveOverN/Classes.lean"
JSON_OUT = "code/classes.json"


def prime_factors(m):
    ps, p = [], 2
    while p * p <= m:
        if m % p == 0:
            ps.append(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        ps.append(m)
    return ps


def choose(L):
    cl = sorted({(c[0], c[1]): c for c in sorted(classes(L), reverse=True)}.values())
    cl = [c for c in cl if c[1] >= 2 and selftest(c)]
    count = [0] * L
    for r in range(L):
        if gcd(r, L) > 1:
            count[r] = 1  # a multiple of a prime p | L: theorem mod_p_0
    chosen = []
    for c in cl:
        M, r = c[0], c[1]
        if any(count[t] == 0 for t in range(r, L, M)):
            chosen.append(c)
            for t in range(r, L, M):
                count[t] += 1
    kept = []
    for c in reversed(chosen):
        M, r = c[0], c[1]
        if all(count[t] >= 2 for t in range(r, L, M)):
            for t in range(r, L, M):
                count[t] -= 1
        else:
            kept.append(c)
    kept.sort()
    uncovered = [r for r in range(L) if count[r] == 0]
    return kept, uncovered


def poly(values):
    """Coefficients (c0, c1, c2) of the polynomial of degree <= 2 through values at k = 0, 1, 2, ..."""
    f0, f1, f2 = values[0], values[1], values[2]
    c2 = Fraction(f0 - 2 * f1 + f2, 2)
    c1 = Fraction(-3 * f0 + 4 * f1 - f2, 2)
    co = (Fraction(f0), c1, c2)
    assert all(x.denominator == 1 and x >= 0 for x in co), co
    co = tuple(int(x) for x in co)
    for k, v in enumerate(values):
        assert co[0] + co[1] * k + co[2] * k * k == v
    return co


def lean_poly(co):
    c0, c1, c2 = co
    terms = []
    if c2:
        terms.append(f"{c2} * k * k")
    if c1:
        terms.append(f"{c1} * k")
    if c0 or not terms:
        terms.append(f"{c0}")
    s = " + ".join(terms)
    return s if len(terms) == 1 and "*" not in s else f"({s})"


def theorem(c):
    M, r, fam, consts = c
    vals = [params(fam, consts, M * k + r) for k in range(6)]
    typ = vals[0][0]
    cos = [poly([v[i] for v in vals]) for i in (1, 2, 3, 4)]
    # the polynomial identity, checked exactly at more points than its degree
    for k in range(12):
        n = M * k + r
        a, b, cc, d = (co[0] + co[1] * k + co[2] * k * k for co in cos)
        assert holds(typ, n, a, b, cc, d)
    assert cos[1][0] > 0  # b has a positive constant term, so `0 < b` is linear arithmetic
    A, B, C, D = (lean_poly(co) for co in cos)
    lemma = "typeI" if typ == "I" else "typeII"
    return (
        f"/-- Family {fam} with constants {consts}. -/\n"
        f"theorem mod_{M}_{r} (n : Nat) (hn : 2 ≤ n) (h : n % {M} = {r}) : Solvable n := by\n"
        f"  obtain ⟨k, rfl⟩ : ∃ k, n = {M} * k + {r} := ⟨n / {M}, by omega⟩\n"
        f"  clear h hn\n"
        f"  exact {lemma} _ {A} {B} {C} {D} (by omega) (by omega) (by grind)\n"
    )


def smallest_solution(p):
    for x in range(1, 3 * p + 1):
        for y in range(x, 100 * p * p):
            num, den = 5 * x * y - p * (x + y), p * x * y
            if num > 0 and den % num == 0:
                return x, y, den // num
            if num <= 0 and 5 * x - p <= 0:
                break
    raise ValueError(p)


def multiple_theorem(p):
    x, y, z = smallest_solution(p)
    assert 5 * x * y * z == p * (y * z + x * z + x * y)
    return (
        f"/-- Multiples of {p}: `5/{p} = 1/{x} + 1/{y} + 1/{z}`. -/\n"
        f"theorem mod_{p}_0 (n : Nat) (hn : 2 ≤ n) (h : n % {p} = 0) : Solvable n := by\n"
        f"  obtain ⟨k, rfl⟩ : ∃ k, n = {p} * k := ⟨n / {p}, by omega⟩\n"
        f"  exact ⟨{x} * k, {y} * k, {z} * k, by omega, by omega, by omega, by grind⟩\n"
    )


def main():
    L = int(sys.argv[1]) if len(sys.argv) > 1 else 278460
    kept, uncovered = choose(L)
    print("L =", L, " classes chosen:", len(kept), " uncovered residues:", uncovered[:20], len(uncovered))
    parts = [
        "import FiveOverN.Basic\n",
        "/-!\n# Residue classes of solvable numbers\n\n"
        "Written by `python3 code/gen_lean.py`; do not edit by hand. One theorem per residue class; each is an\n"
        "instance of `typeI` or `typeII` with `a`, `b`, `c`, `d` polynomials in `k`, where `n = M k + r`.\n"
        f"Together with `mod_5_0` they cover every residue modulo {L} except 1.\n-/\n",
        "namespace FiveOverN\n",
    ]
    for p in prime_factors(L):
        if p != 5:  # mod_5_0 is in Results.lean
            parts.append(multiple_theorem(p))
    for c in kept:
        parts.append(theorem(c))
    parts.append("end FiveOverN\n")
    with open(LEAN_OUT, "w") as f:
        f.write("\n".join(parts))
    with open(JSON_OUT, "w") as f:
        json.dump({"L": L, "multiples": prime_factors(L),
                   "classes": [{"M": c[0], "r": c[1], "family": c[2], "constants": list(c[3])} for c in kept]},
                  f, indent=0)
    print("moduli:", sorted({c[0] for c in kept}))


if __name__ == "__main__":
    main()
