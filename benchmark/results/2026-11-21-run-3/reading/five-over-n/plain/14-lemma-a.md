{"id": "Lemma A", "title": "Rational function integer on infinite set is polynomial", "rests_on_open": null, "verdict": "pass", "reason": "The division-with-remainder argument is complete — the proper fraction part times D is an integer tending to 0 along the infinite integer set T, so it vanishes at infinitely many points and P = 0; no counterexample found in edge cases or random search.", "usd": 0.4968, "seconds": 50, "error": ""}
---
# Referee report: Lemma A (`result.md`, line 368)

**The statement, in my words.** Let `F` be a rational function over ℚ and `T` an infinite set of integers. If `F(t)` is defined and is an integer at every `t ∈ T`, then `F ∈ ℚ[t]`. The conclusion is a polynomial with rational coefficients, not integer ones; `t(t+1)/2` shows that is the most one can ask.

**Attempts to break it.**
- *Hypothesis "T ⊂ ℤ" is needed and is present.* With `T = {1/k}`, `F = 1/t` would be a counterexample, but the statement excludes it.
- *Hypothesis "T infinite" is needed and is present.* `F = (t²+1)/(t+1) = t − 1 + 2/(t+1)` is an integer exactly at `t ∈ {0, 1, −2, −3}`, a finite set.
- *Boundary cases.* If `F = 0` or the denominator is constant, then `deg P < deg Q = 0` forces `P = 0`, and the conclusion is immediate. `T` may be unbounded in either direction or both; the proof uses only `|t| → ∞`.
- *Random search.* I sampled about 3000 quotients `A/B` with coefficients in `[−4, 4]`, `deg A ≤ 3`, `1 ≤ deg B ≤ 3`, and listed the integer points in `[−2000, 2000]`. No quotient with more than 40 integer points failed exact division over ℚ. Among the rest, the largest integer point found was `|t| = 308`. This is consistent with the lemma and proves nothing beyond the sample.

**The proof, step by step.**
1. *`F = S + P/Q` with `deg P < deg Q`.* This is Euclidean division in `ℚ[t]` applied to any representation `F = A/Q`, `Q ≠ 0`. Holds.
2. *There is an integer `D ≥ 1` with `D·S ∈ ℤ[t]`.* Take a common denominator of the finitely many coefficients of `S`. Holds.
3. *For `t ∈ T`, `D·P(t)/Q(t) = D·F(t) − D·S(t)` is an integer.* `D·F(t)` is an integer by hypothesis. `D·S(t)` is an integer because `D·S ∈ ℤ[t]` and `t ∈ ℤ`; this is where integrality of `T` is used. The expression needs `Q(t) ≠ 0`, which holds if `Q` is the reduced denominator ("F(t) is defined"). If `Q` is not reduced, it fails for at most `deg Q` points of `T`, which can be discarded since the next step only needs all but finitely many. Holds; the proof does not say this explicitly, which is a cosmetic omission.
4. *`P(t)/Q(t) → 0` as `|t| → ∞`.* True because `deg P < deg Q`. An infinite set of integers has only finitely many elements in any bounded interval, so `|D·P(t)/Q(t)| < 1` for all but finitely many `t ∈ T`. Holds.
5. *So `P(t) = 0` for all but finitely many `t ∈ T`.* An integer of absolute value below 1 is 0; `D ≠ 0` and `Q(t)` is finite, so `P(t) = 0`. Holds.
6. *`P` has infinitely many zeros, hence `P = 0` and `F = S`.* A nonzero polynomial over a field has finitely many roots. Holds.

**Scope.** The proof covers every `F ∈ ℚ(t)` and every infinite `T ⊂ ℤ`, as quantified. It cites no other statement of the write-up, no Lean theorem and no literature. I did not referee the later uses in Statement 14 (lines 427–432).

**Finding.** Every step holds. The only remark is the unstated "discard the finitely many zeros of `Q`" in step 3, which matters only if `Q` is not taken in lowest terms.

REASON: The division-with-remainder argument is complete — the proper fraction part times D is an integer tending to 0 along the infinite integer set T, so it vanishes at infinitely many points and P = 0; no counterexample found in edge cases or random search.
VERDICT: pass
