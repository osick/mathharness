{"id": "divisor-identity", "title": "The divisor identity", "rests_on_open": false, "verdict": "pass", "reason": "The conclusion follows from the three hypotheses by an explicit polynomial identity checked by hand and at 200000 random points, the written proof has no missing step, the Lean theorem states the same hypotheses and conclusion, and 9134 enumerated instances plus the n = 0, n = 1 and n ≥ 5a boundary cases gave no counterexample.", "usd": 0.9469, "seconds": 105, "error": ""}
---
**Referee report: `blueprint/divisor-identity.md` ("The divisor identity")**

**The statement, in my words.** Take naturals n, d₁, d₂ ≥ 0 and a, s, e₁, e₂ ≥ 1 with d₁e₁ = na, d₂e₂ = na and d₁ + d₂ + ns = 5as. Then x = a, y = se₁, z = se₂ are positive and satisfy 5xyz = n(yz + xz + xy). That is exactly "n is solvable" as defined in `[[solvable]]` and `lean/FiveOverN/Solvable.lean`.

**Lean read-back** (`FiveOverN.solvable_of_divisors`, `lean/FiveOverN/Basic.lean:22`).
- It takes `n a s d₁ e₁ d₂ e₂ : Nat` with `0 < a`, `0 < s`, `0 < e₁`, `0 < e₂`, `d₁ * e₁ = n * a`, `d₂ * e₂ = n * a`, `d₁ + d₂ + n * s = 5 * a * s`, and concludes `Solvable n`.
- The hypotheses match the blueprint one for one. There is no subtraction, so no truncation trap.
- The Lean conclusion is only the existential `Solvable n`. The explicit witness (a, s·e₁, s·e₂) appears in the proof term but not in the theorem's type, so the "with x = a, …" clause rests on the written proof, which I checked on its own.
- `Basic.lean` and `Solvable.lean` contain no `sorry`, axioms, notation or attributes.
- I could not re-run Lean here (the command was not permitted), so the build is taken as given, as allowed.

**Attempts to refute.**
- Exhaustive enumeration: n in 0..60, a in 1..30, s in 1..12, every divisor pair (d₁,e₁), (d₂,e₂) of na, with d = 0 allowed when na = 0. This gave 9134 instances of the hypotheses and 0 failures. Each was tested both as 5xyz = n(yz+xz+xy) with x, y, z > 0 and, in exact rationals, as 5/n = 1/x + 1/y + 1/z.
- Not vacuous: for example n = 2, a = 1, s = 1, d₁ = 1, e₁ = 2, d₂ = 2, e₂ = 1 gives (x,y,z) = (1,2,1), and 1 + 1/2 + 1 = 5/2.
- n = 0 (allowed by "non-negative"): e_i > 0 forces d₁ = d₂ = 0, and then the third hypothesis reads 0 = 5as > 0. The hypotheses are unsatisfiable, consistent with 0 not being solvable.
- n = 1 (not solvable, since 1/x + 1/y + 1/z ≤ 3 < 5): this is where a false statement would show. Here d₁, d₂ divide a, so d₁ + d₂ ≤ 2a < 5a − 1 ≤ (5a − 1)s, and no instance exists. The enumeration agrees: n = 1 is the only n in 1..60 never hit.
- n ≥ 5a: the third hypothesis would force d₁ = d₂ = 0 and n = 5a, contradicting d₁e₁ = na > 0. No instance, as it must be, since 5/n ≤ 1/a.
- d_i = 0 with n ≥ 1 is impossible because d_ie_i = na > 0. No instance with a zero d occurred, so the "non-negative" wording adds nothing harmful.
- Polynomial certificate: with L = 5as²e₁e₂ and R = n(s²e₁e₂ + ase₂ + ase₁), 
  L − R = se₁e₂(5as − ns − d₁ − d₂) + se₂(d₁e₁ − na) + se₁(d₂e₂ − na). 
  I expanded this by hand and checked it at 200000 random integer points in [−50, 50]⁷. So the conclusion is an ideal-membership consequence of the three hypotheses; no cancellation or division is used.

**The proof, step by step.**
1. Positivity: x = a > 0, and y = se₁, z = se₂ are products of positive integers. Holds.
2. Target: 5xyz = 5as²e₁e₂, and yz = s²e₁e₂, xz = ase₂, xy = ase₁. The displayed target equation is the definition with these values substituted. Holds.
3. Multiplying d₁e₁ = na by e₂ gives nae₂ = d₁e₁e₂; multiplying d₂e₂ = na by e₁ gives nae₁ = d₂e₂e₁. Holds.
4. RHS = s(ns·e₁e₂ + nae₂ + nae₁): factor s out of each of the three terms. Holds.
5. Substituting step 3 and factoring e₁e₂ gives s·e₁e₂(ns + d₁ + d₂). Holds.
6. The third hypothesis gives ns + d₁ + d₂ = 5as, so RHS = 5as²e₁e₂ = LHS. Holds.

Every step is a one-line identity in the naturals; nothing is left to "clearly" or "similarly". The proof covers all objects the statement quantifies over, including the degenerate n = 0 and d_i = 0, where it is vacuously correct. It also delivers the explicit witness, which is slightly more than the Lean theorem asserts.

**Remarks that do not affect the verdict.**
- The Notes formula 5/n = 1/a + d₁/(sna) + d₂/(sna) needs n ≥ 1; that is automatic under the hypotheses.
- "Every identity in this project is an instance of this one" is a claim about the rest of the project, outside this statement, and I did not check it.
- "Non-negative" for d₁, d₂ could read "positive" at no loss.

REASON: The conclusion follows from the three hypotheses by an explicit polynomial identity checked by hand and at 200000 random points, the written proof has no missing step, the Lean theorem states the same hypotheses and conclusion, and 9134 enumerated instances plus the n = 0, n = 1 and n ≥ 5a boundary cases gave no counterexample.
VERDICT: pass
