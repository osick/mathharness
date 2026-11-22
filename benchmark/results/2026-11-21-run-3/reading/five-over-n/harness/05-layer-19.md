{"id": "layer-19", "title": "The class 1 modulo 278460, twelve residues modulo 19 and ten pairs of residues modulo 23 and 19", "rests_on_open": false, "verdict": "pass", "reason": "The Lean theorem `layer_19` literally states the proposition with the unmodified `Solvable`, and an independent exact check of all 21 CRT rows, the coverage of the hypothesis, and the 21 parametrised identities (t = 0..2999) plus the multiple-of-19 triple found no failure in any step.", "usd": 0.9473, "seconds": 48, "error": ""}
---
**Referee report: `blueprint/layer-19.md`**

**The statement, in my words.** Let n ≥ 2 with n ≡ 1 (mod 278460), k = n mod 23, ρ = n mod 19. If (A) ρ ∈ {0,3,4,5,6,9,13,14,15,16,17,18}, or (B) (k,ρ) is one of the ten listed pairs, then there are positive integers x, y, z with 5xyz = n(yz+xz+xy).

**Lean read-back.** `FiveOverN.layer_19 (n : Nat) (hn : 2 ≤ n) (h : n % 278460 = 1) (hc : …) : Solvable n`.
- `hc` is a 22-fold disjunction: the twelve conditions `n % 19 = ρ` and the ten conjunctions `n % 23 = k ∧ n % 19 = ρ`. I compared them one by one with (A) and (B); they agree.
- `Solvable` is the unmodified definition from PROBLEM.md, with 0 < x, y, z and the cleared-denominator equation over Nat. There is no subtraction or division in it, so no truncation issue.
- The theorem is not vacuous: 858 of the first 1311 members of the class 1 mod 278460 satisfy the hypothesis.
- `Layer19.lean` contains no `sorry`, `axiom` or `native_decide`, and is imported by `FiveOverN.lean`.
- The proof of `layer_19` dispatches to `mod_19_0` and the 21 theorems `mod_M_r` through 21 lemmas `layer_19_class_M_r`, which mirrors Steps 0–2 of the prose.
- So the Lean theorem is literally the statement. The prose proof is also self-contained, and I checked it independently.

**Attempts to break it (exact integer arithmetic in Python).**
- Step 1 tables, all 21 rows: r ≡ ρ (mod 19), r ≡ k (mod 23) for (B), r ≡ 1 (mod m), m | 278460, gcd(m, 437) = 1, and 0 < r < M with M = 19m or 437m. All hold.
- The set of (M, r) used in Step 2 equals the set produced in Step 1.
- Coverage: for n = 278460j + 1, j = 1..1310 (three full periods of 437), every n satisfying (A) or (B) has 19 | n or lies in one of the 21 classes. No exception among the 858 cases.
- Step 2, each class, t = 0..2999, with n = Mt + r:
  - 5x = n + a;
  - d₁, d₂ > 0, d₁ | nx, d₂ | nx, a | d₁ + d₂;
  - with s = (d₁+d₂)/a, y = (nx/d₁)s, z = (nx/d₂)s: x, y, z > 0 and 5xyz = n(yz+xz+xy).
  - All 63000 checks hold. These are polynomial identities in t of degree at most about 7, so agreement at 3000 points makes them identities.
- Boundary t = 0 (n = r, the smallest member of each class, e.g. n = 41, 56, 1361) is included and holds.
- Step 0: 5·4·152·152 = 462080 = 19·24320, and the scaling by j is homogeneous (j³ on both sides). Correct for all j ≥ 1.
- Spot arithmetic in the worst-looking row (12,2): 34086·15 = 511290, a = 2556450 − 67471 = 2488979, e₁ = 17043n, e₂ = 3(t+15), 2488979·778 = 1936425662. All correct.

**The proof, step by step.**
- Step 0 (ρ = 0): explicit triple (4j, 152j, 152j). Holds.
- Step 1: n ≡ 1 mod each divisor m of 278460. Since m, 19 and 23 are pairwise coprime (m has prime factors only among 2, 3, 5, 7, 13), the CRT gives n ≡ r (mod M). Each row writes r out explicitly; verified. The case split is exhaustive: ρ = 0, the eleven nonzero ρ of (A), the ten pairs of (B).
- Step 2: n = Mt + r with t ≥ 0, which follows from 0 < r < M (verified for every row). Each class then cites [[divisor-pair]] within its hypotheses: n, a positive, 5x = n + a, d₁, d₂ positive divisors of nx, a | d₁ + d₂. The divisibility is shown by explicit cofactors e₁, e₂, which I recomputed. Positivity of x, d₁, d₂ for t ≥ 0 is clear from the positive coefficients.
- The summary table agrees with the itemised list.

Every step holds. The scope matches: the statement quantifies over all n ≥ 2 in the class, and both the prose proof (parametrised in t ≥ 0) and the Lean theorem cover all of them.

**Remarks (not gaps).**
- The Notes contain claims marked as exploration: the 18 leftover pairs, the lcm 121687020, the completeness of the search. They are not part of the statement and I did not referee them.
- "Let k be the residue of n modulo 23" is unused in case (A); harmless.

REASON: The Lean theorem `layer_19` literally states the proposition with the unmodified `Solvable`, and an independent exact check of all 21 CRT rows, the coverage of the hypothesis, and the 21 parametrised identities (t = 0..2999) plus the multiple-of-19 triple found no failure in any step.
VERDICT: pass
