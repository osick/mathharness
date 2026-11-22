{"id": "classes-mod-5", "title": "The classes 0, 2, 3, 4 modulo 5", "rests_on_open": false, "verdict": "pass", "reason": "The four explicit triples are positive and satisfy 5xyz = n(yz+xz+xy) for all n ≥ 2 in the classes 0, 2, 3, 4 mod 5 (algebra checked by hand, numerically for k < 3000, and via correct use of the divisor-pair lemma), and the four Lean theorems literally state the claim non-vacuously.", "usd": 0.5002, "seconds": 32, "error": ""}
---
**Referee report: `blueprint/classes-mod-5.md` ("The classes 0, 2, 3, 4 modulo 5")**

**The statement, in my words.** Every integer n ≥ 2 with n ≢ 1 (mod 5) is solvable, meaning there are positive integers x, y, z with 5xyz = n(yz + xz + xy). Explicitly, writing n = 5k + r with k ≥ 0 and r ∈ {0, 2, 3, 4}, the triples are:
- r = 0: (2k, 3k, 6k)
- r = 2: (k+1, (k+1)(2k+1), n(2k+1))
- r = 3: (k+1, n(k+1), n(k+1))
- r = 4: (k+1, 2n(k+1), 2n(k+1))

**Attempts to refute.**
- Exact integer check of the table for every k from 0 to 2999 and all four residues, skipping only n < 2 (about 12,000 values of n up to roughly 15,000). Positivity and the equation 5xyz = n(yz + xz + xy) hold in every case; no failure.
- Boundary cases by hand:
  - n = 2 (r = 2, k = 0): (1, 1, 2), and 1 + 1 + 1/2 = 5/2.
  - n = 3 (r = 3, k = 0): (1, 3, 3), and 1 + 1/3 + 1/3 = 5/3.
  - n = 4 (r = 4, k = 0): (1, 8, 8), and 1 + 1/8 + 1/8 = 5/4.
  - n = 5 (r = 0, k = 1): (2, 3, 6), and 1/2 + 1/3 + 1/6 = 1 = 5/5.
- The only degenerate point is r = 0, k = 0, where the table gives (0, 0, 0). That is n = 0, which the standing hypothesis n ≥ 2 excludes, and the proof says so explicitly ("k ≥ 1 because n ≥ 2"). The "Explicitly" paragraph does not restate n ≥ 2, but it elaborates the first sentence, so I read this as wording and not as a missing hypothesis.
- Scope: the residues 0, 2, 3, 4 are exactly the classes with n ≢ 1 (mod 5), so nothing is left out.

**Lean read-back.**
- `Solvable n` is `∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5*x*y*z = n*(y*z + x*z + x*y)`, which is the blueprint definition word for word.
- `mod_5_0` (in `Results.lean`) and `mod_5_2`, `mod_5_3`, `mod_5_4` (in `Mod5.lean`) each read `(n : Nat) (hn : 2 ≤ n) (h : n % 5 = r) : Solvable n`.
- These are not vacuous: the hypotheses are satisfiable (n = 5, 2, 3, 4).
- Together they assert exactly the first sentence of the statement.
- The witnesses in the Lean proofs are the table's triples, so the explicit table is mirrored as well, though the theorem statements only assert existence.
- No truncated subtraction or division appears in the theorem statements, so there is no natural-number arithmetic trap.

**The proof, step by step.**
1. Reduction: a positive triple satisfying the equation is the definition of solvable. Holds.
2. Case r = 0: n = 5k with k ≥ 1, so 2k, 3k, 6k are positive. Then 5xyz = 5·36k³ = 180k³, and n(yz + xz + xy) = 5k(18k² + 12k² + 6k²) = 180k³. Holds.
3. Cases r = 2, 3, 4: with x = k + 1 and a = 5 − r ∈ {3, 2, 1}, 5x = 5k + 5 = n + a. Here n ≥ 2 and a ≥ 1 are positive, so the hypotheses of [[divisor-pair]] on n, a, x are met. What remains is to exhibit positive divisors d₁, d₂ of nx with a | d₁ + d₂.
   - r = 4, a = 1: d₁ = d₂ = 1 divide nx, and 1 | 2, so s = 2 and y = z = 2nx = 2n(k+1). Matches the table.
   - r = 3, a = 2: d₁ = d₂ = 1, and 2 | 2, so s = 1 and y = z = n(k+1). Matches.
   - r = 2, a = 3: d₁ = n and d₂ = x are positive divisors of nx. d₁ + d₂ = (5k+2) + (k+1) = 6k + 3 = 3(2k+1), so s = 2k + 1 ≥ 1. Then y = x·s = (k+1)(2k+1) and z = n·s = n(2k+1). Matches.
4. In each case the lemma's conclusion (x, y, z positive integers satisfying the equation) is exactly what is needed, and I confirmed the three identities independently by direct algebra. For example, for r = 2: 5/n − 1/(k+1) = 3/(n(k+1)), and 1/((k+1)(2k+1)) + 1/(n(2k+1)) = (n + k + 1)/(n(k+1)(2k+1)) = 3/(n(k+1)).

Every step holds. The only citations are [[solvable]] (a definition) and [[divisor-pair]], which is used within its hypotheses.

**Remarks (not gaps).**
- The Notes sentence "5x − n ≥ 4 for every admissible x" in the class 1 mod 5 is commentary outside the statement and I did not referee it.
- The "Explicitly" paragraph would be cleaner if it repeated "n ≥ 2" or said "k ≥ 1 when r = 0".

REASON: The four explicit triples are positive and satisfy 5xyz = n(yz+xz+xy) for all n ≥ 2 in the classes 0, 2, 3, 4 mod 5 (algebra checked by hand, numerically for k < 3000, and via correct use of the divisor-pair lemma), and the four Lean theorems literally state the claim non-vacuously.
VERDICT: pass
