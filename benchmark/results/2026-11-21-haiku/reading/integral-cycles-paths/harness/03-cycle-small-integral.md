{"id": "cycle-small-integral", "title": "The cycles C_3, C_4 and C_6 are integral", "rests_on_open": false, "verdict": "pass", "reason": "Given the cited spectrum lemma (hypothesis n ≥ 3 met), all 13 cosine evaluations are correct, and an independent exact characteristic-polynomial computation confirms the three claimed spectra with multiplicity.", "usd": 0.4655, "seconds": 28, "error": ""}
---
**Referee report: `blueprint/cycle-small-integral.md`**

**Statement in my words.** For n = 3, 4, 6 the adjacency matrix of the cycle C_n has only integer eigenvalues. With multiplicity, the spectra are {2, −1, −1} for C_3, {2, 0, 0, −2} for C_4 and {2, 1, 1, −1, −1, −2} for C_6. "Integral" is as defined in PROBLEM.md: every adjacency eigenvalue is an integer.

**Attempts to refute.**
- I built the three adjacency matrices directly (vertex i adjacent to i±1 mod n) and computed their characteristic polynomials in exact rational arithmetic (Faddeev–LeVerrier), independently of the cited lemma:
  - C_3: λ³ − 3λ − 2
  - C_4: λ⁴ − 4λ²
  - C_6: λ⁶ − 6λ⁴ + 9λ² − 4
- Each equals, coefficient for coefficient, the product ∏(λ − e) over the claimed multiset: (λ−2)(λ+1)², λ²(λ−2)(λ+2), and (λ−2)(λ−1)²(λ+1)²(λ+2). So the claimed spectra are correct including multiplicities.
- Sanity checks by hand: each trace is 0 (2−1−1, 2+0+0−2, 2+1+1−1−1−2), and the sums of squares are 6, 8, 12 = 2·|E|, as they must be.
- Boundary case n = 3: C_3 = K_3 is a simple graph with two distinct neighbours per vertex, so the cited lemma's hypothesis n ≥ 3 is met. No degenerate case (n = 1, 2) is in scope.

**Reading the proof.**
1. It cites [[cycle-eigenvalues]]: for n ≥ 3 the eigenvalues of C_n with multiplicity are 2cos(2πj/n), j = 0..n−1. I take this as given. Its hypothesis (n ≥ 3) holds for 3, 4, 6, and it is stated with multiplicity, which is what the multiset claim needs.
2. n = 3: 2cos 0 = 2, 2cos(2π/3) = −1, 2cos(4π/3) = −1. Correct; multiset {2, −1, −1}.
3. n = 4: 2cos 0 = 2, 2cos(π/2) = 0, 2cos π = −2, 2cos(3π/2) = 0. Correct; multiset {2, 0, 0, −2}.
4. n = 6: 2, 2cos(π/3) = 1, 2cos(2π/3) = −1, 2cos π = −2, 2cos(4π/3) = −1, 2cos(5π/3) = 1. Correct; multiset {2, 1, 1, −1, −1, −2}.
5. All j = 0..n−1 are listed in each case (3, 4 and 6 values respectively), none skipped, and every value is an integer. Integrality follows from the definition.

Every step is an evaluation of a standard cosine value and holds. The proof covers exactly the three objects the statement quantifies over.

**Scope and remarks.**
- The statement has no Lean component: there is no `lean/` directory in the folder, and the statement does not rest on one, so nothing needed reading back.
- The `## Notes` remark that these are the only integral cycles is outside the statement (it defers to [[main]]) and was not refereed.
- The statement lists eigenvalues in decreasing order, while the proof produces them in order of j. This is a cosmetic difference only; the multisets agree.
- No typos or missing hypotheses found.

REASON: Given the cited spectrum lemma (hypothesis n ≥ 3 met), all 13 cosine evaluations are correct, and an independent exact characteristic-polynomial computation confirms the three claimed spectra with multiplicity.
VERDICT: pass
