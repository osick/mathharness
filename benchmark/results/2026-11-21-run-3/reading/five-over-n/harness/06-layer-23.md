{"id": "layer-23", "title": "The class 1 modulo 2730, outside 1, 4, 6 and 12 modulo 23", "rests_on_open": false, "verdict": "pass", "reason": "Every step holds — the residue reduction is exhaustive (0 of 54 uncovered over three full periods), all eighteen parametric triples and the 23-multiple triple satisfy the equation exactly, and the Lean theorem `layer_23` states precisely the proposition.", "usd": 0.8996, "seconds": 52, "error": ""}
---
**Referee report: `blueprint/layer-23.md`**

**The statement, in my words.** Every integer n ≥ 2 with n ≡ 1 (mod 2730) whose residue mod 23 is not 1, 4, 6 or 12 admits positive integers x, y, z with 5xyz = n(yz + xz + xy). The smallest such n is 2731, so the statement is not vacuous: 2731 ≡ 17 (mod 23) and 2731 ≡ 86 (mod 115).

**Attempts to break it (exact integer arithmetic).**
- Step 0: 5·5·58·6670 = 23·(58·6670 + 5·6670 + 5·58) = 9671500 holds, and scaling by j is homogeneous (degree 3 on both sides).
- Step 2: for each of the eighteen classes (M, r) I evaluated the triple (x, y, z) from the final table at n = Mt + r for t = 0,…,299. In all 5400 cases 5x = n + a, x, y, z > 0 and 5xyz = n(yz + xz + xy) hold exactly, with no failure at the boundary t = 0 (n = r).
- Step 1 (coverage): I enumerated every n ≡ 1 (mod 2730) with 2731 ≤ n < 3·62790, which is three full periods of 2730·23. Of these, 54 have residue mod 23 outside {0, 1, 4, 6, 12}, and every one lies in one of the eighteen classes; 0 are uncovered.
- The residues r mod 23 of the eighteen classes are exactly {2,3,5,7,8,9,10,11,13,…,22}, one per class, as the table claims.
- Scope: n = 1 satisfies n ≡ 1 (mod 2730) but is excluded both by n ≥ 2 and by residue 1 mod 23, so there is no edge problem.

**The proof, step by step.**
- *Residue list.* 23 − 4 = 19 residues, listed correctly.
- *Step 0.* n = 23j with j ≥ 1, triple (5j, 58j, 6670j). Correct.
- *Step 1.* Each m ∈ {5, 15, 30, 105, 390} divides 2730 and is coprime to 23. Each table row shows r ≡ k (mod 23) and r ≡ 1 (mod m) by explicit decomposition; I rechecked all eighteen rows through the enumeration above. The conclusion n ≡ r (mod 23m) follows from coprimality. Correct.
- *Step 2.* Writing n = Mt + r with t ≥ 0 is justified, since 0 < r < M. Each class names a, x, d₁, d₂ and invokes [[divisor-pair]], whose hypotheses are met: n, a positive, 5x = n + a, d₁ and d₂ positive divisors of nx, a | d₁ + d₂. I read the divisibility claims and expansions for all eighteen classes; the stated factorizations are right (e.g. 2646 = 294·9 = 14·189 = 9·294 = 54·49 = 189·14 = 49·54, 15871 = 59·269, 116 = 29·4). Independently of the lemma, the resulting triples satisfy the defining equation, as computed above.
- The three steps together cover all nineteen residues, so the proof proves the statement as written, for all n it quantifies over.

**Lean read-back.**
- `layer_23 (n) (hn : 2 ≤ n) (h2730 : n % 2730 = 1) (h1 : n % 23 ≠ 1) (h4 : … ≠ 4) (h6 : … ≠ 6) (h12 : … ≠ 12) : Solvable n` is literally the statement. `Solvable` is the given definition with positivity of x, y, z, so it is not vacuous.
- `mod_23_0` and the eighteen `mod_M_r` theorems have exactly the form `(n) (hn : 2 ≤ n) (h : n % M = r) : Solvable n`, with the M, r of the table. The witnesses I read (classes 8581 mod 8970, 601 mod 690, 481 mod 690, 91 mod 115, and 23 | n) match the blueprint's triples.
- `Layer23.lean` is imported by `FiveOverN.lean`; a text search finds no `sorry`, `axiom` or `native_decide` in the project.

**Remarks that do not affect the verdict.**
- The Notes material (origin of the identities, the Stewart comparison, the search finding nothing for residues 4, 6, 12, the Schinzel remark) is commentary and is not used in the proof; I did not referee it.
- The front matter says "twenty Lean theorems" and the Notes say "nineteen Lean theorems `mod_M_r`"; both are consistent (19 class theorems plus `layer_23`).

REASON: Every step holds — the residue reduction is exhaustive (0 of 54 uncovered over three full periods), all eighteen parametric triples and the 23-multiple triple satisfy the equation exactly, and the Lean theorem `layer_23` states precisely the proposition.
VERDICT: pass
