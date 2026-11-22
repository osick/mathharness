{"id": "Statement 14", "title": "Polynomial solution extends to n = r; none for r = 1", "rests_on_open": null, "verdict": "pass", "reason": "Every step checks (Lemmas A/B, the parameter extraction from Statement 10, the seven-family positivity for n ≥ 0, extension by integer-valuedness, and Lean's `not_solvable_one` for (c)); the only outside input is Dirichlet's theorem, accepted as standard.", "usd": 0.8603, "seconds": 74, "error": ""}
---
**Referee report — Statement 14 (`result.md`, line 391)**

**The statement in my words.** Let `gcd(r, M) = 1`, `n(t) = Mt + r`, and let `x, y, z ∈ ℚ[t]` take positive integer values with `5/n = 1/x + 1/y + 1/z` for all integers `t ≥ t₀`. Then:
- (a) after permuting, `(x, y, z) = (abd, acdn, bcdn)` or `(abdn, acd, bcd)` with `a, …, e ∈ ℚ[t]` forming one of the seven families of Statement 11;
- (b) the triple is a positive integer solution at every integer `t` with `n(t) ≥ 1`, so `r` is solvable;
- (c) no polynomial solution exists on a class `1 mod M`.

**Attempts to break it.**
- The example in (a), `n = 5t + 2`, `(t+1, n(t+1)/2, n(t+1))`: I re-wrote it with representatives `r = 2, 7, 12` and checked every `t` with `1 ≤ n(t)`, up to `t = 400`. All values are positive integers and the equation holds exactly, including at `t < 0` (e.g. `n = 2`: `(1, 1, 2)`).
- (c), brute force: for `M = 1..6`, all `13⁴` pairs of linear `x = p₁t + q₁`, `y = p₂t + q₂` with coefficients in `0..12`, asking that `z` be a positive integer for `t = 0..6` with `n = Mt + 1`. There were 0 hits. This is expected, since `t = 0` gives `n = 1`; the content of (c) is the extension from `t ≥ t₀` down to `n = 1`, which is the proof's job.
- `py/check14.py` runs clean: 39988 identity checks, 20000 positivity checks, and gcd/G values `{1, 7}` for the Lemma B illustration.
- Edge cases read through, none of which break it:
  - `M = 1`: for any `r ≥ 1`, `t = 1 − r` gives `n = 1`.
  - `r = 1` in (b): "r is solvable" would be false, but by (c) the hypothesis is empty.
  - `t₀ < 0` with `n(t₀) ≤ 0`: the definition cannot then be met, so nothing is lost.
- Lean: `not_solvable_one : ¬ Solvable 1` says literally that no positive `x, y, z` satisfy `5xyz = 1·(yz + xz + xy)`. That is what (c) needs, and it is not vacuous.

**The proof, step by step.**
- **Lemmas A and B** are correct. In A, `D·P(t)/Q(t)` is an integer tending to 0, so `P` has infinitely many zeros. In B, `δ(t)` divides `μν`, and the pigeonhole on (sign, δ) gives the infinite subset.
- **Step 0** holds. The polynomial `5xyz − n(yz + xz + xy)` has infinitely many zeros, so it is zero. Integer values at `t₀, …, t₀ + D` give integer values on all of ℤ by Newton's formula.
- **Step 1** holds. I matched the listed formulas against the proof of Statement 10. In Case II, `d' = 1` gives `w = h = d = x/(ab)` and `c = g/w`. In Case I, `d = w = x'/(ab)`, `c = g/w`, `e = (5x' − 1)/n`. Pigeonholing over 2 cases and 6 orderings leaves an infinite `T`.
- **Step 2** holds. Each successive quotient is a rational function, defined on `T₁` because the denominators are positive integers there, with integer values, so Lemma A applies. The relations hold on the infinite set `T₁`, hence identically. All five polynomials are positive at arbitrarily large `t`, so Statement 11's hypotheses are met; its swap of `a, b` is the swap of `y, z`. This gives (a).
- **Step 3** holds; I re-derived each family for real `t` with `n(t) ≥ 0`.
  - Families 1, 3, 4: immediate from `5abd = n + e` or `5abd = ne + 1` with positive constants.
  - Family 2: `(5bcd − 1)·e = n + 5b²d` with both sides positive for large `t` gives `5bcd − 1 > 0`, then `a = (cn + b)/(5bcd − 1)`.
  - Families 5–7: `k` is constant and `e·k = 1 + 5b²d` gives `k > 0`. The identity `a·k = c + bn` is right, since `ce·k − bk = c + 5b²cd − 5b²cd + bn`. Taking the formulas in the order written, each numerator is positive (in family 7, `b > 0` first, then `e`, then `a`).
- **Step 4** holds. For integer `t` with `n(t) ≥ 1`, the values `x, y, z` are products of positive reals, integers by Step 0, and satisfy the identity. This is (b); `t = 0` gives `n = r`. For (c), `t = (1 − r)/M` is an integer with `n = 1`, contradicting `not_solvable_one`.

**Remarks that do not change the verdict.**
1. Step 1 uses Dirichlet's theorem on primes in arithmetic progressions, and no source for it is in the folder. The write-up says so openly ("self-contained up to Dirichlet's theorem"). I treated it as textbook background, on a par with Newton's interpolation formula and Bézout in `ℚ[t]`, not as a quoted research result. Under a strictly literal reading of the source rule, this would be the one unsupported input and the verdict would be gap.
2. Step 3 cites "the proof of Statement 11" for `5bcd − 1 > 0` rather than its statement. The one-line argument is reproduced above, so nothing depends on the citation.
3. Remarks (i) and (iii) after the proof quote Schinzel and Mordell from memory. They are commentary and are not used in the proof.

REASON: Every step checks (Lemmas A/B, the parameter extraction from Statement 10, the seven-family positivity for n ≥ 0, extension by integer-valuedness, and Lean's `not_solvable_one` for (c)); the only outside input is Dirichlet's theorem, accepted as standard.
VERDICT: pass
