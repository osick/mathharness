{"id": "Lemma B", "title": "Gcd of two polynomials' values is polynomial on infinite subset", "rests_on_open": null, "verdict": "pass", "reason": "Every step of the short proof (Bézout in ℚ[t], clearing denominators, gcd homogeneity, pigeonhole on the finitely many pairs (sign, δ)) checks by hand, and 9972 exact test points found no counterexample to its key identity.", "usd": 0.6663, "seconds": 51, "error": ""}
---
**Referee report: Lemma B (`result.md`, line 376)**

**The statement, in my words.** Let `u, v ∈ ℚ[t]` and let `T` be an infinite set of integers on which `u(t)` and `v(t)` are both positive integers. Then there is an infinite `T₁ ⊆ T` and one polynomial `g ∈ ℚ[t]` with `gcd(u(t), v(t)) = g(t)` for every `t ∈ T₁`. The lemma does not rest on Lean and cites no other statement.

**Attempts to break it.**
- Passing to a subset is necessary: for `u = t(t+1)/2`, `v = t` the gcd is `t` for odd `t` and `t/2` for even `t`. No single polynomial works on all of `T`, but the lemma only claims a subset, and here `T₁` = the odd (or the even) elements works.
- Constants: for `u = 6`, `v = 4` the proof gives `G = 1` up to a unit and `g = 2`. Fine.
- `T` unbounded below only, where `G₁(t)` may be negative: handled by the sign `σ`.
- Non-integral coefficients (`u = t(t−1)/2`, etc.): handled by the denominators `λ, μ`.
- Zero polynomials: excluded, since `u, v` are positive on the non-empty `T`, so `G ≠ 0` and `A, B ≠ 0`.
- Exact randomised test with rational arithmetic: 400 random pairs `u = c·a`, `v = c·b` of degree up to 4 with coefficients of denominator up to 4, all integers `t ∈ [−300, 300]` where both values are positive integers, 9972 points in total. At each point I checked that `G₁(t), A₁(t), B₁(t)` are integers, `G₁(t) ≠ 0`, and `λμ·gcd(u(t), v(t)) = |G₁(t)|·gcd(A₁(t), B₁(t))`. There were no failures. In 48 trials the pair (sign, δ) took more than one value (at most 12), so the subset step is really used and the number of classes stays finite, as claimed.
- Not checked numerically: that `δ(t)` divides `μν`. I did not compute the Bézout coefficients; this step is verified by hand below.

**The proof, step by step.**
1. `G = gcd(u, v)` in `ℚ[t]`, `u = GA`, `v = GB`, with `A, B` coprime, so `UA + VB = 1`. This is standard for a principal ideal domain and needs `(u, v) ≠ (0, 0)`, which holds.
2. Positive integers `λ, μ, ν` clear the denominators of `G`, of `A` and `B`, and of `U` and `V`. Then `λμ·u = G₁A₁`, `λμ·v = G₁B₁`, and `(νU)A₁ + (νV)B₁ = μν(UA + VB) = μν`. Correct.
3. For `t ∈ T`, the values `G₁(t), A₁(t), B₁(t), (νU)(t), (νV)(t)` are integers, because the polynomials are in `ℤ[t]` and `t` is an integer. `G₁(t)A₁(t) = λμ·u(t) ≠ 0`, so `G₁(t) ≠ 0` and `A₁(t) ≠ 0`; hence `δ(t) = gcd(A₁(t), B₁(t))` is a positive integer. It divides the integer combination `μν`. Correct.
4. `λμ·gcd(u(t), v(t)) = gcd(λμ·u(t), λμ·v(t))`, because `u(t), v(t)` are integers and `λμ > 0`. This equals `gcd(G₁(t)A₁(t), G₁(t)B₁(t)) = |G₁(t)|·δ(t)` by homogeneity of the integer gcd. Correct.
5. The sign of `G₁(t)` lies in `{±1}` and `δ(t)` is one of the finitely many positive divisors of `μν`. By pigeonhole, an infinite `T₁ ⊆ T` has a constant pair `(σ, δ)`. Correct.
6. With `g = σδ·G₁/(λμ) ∈ ℚ[t]`, for `t ∈ T₁`: `g(t) = δ·|G₁(t)|/(λμ) = gcd(u(t), v(t))`. Correct.

Every step holds, and the proof covers all `u, v, T` the statement quantifies over. The conclusion is exactly the one stated, and it is used in Statement 14, Step 2 within its hypotheses (`y', z'` or `y, z` positive integers on an infinite `T`).

**Remarks (not gaps).** The proof does not say explicitly that `u, v ≠ 0` and that `δ(t) > 0`; both follow in one line from positivity on `T`.

REASON: Every step of the short proof (Bézout in ℚ[t], clearing denominators, gcd homogeneity, pigeonhole on the finitely many pairs (sign, δ)) checks by hand, and 9972 exact test points found no counterexample to its key identity.
VERDICT: pass
