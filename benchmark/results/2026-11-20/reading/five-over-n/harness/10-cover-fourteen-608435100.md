{"id": "cover-fourteen-608435100", "title": "Every n outside fourteen residue classes modulo 608435100 is solvable", "rests_on_open": false, "verdict": "pass", "reason": "The five case-(C) identities hold coefficientwise, the five residues mod 125 exhaust the class 377870221 mod L and each lands in a Step 1 class by CRT (checked exhaustively mod 5L), and the remainder is exactly the cited fifteen-class cover; the Lean theorem states the same thing.", "usd": 1.3508, "seconds": 105, "error": ""}
---
# Referee report: `cover-fourteen-608435100`

**Statement, in my words.** Let L = 608435100 = 2²·3²·5²·7·13·17·19·23. The statement makes two claims:
- every integer n ≥ 2 whose residue mod L is not one of fourteen listed numbers is solvable (5xyz = n(yz+xz+xy) with x, y, z > 0);
- in particular the whole class n ≡ 377870221 (mod L) is solvable, which the cited `cover-608435100` still excluded.

**Lean read-back.** `FiveOverN.cover_608435100_fourteen` takes `n : Nat`, `2 ≤ n` and fourteen hypotheses `n % 608435100 ≠ r`, and concludes `Solvable n`.
- The fourteen numbers, parsed from the Lean signature, equal the fourteen of the blueprint statement.
- The theorem is not vacuous: the hypotheses hold for all but 14 of the L residues.
- `mod_608435100_377870221` has the exact form PROBLEM.md asks for and is the second sentence of the statement.
- The proof calls `cover_608435100`, whose fifteen hypotheses are the fifteen numbers of the cited blueprint statement, and `familyC`, which is case (C) of `four-families` verbatim.
- No `sorry`, `native_decide` or `axiom` appears in `lean/`. I did not rebuild; the build is taken as given.

**Attempts to break it (exact integer arithmetic, my own script).**
- The fourteen numbers are distinct, lie in [0, L), and equal the fifteen of `cover-608435100` minus 377870221, parsed from both files. The factorisation of L and L = 32022900·19 are correct.
- For each of the five Step 1 rows, both identities hold coefficient by coefficient:
  - 171 mod 250: a+b = ck = 19t+38, nk+1 = 5abd = 4750t+3250
  - 346 mod 375: 194t+194, 72750t+67125
  - 1321 mod 1500: 419t+419, 628500t+553500
  - 1496 mod 1625: 4094t+4094, 6652750t+6124625
  - 2021 mod 4750: 369t+1107, 1752750t+745750
- For each row and t = 0..2999, the triple (abdn, acd, bcd) is positive and satisfies both the cleared equation and 5/n = 1/x+1/y+1/z as exact fractions.
- 377870221 leaves residues 1, 1, 7, 21 mod 12, 13, 19, 25, and the four displayed decompositions are correct.
- For n = 377870221 + L·s, s = 0..19999, every n falls in one of the five classes and the resulting triple is an exact solution. The residues mod 125 are 21, 46, 71, 96, 121, 4000 times each. The smallest member, 377870221, is ≡ 96 mod 125 and lies in 346 mod 375 with t = 1007653.
- Exhaustively: the lcm of L and the five moduli is 5L, and all 5 residues mod 5L above the class lie in a Step 1 class. This is a complete check of Step 2, not a sample.
- Boundary: r < M in every row, so t ≥ 0 covers every n ≥ 1 of the class; t = 0 gives positive a, b, c, d in every row.
- Brute-force search finds a solution for every n in 2..1200. This only tests the cited cover, since the new class starts at 377870221.
- The project's own `code/gen_close.py`, run without `--write`, reports the same five sub-classes and the same fourteen leftovers.

No counterexample found.

**The proof, step by step.**
- *Step 1.* In each row b, d, k are positive constants and a, c are linear in t with non-negative coefficients and positive constant term, so a, b, c, d > 0 for t ≥ 0. The two identities are polynomial identities (checked above), so hypothesis (C) of `four-families` holds with n ≥ 1. Holds.
- *Step 2.* 12, 13, 19, 25 divide L, so n inherits the residues 1, 1, 7, 21. From n ≡ 21 (mod 25), n mod 125 is one of 21, 46, 71, 96, 121, and these are all the possibilities. In each case M = 125g with g ∈ {38, 2, 12, 3, 13} coprime to 125, r ≡ j (mod 125) and r ≡ n (mod g). For g = 38 this uses n odd and n ≡ 7 (mod 19), hence n ≡ 7 (mod 38), and 2021 = 38·53+7. The Chinese remainder theorem then gives n ≡ r (mod M). All five rows of the table are numerically correct. Holds.
- *Step 3.* If ρ = 377870221, Step 2 applies. Otherwise ρ avoids all fifteen numbers and `cover-608435100` applies within its hypotheses (n ≥ 2, same modulus, same fifteen numbers). Holds.

Every step is justified in a few lines; I found no "clearly" or "similarly" hiding work. The proof quantifies over all n ≥ 2, not over an enumerated range: Step 1 is a polynomial identity in t and Step 2 is a finite, complete case split.

**Remarks that do not affect the verdict.**
- Step 2 lists "4, 3, 13, 19, 25 divide L" and then uses the modulus 12; 12 | L follows since gcd(4, 3) = 1. Cosmetic.
- The Notes contain claims marked "exploration" (no linear class with modulus dividing L contains the class; counts of sub-classes left mod 5L; the search over auxiliary primes). They are not part of the statement, nothing in the proof uses them, and I did not referee them.
- Checked from the Notes: φ(L) = 109486080, all fourteen leftovers are coprime to L, and the class is (n mod 23, n mod 25, n mod 19) = (1, 21, 7) with n ≡ 1 (mod 278460).
- The statement inherits whatever `cover-608435100` and `four-families` are worth; those belong to other referees.

REASON: The five case-(C) identities hold coefficientwise, the five residues mod 125 exhaust the class 377870221 mod L and each lands in a Step 1 class by CRT (checked exhaustively mod 5L), and the remainder is exactly the cited fifteen-class cover; the Lean theorem states the same thing.
VERDICT: pass
