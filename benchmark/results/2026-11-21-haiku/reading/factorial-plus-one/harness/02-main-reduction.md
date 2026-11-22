{"id": "main-reduction", "title": "The set {4, 5, 7} follows from the computation up to 2000 and the tail beyond 2000", "rests_on_open": true, "verdict": "pass", "reason": "The lemma is an explicitly conditional statement whose proof is a correct two-range split using the cited computation within its bounds (independently recomputed: exactly {4, 5, 7} for n ≤ 2000) and the stated hypothesis for n ≥ 2001.", "usd": 0.373, "seconds": 20, "error": ""}
---
**Referee report: `blueprint/main-reduction.md`**

**The statement, in my words.** Let N be the set of positive integers n for which n!+1 is a perfect square. The lemma is conditional: if no integer n ≥ 2001 lies in N, then N = {4, 5, 7}. It does not claim N = {4, 5, 7} outright, and its Notes say explicitly that the tail hypothesis (`tail-beyond-2000`) is an open conjecture and that the lemma does not prove `main`.

**Attempts to break it.**
- I recomputed the finite part independently with exact integers: for n = 1..2000, n! built incrementally and tested with `math.isqrt(n!+1)**2 == n!+1`. The result is exactly [4, 5, 7] (4!+1 = 25, 5!+1 = 121, 7!+1 = 5041 = 71²). This agrees with `small-cases-computation`.
- Boundary cases: n = 1, 2, 3 give 2, 3, 7, none a square. n = 0 would give 0!+1 = 2, also not a square, and is excluded anyway by "positive integers".
- Seam between the two ranges: the computation covers 1 ≤ n ≤ 2000 and the hypothesis covers n ≥ 2001. These are disjoint and their union is all of ℤ≥1, so nothing falls between them (n = 2000 is in the computed range, n = 2001 in the hypothesis).
- Scope of the cited statement: `small-cases-computation` asserts an "if and only if" for every integer 1 ≤ n ≤ 2000, which is exactly what the proof uses, within its stated bounds.
- Vacuity or circularity: the hypothesis is not known to be false (that would need a Brocard solution beyond 2000), and the implication is logically valid either way. The proof uses the hypothesis only as an assumption, never the conjecture `tail-beyond-2000` as a proved fact. The `uses:` header lists `tail-beyond-2000`, but only as the name of the hypothesis; the statement spells the hypothesis out in full, so nothing unproved is imported.
- Title: "follows from the computation up to 2000 and the tail beyond 2000" matches the conditional content and does not overclaim.

**The proof, step by step.**
1. Assume no n ≥ 2001 is in N. This is the stated hypothesis.
2. For 1 ≤ n ≤ 2000, n ∈ N if and only if n ∈ {4, 5, 7}. This is the cited computation, used within its bounds, and I reproduced it. Both inclusions follow: {4, 5, 7} ⊆ N, and N ∩ [1, 2000] ⊆ {4, 5, 7}.
3. For n ≥ 2001, n ∉ N by step 1.
4. N = (N ∩ [1, 2000]) ∪ (N ∩ [2001, ∞)) = {4, 5, 7} ∪ ∅. This is a valid set decomposition of ℤ≥1.

Every step holds, and each is a one-line justification. There is no "clearly" or "similarly" hiding work.

**Remarks (not gaps).**
- The lemma is a near-trivial piece of bookkeeping; all the mathematical content sits in the open hypothesis. The file says so honestly. Whether the project as a whole solves PROBLEM.md is a matter for `main`, not this lemma.
- The task brief mentions a `lean/` directory; none exists in the folder. This statement does not rest on Lean, so nothing is lost.
- I did not run `code/small_cases.py` itself; my own exact recomputation of the same range makes that unnecessary for this lemma, and the correctness of that program belongs to the referee of `small-cases-computation`.

REASON: The lemma is an explicitly conditional statement whose proof is a correct two-range split using the cited computation within its bounds (independently recomputed: exactly {4, 5, 7} for n ≤ 2000) and the stated hypothesis for n ≥ 2001.
VERDICT: pass
