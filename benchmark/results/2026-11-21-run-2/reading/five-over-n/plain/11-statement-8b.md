{"id": "Statement 8b", "title": "Residue 4 anchored at 23 with cofactor 18270", "rests_on_open": null, "verdict": "pass", "reason": "The two congruences are exactly the class 164431 mod 420210, the explicit X, k, Y satisfy X+Y=58k and nk+1=5XY identically in q with all quantities positive (so Statement 2 applies), and the Lean theorem `one_mod_18270_four_mod_23` literally asserts the statement.", "usd": 1.3398, "seconds": 98, "error": ""}
---
**Referee report: Statement 8b (`result.md`, line 363)**

**The statement, in my words.** Every integer n ≥ 2 with n ≡ 1 (mod 18270) and n ≡ 4 (mod 23) has positive integers x, y, z with 5/n = 1/x + 1/y + 1/z. The title adds that the class 164431 mod 420210 is a class of Statement 4 that is "anchored at 23 with cofactor 18270" in the sense of Statement 7.

**Attempts to break it (all exact integer or rational arithmetic).**
- Factorisations: 18270 = 2·3²·5·7·29, 420210 = 23·18270, gcd(18270, 23) = 1, 1449 = 3²·7·23.
- The two congruences against the single class: 164431 = 9·18270 + 1 and 164431 = 23·7149 + 4. Enumerating 0 ≤ n < 5·420210, the two descriptions give the same set {164431, 584641, 1004851, 1425061, 1845271}. So the proof's substitution n = 420210q + 164431, q ≥ 0, reaches every n the statement quantifies over.
- Boundary: the smallest member is n = 164431 (q = 0); n = 1 is not in the class, so "n ≥ 2" excludes nothing. For q = 0 the triple is (33176, 3764780, 6105079672120) and 5/164431 equals the sum of the three reciprocals exactly.
- 1 + 5·572² = 1635921 = 1449·1129, as claimed.
- The two identities as polynomials in q, coefficient by coefficient:
  - X + Y = 420210q² + 331760q + 65482 = 58k.
  - nk + 1 = 3044421450q³ + 3594903795q² + 1414962410q + 185642600 = 5XY.
- For q = 0..1999 and 2000 random q up to 10³⁰: x = 58X, y = 58Y, z = nXY are positive, 5/n = 1/x + 1/y + 1/z holds as fractions, and so does the Lean form 5xyz = n(yz + xz + xy).
- No counterexample found.

**The proof, step by step.**
1. *Reduction to one class.* Holds by the Chinese remainder theorem, since gcd(18270, 23) = 1; checked above.
2. *Instance of family Ic (Statement 4, taken as given).* With w = 1, h = 58, c = 1449, X₀ = 572 the hypothesis c | 1 + 5wX₀² holds. The class is 5whX₀ − c = 164431 and the modulus is 5whc = 420210, both matching. With X = 1449q + 572:
   - n = 290X − 1449 = 420210q + 164431;
   - k = (1 + 5X²)/1449 = 7245q² + 5720q + 1129;
   - Y = 58k − X = 420210q² + 330311q + 64910.
   
   These agree with the write-up.
3. *Application of Statement 2 (taken as given).* It needs positive integers n, w, X, Y, h, k with X + Y = hk and nk + 1 = 5wXY. All six are positive for q ≥ 0 (non-negative coefficients, positive constant terms; w = 1, h = 58), and both equations are the identities verified above. The write-up asserts them without the expansion; that is a few lines of arithmetic, not a gap.
4. *Title claim.* 420210 = 23·18270 with 23 ∤ 18270, 164431 ≡ 1 (mod 18270) and ≡ 4 (mod 23), and the class comes from Statement 4 by step 2. This matches the definition in Statement 7.

**The Lean theorems, read back** (`lean/FiveOverN/Anchors.lean`, lines 35–43).
- `anchored_420210_164431 (n : Nat) (hn : 2 ≤ n) (h : n % 420210 = 164431) : Solvable n`
- `one_mod_18270_four_mod_23 (n : Nat) (hn : 2 ≤ n) (h1 : n % 18270 = 1) (h2 : n % 23 = 4) : Solvable n`
- The second is literally the statement. It is not vacuous: n = 164431 satisfies the hypotheses. There is no natural-number subtraction or division in the statement.
- `Solvable` is the definition given with the problem: positive x, y, z with 5xyz = n(yz + xz + xy), which for n > 0 is 5/n = 1/x + 1/y + 1/z.
- The proof term applies `typeI` to exactly the polynomials of the write-up. `typeI` literally says: 0 < n, X + Y = h·k, n·k + 1 = 5·w·X·Y imply `Solvable n`.
- A search of `lean/` finds no other `def`, no `notation`/`macro`/`syntax`/`instance`/`axiom`, and no `sorry` or `native_decide`. `Anchors.lean` is imported by `FiveOverN.lean`.
- I did not rebuild the project (no file writes allowed); the build is taken as given, as the brief permits. The paper argument above stands without Lean in any case.

**Remarks that do not affect the verdict.**
- The sentence after the proof (the class 5569201 mod L is covered in its part n ≡ 1 mod 29) is outside the statement. Its arithmetic is consistent: 5569201 = 20·278460 + 1, 5569201 ≡ 4 (mod 23), and 2·3²·5·7 divides 278460.
- The proof says "Family Ic" without repeating "of Statement 4"; the reference is clear from Statement 8.

Every step holds; I could not break the statement.

REASON: The two congruences are exactly the class 164431 mod 420210, the explicit X, k, Y satisfy X+Y=58k and nk+1=5XY identically in q with all quantities positive (so Statement 2 applies), and the Lean theorem `one_mod_18270_four_mod_23` literally asserts the statement.
VERDICT: pass
