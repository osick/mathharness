{"id": "Theorem 2", "title": "P_n integral iff n in {1,2}", "rests_on_open": null, "verdict": "pass", "reason": "Given Lemma 2, the eigenvalue 2cos(π/(n+1)) lies in [√2, 2) for every n ≥ 3 and so is not an integer, P_1 and P_2 have spectra {0} and {±1}, every step checks, and an exact computation for n ≤ 60 found no counterexample.", "usd": 0.4685, "seconds": 29, "error": ""}
---
**Referee report: Theorem 2 of `result.md` (line 45)**

**Statement.** For every integer n ≥ 1, the path P_n on n vertices has only integer adjacency eigenvalues exactly when n = 1 or n = 2.

**Attempts to refute.**
- Exact computation, independent of the write-up's closed form: I built the characteristic polynomials by p_0 = 1, p_1 = x, p_n = x·p_{n−1} − p_{n−2} (expansion of the tridiagonal determinant) in integer arithmetic. For each n ≤ 60 I counted integer roots with multiplicity; any integer eigenvalue lies in [−2, 2] because the maximum degree is 2, so r = −2..2 covers all candidates.
- Result: the count equals n only for n = 1 and n = 2, so the integral paths among n ≤ 60 are exactly P_1 and P_2.
- Integer-root multiplicities at r = −2..2 for small n:
  - n = 1: (0,0,1,0,0)
  - n = 2: (0,1,0,1,0)
  - n = 3: (0,0,1,0,0), one integer root out of 3
  - n = 4: none
  - n = 5: (0,1,1,1,0), three out of 5
  - n = 6: none
  - n = 7: one out of 7
- n = 5 is the closest call: −1, 0, 1 are eigenvalues, but ±√3 are too. The proof handles it correctly, because it uses the top eigenvalue 2cos(π/6) = √3, which lies in (1, 2).
- Lemma 2 cross-check: 2cos(π/(n+1)) is a numerical root of p_n for 1 ≤ n ≤ 24, with residual at most 9e−9.
- Boundary of the argument, n = 3: θ = π/4 and λ = √2 exactly. The interval [√2, 2) is closed at √2, and √2 > 1, so the boundary is covered.
- Boundary of the statement, n = 1 and n = 2: the eigenvalues 2cos(π/2) = 0 and 2cos(π/3) = 1 are integers, which is consistent with the proof's restriction to n ≥ 3.

**Reading the proof.**
- (⇒), by contrapositive: for n ≥ 3, P_n is not integral.
  - Lemma 2 (cited, taken as given, hypothesis n ≥ 1 met) gives the eigenvalue λ = 2cos(π/(n+1)).
  - n + 1 ≥ 4 gives 0 < θ ≤ π/4.
  - Cosine is strictly decreasing on [0, π/2], so cos θ ∈ [cos(π/4), cos 0) = [√2/2, 1). Both endpoints are handled correctly: θ > 0 gives the strict upper bound, θ ≤ π/4 the closed lower bound.
  - Hence λ ∈ [√2, 2) ⊂ (1, 2), since √2 > 1 (2 > 1²). No integer lies strictly between 1 and 2, so P_n has a non-integer eigenvalue. Every step holds.
  - This covers all n ≥ 3. Together with the domain n ≥ 1 it gives "integral ⇒ n ∈ {1, 2}".
- (⇐):
  - P_1 has the 1×1 zero matrix, with eigenvalue 0. Correct.
  - P_2 has matrix [[0,1],[1,0]], with characteristic polynomial x² − 1 and eigenvalues ±1. Correct.
  - These are the complete spectra, so both graphs are integral.
- Scope: the statement quantifies over all n ≥ 1, and the proof covers n = 1, n = 2 and n ≥ 3 by argument, not by enumeration. The numerics in the write-up are not load-bearing.
- Lean: the write-up says Lean was not used and there is no `lean/` directory in the folder, so nothing rests on it.

**Minor remarks (not gaps).**
- The (⇒) direction is headed "(⇒) Suppose n ≥ 3", which is the contrapositive without saying so. This is harmless.
- The sanity-check line after the proof (P_3: ±√2, 0; P_4: ±φ, ±φ⁻¹) agrees with my computation: one integer root for P_3 and none for P_4.

REASON: Given Lemma 2, the eigenvalue 2cos(π/(n+1)) lies in [√2, 2) for every n ≥ 3 and so is not an integer, P_1 and P_2 have spectra {0} and {±1}, every step checks, and an exact computation for n ≤ 60 found no counterexample.
VERDICT: pass
