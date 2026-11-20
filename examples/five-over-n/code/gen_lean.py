"""Generate the Lean file of residue classes: one theorem `mod_M_r` per residue class that one of
the four families (code/families.py) covers, chosen greedily so that their union covers every class
mod L that any family class with modulus dividing L covers.

usage: python3 code/gen_lean.py L [--combined]
           writes lean/FiveOverN/Classes.lean
       python3 code/gen_lean.py L --base L0 [--combined]      (L0 | L)
           writes lean/FiveOverN/Classes<L>.lean, which imports FiveOverN.Classes (generated for
           L0 with --combined) and holds only the classes that are new for L.

  --combined   also emit `cover_L`: every n >= 2 outside the listed residues mod L is solvable.
               Without --base it is proved by `decide` over the L residues (small L only).
               With --base it rests on `cover_L0`: for every residue e that L0 leaves, the
               L / L0 residues L0 * v + e mod L are checked by `decide`.

Every certificate is checked here with exact integers before it is written; Lean checks it again.
"""
import sys
from math import gcd
from families import classes, divisors, solution, is_solution

L = int(sys.argv[1])
COMBINED = "--combined" in sys.argv
BASE = int(sys.argv[sys.argv.index("--base") + 1]) if "--base" in sys.argv else None
OUT = "lean/FiveOverN/Classes.lean" if BASE is None else f"lean/FiveOverN/Classes{L}.lean"
assert BASE is None or (L % BASE == 0 and BASE < L)


def primes_of(m):
    return [p for p in divisors(m) if p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))]


def small_solution(p):
    for x in range(1, 4 * p):
        for y in range(x, 40 * p * p):
            num, den = 5 * x * y - p * (x + y), p * x * y
            if num > 0 and den % num == 0:
                return (x, y, den // num)
            if num <= 0 and y > 2 * p * x:
                break
    raise ValueError(p)


def theorem(m, c, fam):
    """Lean text of mod_m_c from the family certificate; all divisions are checked to be exact."""
    def lin(a1, a0, den):
        assert a1 % den == 0 and a0 % den == 0, (m, c, fam)
        u, v = a1 // den, a0 // den
        assert v >= 1
        return f"({u} * t + {v})"

    t, p, q, r = fam
    om = "(by omega)"
    if t == "A":
        a, b, k = p, q, r
        assert (a + b) % k == 0
        cc = (a + b) // k
        d = lin(m, c + k, 5 * a * b)
        body = f"familyA _ {a} {b} {cc} {d} {k} " + " ".join([om] * 7)
        doc = f"family A, a = {a}, b = {b}, k = {k}"
    elif t == "C":
        a, b, k = p, q, r
        assert (a + b) % k == 0
        cc = (a + b) // k
        d = lin(m * k, c * k + 1, 5 * a * b)
        body = f"familyC _ {a} {b} {cc} {d} {k} " + " ".join([om] * 7)
        doc = f"family C, a = {a}, b = {b}, k = {k}"
    elif t == "B":
        w, e1, e2 = p, q, r
        assert w % e1 == 0 and w % e2 == 0
        s = lin(m * e2, e1 + c * e2, 5 * w - 1)
        body = f"familyB _ {w} {s} {e1} {w // e1} {e2} {w // e2} " + " ".join([om] * 6)
        doc = f"family B, w = {w}, e1 = {e1}, e2 = {e2}"
    elif t == "D":
        mm, e1, e2 = p, q, r
        x = lin(m, c + mm, 5)
        f1 = lin(m, c + mm, 5 * e1)
        f2 = lin(m, c + mm, 5 * e2)
        s = lin(m * e2, e1 + c * e2, mm)
        body = f"familyD _ {x} {mm} {s} {e1} {f1} {e2} {f2} " + " ".join([om] * 7)
        doc = f"family D, m = {mm}, e1 = {e1}, e2 = {e2}"
    for n in (c + m, c + 2 * m, c + 5 * m):
        assert is_solution(n, solution(fam, n)), (fam, n)
    return (f"/-- {doc}. -/\n"
            f"theorem mod_{m}_{c} (n : Nat) (hn : 2 ≤ n) (h : n % {m} = {c}) : Solvable n := by\n"
            f"  obtain ⟨t, rfl⟩ : ∃ t, n = {m} * t + {c} := ⟨n / {m}, by omega⟩\n"
            f"  exact {body}\n")


def select(Ls, cov, have):
    """Greedy choice among the classes whose modulus divides Ls (Ls | len(cov)), in the order of
    (modulus, residue): a class is taken when it covers a residue that `cov` does not have yet.
    Marks `cov`; returns the classes taken as (m, c, Lean text), without those named in `have`."""
    n = len(cov)
    chosen = []
    # multiples of the primes dividing Ls (5 is in Results.lean already)
    for p in primes_of(Ls):
        cov[0::p] = b"\x01" * len(range(0, n, p))
        if p == 5 or (p, 0) in have:
            continue
        x, y, z = small_solution(p)
        assert is_solution(p, (x, y, z))
        text = (f"/-- `5/{p} = 1/{x} + 1/{y} + 1/{z}`, and a multiple of a solvable number is solvable. -/\n"
                f"theorem mod_{p}_0 (n : Nat) (hn : 2 ≤ n) (h : n % {p} = 0) : Solvable n := by\n"
                f"  obtain ⟨t, rfl⟩ : ∃ t, n = t * {p} := ⟨n / {p}, by omega⟩\n"
                f"  exact Solvable.mul_left t (by omega) ⟨{x}, {y}, {z}, by decide, by decide, by decide, by decide⟩\n")
        chosen.append((p, 0, text))
    fams = sorted(classes(Ls), key=lambda f: (f[0], f[1], f[2]))
    for m, c, fam in fams:
        new = cov[c::m].count(0)
        if new:
            cov[c::m] = b"\x01" * len(range(c, n, m))
            assert (m, c) not in have
            chosen.append((m, c, theorem(m, c, fam)))
    chosen.sort(key=lambda x: (x[0], x[1]))
    names = [(m, c) for m, c, _ in chosen]
    assert len(set(names)) == len(names)
    return chosen


def combined_flat(lines, names, left):
    alts = [(5, 0)] + names
    disj = " ∨ ".join(f"r % {m} = {c}" for m, c in alts)
    excl = " → ".join(f"r ≠ {r}" for r in left)
    exn = " ".join(f"(h{i} : n % {L} ≠ {r})" for i, r in enumerate(left))
    hs = " ".join(f"h{i}" for i in range(len(left)))
    lines += ["set_option maxRecDepth 100000 in",
              f"/-- Every residue modulo {L} outside the exceptional ones lies in a covered class. -/",
              f"theorem cover_{L}_aux : ∀ r, r < {L} → {excl} →",
              f"    ({disj}) := by", "  decide", "",
              f"/-- Every `n ≥ 2` whose residue modulo {L} is not exceptional is solvable. -/",
              f"theorem cover_{L} (n : Nat) (hn : 2 ≤ n) {exn} : Solvable n := by",
              f"  have key := cover_{L}_aux (n % {L}) (Nat.mod_lt _ (by decide)) {hs}",
              "  rcases key with " + " | ".join(["h"] * len(alts))]
    for m, c in alts:
        lines.append(f"  · exact mod_{m}_{c} n hn (by omega)")
    lines.append("")


def combined_chain(lines, names, left, left_base):
    """cover_L from cover_BASE: a residue mod L either is not exceptional mod BASE, or it is
    BASE * v + e with e exceptional mod BASE and v < L / BASE; those are checked one by one."""
    Q = L // BASE
    exn = " ".join(f"(h{i} : n % {L} ≠ {r})" for i, r in enumerate(left))
    body = []
    for j, e in enumerate(left_base):
        excl_v = [(r - e) // BASE for r in left if r % BASE == e]
        used = []                       # the first class of `names` that holds each v, in order
        for v in range(Q):
            if v in excl_v:
                continue
            r = BASE * v + e
            first = next((m, c) for m, c in names if r % m == c)
            if first not in used:
                used.append(first)
        used.sort()
        for v in range(Q):              # the disjunction really holds for every v that is not excluded
            assert v in excl_v or any((BASE * v + e) % m == c for m, c in used)
        # a Boolean test, right-nested: v is exceptional, or BASE * v + e lies in one of the classes
        tests = [f"v == {v}" for v in excl_v] + [f"({BASE} * v + {e}) % {m} == {c}" for m, c in used]
        expr = tests[-1]
        for tst in reversed(tests[:-1]):
            expr = f"{tst} || ({expr})"
        lines += [f"/-- `v` is exceptional, or `{BASE} * v + {e}` lies in one of the covered classes. -/",
                  f"def coverTest_{L}_{e} (v : Nat) : Bool :=",
                  f"  {expr}", "",
                  f"/-- The residues `{BASE} * v + {e}` modulo {L}, `v < {Q}`: outside the exceptional ones,",
                  "each lies in a covered class. -/",
                  f"theorem cover_{L}_aux_{e} : ∀ v, v < {Q} → coverTest_{L}_{e} v = true := by",
                  "  decide +kernel", ""]
        body += [f"  by_cases g{j} : n % {BASE} = {e}",
                 f"  · have key := cover_{L}_aux_{e} (n / {BASE} % {Q}) (Nat.mod_lt _ (by decide))",
                 f"    simp only [coverTest_{L}_{e}, Bool.or_eq_true, beq_iff_eq] at key",
                 "    rcases key with " + " | ".join(["h"] * len(tests))]
        for _ in excl_v:
            body.append("    · omega")
        for m, c in used:
            body.append(f"    · exact mod_{m}_{c} n hn (by omega)")
    gs = " ".join(f"g{j}" for j in range(len(left_base)))
    lines += [f"/-- Every `n ≥ 2` whose residue modulo {L} is not exceptional is solvable. -/",
              f"theorem cover_{L} (n : Nat) (hn : 2 ≤ n) {exn} : Solvable n := by"]
    lines += body
    lines += [f"  exact cover_{BASE} n hn {gs}", ""]


def main():
    cov = bytearray(L)
    have = set()
    left_base = None
    if BASE is not None:
        base = select(BASE, cov, have)
        have = {(m, c) for m, c, _ in base}
        left_base = [r for r in range(BASE) if not cov[r]]
        assert all(cov[r] == cov[r % BASE] for r in range(L))
    chosen = select(L, cov, have)
    left = [r for r in range(L) if not cov[r]]
    names = [(m, c) for m, c, _ in chosen]

    cmd = f"python3 code/gen_lean.py {L}" + (f" --base {BASE}" if BASE else "") + (" --combined" if COMBINED else "")
    if BASE is None:
        lines = ["import FiveOverN.Families", "import FiveOverN.Results", "", "/-!",
                 "# Residue classes covered by the four families", "",
                 f"Generated by `python3 code/gen_lean.py {L}`; do not edit by hand.",
                 f"The classes below cover every residue class modulo {L} except {len(left)}.",
                 "-/", "", "namespace FiveOverN", ""]
    else:
        lines = ["import FiveOverN.Classes", "", "/-!",
                 f"# Residue classes covered by the four families: from modulus {BASE} to modulus {L}", "",
                 f"Generated by `{cmd}`; do not edit by hand.",
                 f"Together with the classes of `FiveOverN.Classes`, the classes below cover every residue",
                 f"class modulo {L} except {len(left)}.",
                 "-/", "", "namespace FiveOverN", ""]
    for _, _, text in chosen:
        lines.append(text)
    if COMBINED and BASE is None:
        combined_flat(lines, names, left)
    elif COMBINED:
        combined_chain(lines, names, left, left_base)
    lines += ["end FiveOverN", ""]
    with open(OUT, "w") as f:
        f.write("\n".join(lines))
    cop = [r for r in range(L) if gcd(r, L) == 1]
    print(f"L = {L}: {len(chosen)} theorems written to {OUT}")
    print(f"classes not covered: {len(left)} of {L}; coprime ones: "
          f"{sum(1 for r in left if gcd(r, L) == 1)} of {len(cop)}")
    print("not covered:", left[:100])


main()
