{"id": "type-one", "title": "Solutions of type one", "rests_on_open": false, "verdict": "pass", "reason": "The Lean theorem states exactly the blueprint statement, the written proof is a correct in-hypothesis application of the cited divisor identity (all three hypotheses verified by hand), and exhaustive and random exact checks, including the n = 1 and t = 0 boundaries, found no counterexample.", "usd": 0.9179, "seconds": 95, "error": ""}
---
Checks are finished; here is the referee report.

**Statement (my words).** Let n, c₁, c₂, q, s ≥ 1 and t ≥ 0 be integers with c₁t = c₂ + s and nt + 1 = 5c₂qs. Then there are positive integers x, y, z with 5xyz = n(yz + xz + xy), i.e. 5/n = 1/x + 1/y + 1/z.

**Lean read-back.** `FiveOverN.solvable_type_one` in `lean/FiveOverN/Basic.lean:30` takes `n c₁ c₂ q t s : Nat` with `0 < n`, `0 < c₁`, `0 < c₂`, `0 < q`, `0 < s`, `c₁ * t = c₂ + s` and `n * t + 1 = 5 * c₂ * q * s`, and concludes `Solvable n`.
- This is the blueprint statement literally: same variables, same positivity, t unrestricted in Nat, no truncated subtraction, and `5 * c₂ * q * s` parses as 5c₂qs.
- `Solvable` is the definition in `Solvable.lean`, which agrees with `[[solvable]]`.
- It is not vacuous: for example (n, c₁, c₂, q, t, s) = (26, 1, 1, 7, 4, 3) satisfies both hypotheses and gives 5/26 = 1/7 + 1/546 + 1/21.
- The proof term feeds `solvable_of_divisors` exactly the a, d₁, e₁, d₂, e₂ of the written proof, with three `grind` calls; there is no `sorry` in the file.
- I did not run `lake build`; the build and axiom check are taken as given, as permitted.

**Attempts to break it.**
1. Exhaustive search: c₁, c₂, q in 1..13, s in 1..39, with t and n forced by the two equations. This gave 2858 admissible tuples and 779 distinct n. In every one the divisor-identity hypotheses hold and x = c₁c₂q, y = snc₂q, z = sc₁q satisfy both the cleared equation and the exact rational equation; 0 failures.
2. Boundary n = 1, the one positive integer that is certainly not solvable (1/x + 1/y + 1/z ≤ 3 < 5). The search never produces it; the smallest n is 2. By hand: n = 1 gives t = 5c₂qs − 1 ≥ 5c₂s − 1, while c₁t = c₂ + s gives t ≤ c₂ + s. So 5c₂s − c₂ − s ≤ 1, i.e. (5c₂ − 1)(5s − 1) ≤ 6, impossible since the left side is at least 16. The hypotheses are therefore unsatisfiable at n = 1 and the lemma does not overclaim.
3. Boundary t = 0, which the statement allows: c₁·0 = c₂ + s ≥ 2 is impossible, so the case is empty and harmless. Also 0·n + 1 = 5c₂qs is impossible on its own.
4. Large random instances: 4000 tuples with c₂, q ≤ 300, t a random divisor of 5c₂²q + 1 and c₁ up to 10⁶, all verified in exact arithmetic.
5. Degenerate shapes (c₁ = 1, s = 1, coinciding denominators) fall inside the search; distinctness of x, y, z is not required by `[[solvable]]`.

**The proof, step by step.**
- Choice: a = c₁c₂q, same s, d₁ = c₁, e₁ = nc₂q, d₂ = c₂n, e₂ = c₁q.
- Positivity: a, s, e₁, e₂ are products of positive integers; e₁ needs n ≥ 1, which is assumed. d₁, d₂ and n are non-negative as `[[divisor-identity]]` requires. Holds.
- d₁e₁ = c₁·nc₂q = na and d₂e₂ = c₂n·c₁q = na. Holds.
- d₁ + d₂ + ns = c₁ + n(c₂ + s) = c₁ + nc₁t = c₁(nt + 1) = c₁·5c₂qs = 5as. The second equality uses the first hypothesis, the fourth uses the second. Holds.
- So `[[divisor-identity]]` applies within its hypotheses and gives solvability with x = a, y = se₁, z = se₂.

Independent check without the cited lemma: 5xyz − n(yz + xz + xy) = s·n·c₁c₂q²·(5c₁c₂qs − sn − c₁ − nc₂), and 5c₁c₂qs = c₁(nt + 1) = n(c₂ + s) + c₁, so the bracket is zero.

Every step holds, and the proof covers all the objects the statement quantifies over.

**Notes section (not part of the statement, checked anyway).**
- The displayed solution matches the one above.
- With e = 5a − n: et = 5c₂q(c₂ + s) − (5c₂qs − 1) = 5c₂²q + 1. Correct.
- The class claim n ≡ −u (mod 5c₂q) for u dividing 5c₂²q + 1 is correct for n ≥ 1. Write n = 5c₁c₂q − u, t = (5c₂²q + 1)/u, s = c₁t − c₂; then nt + 1 = 5c₂qs, and n > 0 forces c₁t > c₂, so s ≥ 1. The random test confirmed et = 5c₂²q + 1 and n ≡ −e on all 4000 instances.
- Minor remark: "exactly one denominator is divisible by n in general" is informal and unproved, but nothing rests on it.

REASON: The Lean theorem states exactly the blueprint statement, the written proof is a correct in-hypothesis application of the cited divisor identity (all three hypotheses verified by hand), and exhaustive and random exact checks, including the n = 1 and t = 0 boundaries, found no counterexample.
VERDICT: pass
