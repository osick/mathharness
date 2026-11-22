{"id": "Statement 1", "title": "Identity (A) gives a three-unit-fraction decomposition of 5/n", "rests_on_open": null, "verdict": "pass", "reason": "The one-line proof is a correct common-denominator computation using only the stated positivity and the hypothesis 5efwt = nt + e + f, the Lean theorem `solvable_A` states the same thing non-vacuously, and exhaustive and random exact checks found no counterexample.", "usd": 0.8038, "seconds": 60, "error": ""}
---
# Referee report — Statement 1, Identity (A) (`result.md`, line 78)

## The statement in my words

For all positive integers n, e, f, w, t satisfying 5efwt = nt + e + f, the three positive integers x = efw, y = nfwt, z = newt satisfy 5/n = 1/x + 1/y + 1/z. So n is solvable in the sense of PROBLEM.md, which does not require x, y, z to be distinct.

## Attempts to refute

- **Exhaustive small cases.** For all (e, f, w, t) in [1,14]⁴ with n = (5efwt − e − f)/t a positive integer, I checked both the fraction identity (exact rationals) and the cleared form 5xyz = n(yz + xz + xy). That is 8890 cases with 0 failures.
- **Large random cases.** With e, f up to 10⁹, w up to 10⁶ and assorted t, 7529 admissible tuples all satisfied the identity exactly.
- **Boundary of the hypothesis.** The minimum of 5efwt − e − f over positive letters is 3, at e = f = w = t = 1. That gives n = 3 and 5/3 = 1/1 + 1/3 + 1/3, which is correct, so the statement is not vacuous.
- **n = 1 and n = 2.** The hypothesis has no solution there: 5efwt ≥ 5·max(e, f, t), while nt + e + f ≤ 4·max(e, f, t) for n ≤ 2. A search with letters up to 30 confirmed this. The statement is vacuously true for these n, so it does not wrongly claim that n = 1 is solvable.
- **Degenerate denominators.** All five letters are assumed positive, so efw, nfwt, newt and n are all at least 1; no division by zero and no non-positive unit fraction arises.
- **Coincident fractions.** When e = f we get y = z, as in the n = 3 example. This is allowed by the problem's definition.
- **Cleared form as a polynomial identity.** 5xyz − n(yz + xz + xy) = n²·e·f·w²·t·(5efwt − nt − e − f) held at 100 000 random integer points with no constraint imposed. I also expanded it by hand: yz + xz + xy = n·e·f·w²·t·(nt + e + f) and 5xyz = 5n²e²f²w³t².

I could not break it.

## The proof, step by step

The proof is one line: "With the common denominator nefwt the right side is (nt + e + f)/(nefwt) = 5efwt/(nefwt) = 5/n."

1. **Common denominator.** 1/(efw) = nt/(nefwt), 1/(nfwt) = e/(nefwt) and 1/(newt) = f/(nefwt). Each holds because the product of the denominator with the stated numerator is nefwt. The sum is (nt + e + f)/(nefwt). This holds.
2. **Substituting the hypothesis.** nt + e + f = 5efwt, so the sum equals 5efwt/(nefwt). This holds.
3. **Cancellation.** efwt > 0 because all letters are positive, so 5efwt/(nefwt) = 5/n. This holds.

Every step is justified in one line, and no step uses anything beyond the stated hypotheses. The proof covers every tuple the statement quantifies over. The conclusion is the displayed identity as written, and positivity of the three denominators is immediate from positivity of the letters.

## The Lean theorem cited

`solvable_A` in `lean/FiveOverN/Basic.lean`, line 15, reads:

`(n e f w t : Nat) (hn : 0 < n) (he : 0 < e) (hf : 0 < f) (hw : 0 < w) (ht : 0 < t) (h : 5 * e * f * w * t = n * t + e + f) : Solvable n`

- **Hypotheses.** They are exactly those of Statement 1: five positive naturals and the same equation. No truncated subtraction or division occurs, so the `Nat` reading matches the integer reading.
- **Witnesses.** They are `e * f * w`, `n * f * w * t`, `n * e * w * t`, the same triple as in the statement.
- **Conclusion.** `Solvable n` is the cleared-denominator form 5xyz = n(yz + xz + xy) with x, y, z > 0. For positive x, y, z, n this is equivalent to 5/n = 1/x + 1/y + 1/z (multiply by nxyz).
- **Vacuity.** It is not vacuous: n = 3, e = f = w = t = 1 satisfies the hypotheses.

The Lean theorem therefore asserts the same thing as the sentence beside it. I took it as given that the project builds and did not rebuild it; the paper proof stands on its own in any case.

## Remarks (not gaps)

- The statement is an implication for given letters. It says nothing about which n admit such letters; that is the business of Statements 3 and 4, and I did not referee it.
- The section title says "proved" and the body delivers exactly the displayed identity. There is no scope mismatch.

REASON: The one-line proof is a correct common-denominator computation using only the stated positivity and the hypothesis 5efwt = nt + e + f, the Lean theorem `solvable_A` states the same thing non-vacuously, and exhaustive and random exact checks found no counterexample.
VERDICT: pass
