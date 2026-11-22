{"id": "Statement 8", "title": "Residue 6 anchored at 23 with cofactor 1575", "rests_on_open": null, "verdict": "pass", "reason": "The class is correctly identified by CRT, the Ic parameters give an exact polynomial identity nk + 1 = 5XY with X + Y = 5k and all quantities positive for every q ≥ 0, and the Lean theorem `one_mod_1575_six_mod_23` states exactly the claim, non-vacuously, with standard axioms only.", "usd": 1.0988, "seconds": 82, "error": ""}
---
# Referee report: Statement 8 (`result.md`, line 348)

**The statement, in my words.** Every integer n ≥ 2 with n ≡ 1 (mod 1575) and n ≡ 6 (mod 23) has positive integers x, y, z with 5/n = 1/x + 1/y + 1/z. The statement adds that the two congruences are together the single class n ≡ 20476 (mod 36225). The title says this class "anchors the residue 6 at 23 with cofactor 1575" in the sense defined in Statement 7.

**Attempts to break it.**
- Arithmetic of the statement: 1575 = 3²·5²·7, gcd(1575, 23) = 1, 1575·23 = 36225, 20476 mod 1575 = 1, 20476 mod 23 = 6. Enumerating 0 ≤ n < 3·36225, the n meeting both congruences are exactly 20476, 56701, 92926, which is the class 20476 mod 36225.
- Boundary: the smallest member is 20476 (q = 0), so n ≥ 2 excludes nothing; n = 1 is not in the class.
- Family parameters: 1449 = 3²·7·23, 1 + 5·877² = 3845646 = 1449·2654, 5whX₀ − c = 25·877 − 1449 = 20476 and 5whc = 36225. So the Ic class of Statement 4 with (w, h, c, X₀) = (1, 5, 1449, 877) is the claimed class.
- Explicit instances with exact fractions:
  - q = 0: 5/20476 = 1/4385 + 1/61965 + 1/222546702636 holds.
  - q = 1: n = 56701, X = 2326, k = 18669, Y = 91019 holds.
- Exact integer check for q = 0..19999: X, Y, k > 0, X + Y = 5k, nk + 1 = 5XY, and 5xyz = n(yz + xz + xy) with (x, y, z) = (5X, 5Y, nXY). No failure.
- Polynomial identity by coefficients: (36225q + 20476)(7245q² + 8770q + 2654) + 1 and 5(1449q + 877)(36225q² + 42401q + 12393) both equal 262450125q³ + 466041870q² + 275715670q + 54343305. So the identity holds for all q, not only the enumerated ones.
- Anchoring claim of the title: M = 36225 = 23·1575, 23 ∤ 1575, c = 20476 ≡ 1 (mod 1575) and ≡ 6 (mod 23). This matches the definition in Statement 7.

**The proof, step by step.**
1. Reduction to n = 36225q + 20476 with q ≥ 0: this is the Chinese remainder theorem, checked above.
2. X = 1449q + 877 is a positive integer.
3. k = (1 + 5X²)/1449 = 7245q² + 8770q + 2654. Expanding, 5·1449²q² + 10·1449·877q + 5·877² + 1 divided by 1449 gives exactly these coefficients (the constant term uses 3845646 = 1449·2654).
4. Y = 5k − X = 36225q² + 42401q + 12393, since 5·2654 − 877 = 12393 and 5·8770 − 1449 = 42401. It is positive, with non-negative coefficients.
5. X + Y = 5k by definition of Y, and nk + 1 = 5XY by the coefficient check. Statement 2 (taken as given), with w = 1 and h = 5, gives 5/n = 1/(5X) + 1/(5Y) + 1/(nXY). All its hypotheses (positive integers, the two equations) are met.

Every step holds; I found no gap.

**The Lean theorems read back** (`lean/FiveOverN/Anchors.lean`, lines 21–29).
- `anchored_36225_20476 (n : Nat) (hn : 2 ≤ n) (h : n % 36225 = 20476) : Solvable n`
- `one_mod_1575_six_mod_23 (n : Nat) (hn : 2 ≤ n) (h1 : n % 1575 = 1) (h2 : n % 23 = 6) : Solvable n`

The second is literally Statement 8. `Solvable` is the unmodified definition from PROBLEM.md (x, y, z > 0 and 5xyz = n(yz + xz + xy)). The hypotheses are not vacuous: n = 20476 satisfies them. The witnesses passed to `typeI` are the polynomials of the paper proof. `Anchors.lean` is imported by `FiveOverN.lean`.

Beyond what I was allowed to assume, I fed `Solvable.lean`, `Families.lean` and these two theorems to `lean --stdin` (no files written). It exited with code 0, and `#print axioms` reported [propext, Classical.choice, Quot.sound] for both.

**Minor remarks (not gaps).**
- The parenthesis "these are lemmas, deliberately not named `mod_M_r`" is out of date. `Level25.lean` now restates the theorem as `mod_36225_20476`. This does not affect the mathematics.
- The sentence after ∎ about the class 5012281 mod L is correct. 5012281 ≡ 1 (mod 278460) and ≡ 6 (mod 23), and 63 divides 278460, so n ≡ 1 (mod 278460) with n ≡ 1 (mod 25) gives n ≡ 1 (mod 1575). No exception occurs among n < 25·L.

REASON: The class is correctly identified by CRT, the Ic parameters give an exact polynomial identity nk + 1 = 5XY with X + Y = 5k and all quantities positive for every q ≥ 0, and the Lean theorem `one_mod_1575_six_mod_23` states exactly the claim, non-vacuously, with standard axioms only.
VERDICT: pass
