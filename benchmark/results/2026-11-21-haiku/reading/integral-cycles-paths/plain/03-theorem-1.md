{"id": "Theorem 1", "title": "C_n integral iff n in {3,4,6}", "rests_on_open": null, "verdict": "pass", "reason": "Given Lemma 1, the case split n ≥ 7 / n = 5 / n ∈ {3,4,6} is exhaustive with correct strict cosine bounds, the three listed spectra are correct, and an exact characteristic-polynomial check for 3 ≤ n ≤ 30 found no counterexample.", "usd": 0.4895, "seconds": 45, "error": ""}
---
**Referee report: Theorem 1 of `result.md` (line 26)**

**Statement.** For every integer n ≥ 3, all eigenvalues of the adjacency matrix of the cycle C_n are integers exactly when n is 3, 4 or 6.

**Material available.** The folder contains only `PROBLEM.md` and `result.md`. There is no `lean/` directory, and the write-up itself says "Lean was not used", so nothing rests on Lean. The proof cites only Lemma 1 (the spectrum of C_n is 2cos(2πk/n), k = 0..n−1, with multiplicity), which I take as given.

**Attempts to refute.**
- I ran an exact computation that does not use Lemma 1: the characteristic polynomial of the adjacency matrix of C_n in rational arithmetic (Faddeev–LeVerrier), for 3 ≤ n ≤ 30. I then divided out the integer roots in [−2, 2] and counted them with multiplicity. Any eigenvalue of a 2-regular graph has absolute value at most 2, so no integer root is missed.
- The count equals n exactly for n = 3, 4, 6 and for no other n up to 30.
- The characteristic polynomials agree with the spectra the proof claims:
  - n = 3: x³ − 3x − 2 = (x − 2)(x + 1)², matching {2, −1, −1}.
  - n = 4: x⁴ − 4x² = x²(x − 2)(x + 2), matching {2, 0, 0, −2}.
  - n = 6: x⁶ − 6x⁴ + 9x² − 4 = (x² − 1)²(x² − 4), matching {2, 1, 1, −1, −1, −2}.
  - n = 5: x⁵ − 5x³ + 5x − 2 has only the integer root 2 (simple), so C_5 is not integral.
- Boundary cases: n = 3 is the smallest allowed, and C_3 = K_3 with the vertex set and adjacency of the Notation is a simple graph. n = 6 and n = 7 sit on either side of the threshold θ = π/3; at n = 6, cos θ = 1/2 exactly and λ = 1, an integer, and the proof correctly uses a strict inequality only for n ≥ 7.
- No counterexample found.

**Reading the proof.**

(⇒) Assume C_n is integral.
1. By Lemma 1 with k = 1, λ = 2cos(2π/n) is an eigenvalue, so it must be an integer. This is a valid use of the lemma, since 1 ≤ n − 1.
2. For n ≥ 7: 0 < 2π/n ≤ 2π/7 < π/3. Cosine is strictly decreasing on [0, π], so 1/2 < cos θ < 1 and 1 < λ < 2, which contains no integer. Holds.
3. For n = 5: θ = 2π/5 lies strictly between π/3 and π/2, so 0 < cos θ < 1/2 and 0 < λ < 1, which contains no integer. Holds.
4. The cases split n ≥ 3 into {3, 4, 6}, {5} and {n ≥ 7}, which is exhaustive. So an integral C_n has n ∈ {3, 4, 6}. Holds.

(⇐) Lemma 1 gives the whole spectrum with multiplicity, so it is enough to evaluate n numbers in each case.
- n = 3: 2cos 0 = 2, 2cos(2π/3) = −1, 2cos(4π/3) = −1. Correct.
- n = 4: 2cos(kπ/2) for k = 0..3 gives 2, 0, −2, 0. Correct.
- n = 6: 2cos(kπ/3) for k = 0..5 gives 2, 1, −1, −2, −1, 1. Correct.

All are integers, and all three agree with the exact characteristic polynomials above. This direction needs the "whole spectrum" half of Lemma 1, and the lemma states exactly that.

**Scope.** The statement quantifies over all n ≥ 3. The (⇒) argument is analytic and covers every n ≥ 7 uniformly, plus n = 5 separately; it does not rely on the finite numerical check to n = 14 mentioned in the write-up. The definition of integral used matches `PROBLEM.md`.

**Minor remarks (not gaps).**
- The line "Note θ ∈ (0, 2π/3]" is never used.
- The line for n = 3 writes a list of three values as equal to a set with a repeated element; this is a notational slip only.
- Degrees are used for n = 5 and radians elsewhere.

Every step holds.

REASON: Given Lemma 1, the case split n ≥ 7 / n = 5 / n ∈ {3,4,6} is exhaustive with correct strict cosine bounds, the three listed spectra are correct, and an exact characteristic-polynomial check for 3 ≤ n ≤ 30 found no counterexample.
VERDICT: pass
