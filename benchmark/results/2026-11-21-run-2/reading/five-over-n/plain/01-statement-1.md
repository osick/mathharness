{"id": "Statement 1", "title": "Type II identity for 5/n", "rests_on_open": null, "verdict": "pass", "reason": "The four-line fraction computation is correct and complete for all positive integers satisfying the two hypotheses, exact tests over 32 296 tuples plus 20 000 random large ones found no counterexample, and the Lean theorem `typeII` (which states only the consequence `Solvable n`) is non-vacuous and consistent with it.", "usd": 0.8122, "seconds": 51, "error": ""}
---
**Referee report — Statement 1 (Type II identity), `result.md` lines 103–110**

**The statement in my words.** For positive integers n, w, Y, Z, h, k with Y + Z = hk and n + k = 5wYZ, the rational identity 5/n = 1/(wYZ) + 1/(nwhY) + 1/(nwhZ) holds. In particular n is solvable with x = wYZ, y = nwhY, z = nwhZ.

**Attempts to refute.**
- Exhaustive exact check (Python `Fraction`) over w ≤ 8, Y, Z ≤ 30 and every factorisation Y + Z = hk, with n = 5wYZ − k: 32 296 parameter tuples, 8 120 distinct n, 0 failures. This tested both the rational identity and the cleared form 5xyz = n(yz + xz + xy).
- Random large parameters (w, h, k up to 10^6, 20 000 trials): 0 failures.
- Boundary cases:
  - (w,Y,Z,h,k) = (1,1,1,1,2) gives n = 3 and 5/3 = 1 + 1/3 + 1/3.
  - (1,1,1,2,1) gives n = 4 and 5/4 = 1 + 1/8 + 1/8.
  - (1,1,2,1,3) gives n = 7 and 5/7 = 1/2 + 1/7 + 1/14.
  - (1,2,2,4,1) gives n = 19 and 5/19 = 1/4 + 1/152 + 1/152.
- Vacuity: the hypotheses are satisfiable (smallest n reached is 3), so the statement is not empty.
- Positivity of n: in the whole box, n = 5wYZ − k was never ≤ 0. This is expected, since k ≤ Y + Z ≤ 2YZ < 5wYZ. The statement assumes n > 0 anyway.
- Repeated denominators (y = z when Y = Z) are harmless: neither the statement nor `Solvable` asks for distinct x, y, z.

**Lean read-back (`lean/FiveOverN/Families.lean`, lines 50–60).**
`theorem typeII (n w Y Z h k : Nat) (hn : 0 < n) (h1 : Y + Z = h * k) (h2 : n + k = 5 * w * Y * Z) : Solvable n`
- The hypotheses are weaker than on paper: only 0 < n is assumed. Positivity of w, Y, Z follows from h2 (n + k > 0 makes the product non-zero), then h and k from h1. The case k = 0 is impossible, so there is no degenerate natural-number case that is true in Lean but false on paper.
- The conclusion is weaker than the paper sentence. Lean asserts `Solvable n`, i.e. that some positive x, y, z with 5xyz = n(yz + xz + xy) exist. The explicit triple (wYZ, nwhY, nwhZ) appears only inside the proof term, not in the theorem statement.
- So Lean certifies "n is solvable under these two equations", not literally the displayed identity. This is a labelling imprecision only: the displayed identity has its own complete paper proof (below), and every later use of Statement 1 that I saw (Statement 4, the generated `mod_M_r`) needs only solvability.
- I did not rebuild the project; the build is taken as given, as permitted.

**The proof, step by step.**
1. 1/(nwhY) + 1/(nwhZ) = (Z + Y)/(nwhYZ). This is a common denominator; n, w, h, Y, Z are all positive, so no denominator is zero. Holds.
2. (Y + Z)/(nwhYZ) = hk/(nwhYZ) = k/(nwYZ). This uses Y + Z = hk and cancels h > 0. Holds.
3. 1/(wYZ) + k/(nwYZ) = (n + k)/(nwYZ). Holds.
4. (n + k)/(nwYZ) = 5wYZ/(nwYZ) = 5/n. This uses n + k = 5wYZ and cancels wYZ > 0. Holds.

Independent check of the cleared form, with x = wYZ, y = nwhY, z = nwhZ:
- n(yz + xz + xy) = n·(n²w²h²YZ + nw²hYZ(Y + Z)) = n²w²hYZ·(nh + hk) = n²w²h²YZ·(n + k) = 5n²w³h²Y²Z².
- 5xyz = 5·wYZ·n²w²h²YZ = 5n²w³h²Y²Z².
- The two sides agree, which is exactly the goal Lean closes with `grind`.

**Scope.** The statement quantifies over all positive integers satisfying the two equations, and the proof uses nothing else: no primality, no coprimality, no size condition. It cites no other statement. Every step is an elementary manipulation of fractions that I could justify in one line, and none fails.

**Minor remarks (not gaps).**
- The header "Lean: `FiveOverN.typeII`" slightly overstates what Lean says, since the Lean conclusion is existential. A more exact wording would be "Lean: `typeII` proves the consequence `Solvable n`".
- The assumption that k is positive is redundant, since it follows from Y + Z = hk with Y, Z ≥ 1. The same goes for w, Y, Z, h given n > 0, as the Lean version shows.

REASON: The four-line fraction computation is correct and complete for all positive integers satisfying the two hypotheses, exact tests over 32 296 tuples plus 20 000 random large ones found no counterexample, and the Lean theorem `typeII` (which states only the consequence `Solvable n`) is non-vacuous and consistent with it.
VERDICT: pass
