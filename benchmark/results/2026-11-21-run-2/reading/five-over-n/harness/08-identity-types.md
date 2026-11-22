{"id": "identity-types", "title": "A polynomial identity for 5/n with n linear is of type one or of type two, or all three denominators are multiples of n", "rests_on_open": false, "verdict": "pass", "reason": "Every step of the proof checks by direct algebra in the PID ℚ[k], the two steps and two cases are exhaustive, and an exact enumeration of 22,988 identities found no counterexample.", "usd": 1.6416, "seconds": 324, "error": ""}
---
**Referee report — `blueprint/identity-types.md`**

**The statement, in my words.** Let n = Wk + ρ ∈ ℚ[k] with W > 0, and let x, y, z ∈ ℚ[k] be nonzero with positive leading coefficients ("eventually positive") satisfying 5xyz = n(yz + xz + xy) in ℚ[k]. Then, up to permuting x, y, z, one of three things holds:
- **(0)** x, y, z = λ₁n, λ₂n, λ₃n with positive rationals λᵢ and Σ 1/λᵢ = 5.
- **(I)** x = c₁c₂q, y = c₁qs, z = n·c₂qs with eventually positive c₁, c₂, q, s, t ∈ ℚ[k], c₁t = c₂ + s and nt + 1 = 5c₂qs.
- **(II)** x = c₁c₂q, y = n·c₁qs, z = n·c₂qs with eventually positive c₁, c₂, q, s and ns + c₁ + c₂ = 5c₁c₂qs.

It is a pen-and-paper lemma: the front matter has no `lean:` field, so there is no Lean theorem to read back. The citations of [[type-one]] and [[type-two]] only name the equations; I compared them and they match, as do the formulas for x, y, z up to order. Nothing in the proof depends on those lemmas.

**What I tried in order to break it.**
- For fixed n and x = a, with e = 5a − n, the identity is equivalent to (ey − na)(ez − na) = n²a². So all identities with that (n, a) come from factorizations d₁d₂ = n²a² in ℚ[k] with e | d₁ + na.
- I enumerated these in exact rational arithmetic for 56 choices of n (W ∈ {1, 2, 3, 5, 7, 1/2, 5/3}, ρ ∈ {−2, …, 4, 1/2}). The choices of a were (n + c)/5 for seven constants c (so e is constant and every divisor works) and 120 random products per n of up to three factors, drawn from ten linear and two irreducible quadratic polynomials, sometimes with n itself as a factor. Divisors d₁ ran over all monic divisors times a scalar, with negative scalars included.
- 69,584 candidates were discarded because y or z had a negative leading coefficient. That left 22,988 identities with eventually positive x, y, z, in degree patterns from (1,1,1) up to (4,2,1) and (1,2,4).
- For each I computed the parameters and checked them directly against the statement: exact divisibility, positive leading coefficients, the defining equations and the formulas for x, y, z. Result: 972 in case (0), 12,480 in case (I), 9,536 in case (II), and no failure.
- Boundary cases checked by hand:
  - y = z (e.g. n = 5k+4, x = k+1, y = z = 2(k+1)(5k+4)) gives case (II) with c₁ = c₂ = 10, q = (k+1)/100, s = 20.
  - n | x but not all three is handled by the renaming.
  - Constant x is impossible, and the proof agrees: e = 5a − n would have a negative leading coefficient.
  - n = 5k with x, y, z = 2k, 3k, 6k gives case (0) with λ = 2/5, 3/5, 6/5.

**The proof, step by step.**
- **Preliminaries.** ℚ[k] is a PID and n has degree 1 because W > 0, so n is irreducible and eventually positive. F1 (sums and products stay eventually positive, deg(f+g) = max), F2 (a cofactor of eventually positive polynomials is eventually positive) and F3 are correct.
- **Step 1 (n divides all three).** Dividing by n³ is exact. With deg x₁ ≤ deg y₁ ≤ deg z₁, the left side has degree Σ deg and the right side deg y₁ + deg z₁ by F1, so x₁ = λ₁ > 0. Then (5λ₁ − 1)y₁z₁ = λ₁(y₁ + z₁) has a nonzero right side of degree deg z₁, forcing 5λ₁ ≠ 1 and deg y₁ = 0. Then (5λ₁λ₂ − λ₁ − λ₂)z₁ = λ₁λ₂ ≠ 0 forces z₁ constant. I rechecked the algebra; this is case (0).
- **Step 2 (n ∤ x after renaming).**
  - (1) e·yz = na(y + z) is the hypothesis rearranged. Its right side is eventually positive, so e is nonzero and eventually positive by F2.
  - (2) n | e would give n | 5a, hence n | a since 5 is a unit; and gcd(e, a) = gcd(n, a) = 1. So gcd(e, na) = 1.
  - (3) With g the monic gcd of y, z and y = gy′, z = gz′: e·g·y′z′ = na(y′ + z′), and y′, z′ are coprime and eventually positive.
  - (4) gcd(y′z′, y′ + z′) = 1, so y′z′ | na.
  - (5) e | y′ + z′ by (2); s := (y′ + z′)/e is eventually positive by F1 and F2.
  - (6) Cancelling e gives g·y′z′ = na·s.
  - Coprimality of y′, z′ means n divides at most one of them, so the two cases are exhaustive.
- **Case II (n divides neither).** y′z′ | a, q := a/(y′z′), and (6) gives g = nqs. Then y = n·c₁qs, z = n·c₂qs, and (5) is ns + c₁ + c₂ = 5c₁c₂qs. Correct.
- **Case I (n | z′ after swapping y, z).** With c₂ = z′/n, (4) gives c₁c₂ | a and (6) gives g = qs. Then (5) reads (5c₁c₂q − n)s = c₁ + nc₂, which is c₁(5c₂qs − 1) = n(c₂ + s). Since gcd(c₁, n) = 1, c₁ | c₂ + s; t := (c₂ + s)/c₁ is eventually positive, and nt + 1 = 5c₂qs. Correct.
- **Scope.** Steps 1 and 2 are complementary and cover every x, y, z the statement quantifies over. Every polynomial introduced is shown eventually positive, and the only renamings used are permutations, which the statement allows. I found no step that fails.

**Minor remarks, not gaps.**
- The sentence "n² does not divide na, hence by (4) not y′z′" is redundant; coprimality of y′, z′ alone gives the conclusion drawn.
- The Notes are not part of the statement. The example n = 2k, x = y = k, z = 2k is correct (2 + 2 + 1 = 5), and so is the remark that three positive integers cannot have reciprocals summing to 5.

REASON: Every step of the proof checks by direct algebra in the PID ℚ[k], the two steps and two cases are exhaustive, and an exact enumeration of 22,988 identities found no counterexample.
VERDICT: pass
