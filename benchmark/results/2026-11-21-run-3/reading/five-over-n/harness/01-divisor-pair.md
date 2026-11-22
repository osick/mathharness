{"id": "divisor-pair", "title": "The divisor-pair lemma", "rests_on_open": false, "verdict": "pass", "reason": "Every step of the short algebraic proof holds, the Lean theorem states the same hypotheses in witness form and is non-vacuous, and an exhaustive check of 12240 instances found no counterexample.", "usd": 0.4362, "seconds": 27, "error": ""}
---
**Referee report: `blueprint/divisor-pair.md` (the divisor-pair lemma)**

**The statement, in my words.** Let n, a be positive integers and x an integer with 5x = n + a. Let d₁, d₂ be positive divisors of nx with a | d₁ + d₂. Put s = (d₁+d₂)/a, y = (nx/d₁)·s, z = (nx/d₂)·s. Then x, y, z are positive integers and 5xyz = n(yz + xz + xy), so n is solvable in the sense of `[[solvable]]` (which matches `Solvable` in `lean/FiveOverN/Solvable.lean`).

**Attempts to refute.**
- Exhaustive check: for all 1 ≤ n, a < 60 with 5 | n + a, and all ordered pairs (d₁, d₂) of divisors of nx with a | d₁ + d₂, I computed x, y, z as defined and tested positivity and the equation exactly. All 12240 instances hold, with no failure.
- Boundary cases, all covered by that enumeration or by inspection:
  - d₁ = d₂ is allowed and gives y = z; the definition permits non-distinct values.
  - n = 1 (a = 4, x = 1, d₁ = d₂ = 1 fails a | 2, so the hypothesis is simply unsatisfiable there; no contradiction). The lemma claims nothing when no divisor pair exists.
  - x "an integer" rather than positive: positivity is forced by 5x = n + a > 0, as the proof says.
  - a > d₁ + d₂ cannot occur with a | d₁ + d₂, since d₁ + d₂ > 0; so s ≥ 1.
- The lemma does not require 5 | n + a as a separate hypothesis; it is carried by the existence of x.

**Lean read-back.** `FiveOverN.solvable_of_divisor_pair (n a x d₁ d₂ e₁ e₂ s : Nat)` assumes 0 < n, 0 < a, 0 < d₁, 0 < d₂, 5x = n + a, nx = d₁e₁, nx = d₂e₂, d₁ + d₂ = a·s, and concludes `Solvable n`.
- The hypotheses are exactly the witness form of the three divisibilities, as the statement's parenthetical says. It is not vacuous (e.g. n = 2, a = 3, x = 1, d₁ = 1, d₂ = 2, e₁ = 2, e₂ = 1, s = 1).
- Working in `Nat` loses nothing: x is forced positive, and there is no truncated subtraction or division in the statement.
- The Lean conclusion is only `Solvable n`; it does not literally assert that the specific y, z of the statement work (though its proof term uses x, e₁s, e₂s). The statement's stronger explicit claim therefore rests on the written proof, which I checked independently below.

**The proof, step by step.**
1. x > 0 and nx > 0: from 5x = n + a > 0. Holds.
2. e₁ = nx/d₁ and e₂ = nx/d₂ are positive integers with nx = d₁e₁ = d₂e₂: positive divisors of a positive integer. Holds.
3. s is a positive integer with d₁ + d₂ = as: holds. Hence y = e₁s, z = e₂s are positive integers, and they agree with the y, z of the statement.
4. yz + xz + xy = e₁e₂s² + xs(e₁ + e₂): direct expansion. Holds.
5. Multiplying by n: n e₁e₂s² + s(nx·e₁ + nx·e₂). Holds.
6. Substituting nx = d₂e₂ in the first product and nx = d₁e₁ in the second: d₂e₂e₁ + d₁e₁e₂ = (d₁ + d₂)e₁e₂ = a s e₁e₂. Holds.
7. Sum: n e₁e₂s² + a e₁e₂s² = (n + a)e₁e₂s² = 5x·e₁e₂s² = 5x(e₁s)(e₂s) = 5xyz. Holds.
8. This is the defining equation of `[[solvable]]` with positive x, y, z; n is positive by hypothesis, as that definition requires. Holds.

Every step is a one-line identity and I could justify each one myself. The proof covers all objects quantified over, with no case omitted.

**Minor remarks (not gaps).**
- The Notes claim that every solution arises this way is explicitly marked "not proved here, and not used"; it is outside the statement and I did not referee it.
- The Notes' fraction identity a/(nx) = d₁/(nx·s) + d₂/(nx·s) is consistent with the proof.

REASON: Every step of the short algebraic proof holds, the Lean theorem states the same hypotheses in witness form and is non-vacuous, and an exhaustive check of 12240 instances found no counterexample.
VERDICT: pass
