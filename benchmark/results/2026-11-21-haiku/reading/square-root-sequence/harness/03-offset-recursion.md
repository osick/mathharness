{"id": "offset-recursion", "title": "How the entry offset passes from one block to the next", "rests_on_open": false, "verdict": "pass", "reason": "Each step of the block-exit argument checks out (m = 3 when x = 0, m = 2 when 1 ≤ x ≤ r−1, using only the cited bound x_r ≤ r−1), and exact computation for all r < 3000 found no counterexample.", "usd": 0.4387, "seconds": 28, "error": ""}
---
**Referee report: `blueprint/offset-recursion.md`**

**The statement, in my words.** For the sequence a₁ = 1, a_{k+1} = a_k + ⌊√a_k⌋, let e_r be the least term ≥ r² and x_r = e_r − r². The cited lemma [[entry-offset]] gives 0 ≤ x_r ≤ r−1. The claim, for every r ≥ 1: if x_r ≥ 1 then x_{r+1} = x_r − 1; if x_r = 0 then x_{r+1} = r − 1.

**Attempts to refute.**
- Exact integer computation (`math.isqrt`) of all terms below 10⁷, with x_r for 1 ≤ r < 3000: the recursion holds for every r in 1..2998, with no exceptions.
- The first offsets are x₁..x₁₉ = 0, 0, 1, 0, 3, 2, 1, 0, 7, 6, 5, 4, 3, 2, 1, 0, 15, 14, 13, matching both cases.
- The bound 0 ≤ x_r ≤ r−1 from [[entry-offset]] held throughout the same range, so the cited hypothesis is consistent with the data.
- Boundary r = 1: x₁ = 0, the terms are 1, 2, 3, 4, so e₂ = 4 and x₂ = 0 = r − 1. Case 2 holds, with m = 3 steps of size 1.
- Boundary r = 2: x₂ = 0, the terms are 4, 6, 8, 10, so e₃ = 10 and x₃ = 1 = r − 1. Holds.
- Smallest instance of case 1, r = 3, x₃ = 1: the terms are 10, 13, 16, so e₄ = 16 and x₄ = 0. Holds.
- Top of the range x_r = r − 1 (r = 5, x = 3): 28, 33, 38, so e₆ = 38 and x₆ = 2. Holds.
- x_r = 0 occurs in the range exactly at r = 1, 2, 4, …, 2048, so case 2 was exercised 12 times and case 1 the rest.

**Lean.** There is no `lean/` directory in the folder, and the statement does not cite Lean. The proof is purely the written argument, which I checked line by line.

**The proof, step by step.**
1. *Step inside a block.* If r² ≤ a_j < (r+1)², then ⌊√a_j⌋ = r and a_{j+1} = a_j + r. Correct. Also e = r² + x < (r+1)² because x ≤ r−1 < 2r+1, which uses [[entry-offset]] within its hypotheses (r ≥ 1).
2. *Chain of terms.* Induction: if e + (i−1)r is a term in [r², (r+1)²), its successor is e + ir. The lower bound holds because e ≥ r² and r > 0. Correct.
3. *Exit.* m is the least integer ≥ 1 with e + mr ≥ (r+1)²; it exists since r ≥ 1.
   - For i = 0, e < (r+1)² by step 1; for 1 ≤ i ≤ m−1, by minimality of m. So e, e+r, …, e+mr are consecutive terms.
   - All terms before e are < e < (r+1)², since the sequence is strictly increasing (established in [[entry-offset]] and immediate from ⌊√a⌋ ≥ 1). The terms between e and e+mr are below (r+1)² as well.
   - Hence e_{r+1} = e + mr. Correct.
   - The proof's phrase "no term below e is ≥ r²" is weaker than what is needed, but "increasing" together with e < (r+1)² supplies it. This is wording, not a gap.
4. *Reformulation.* e + ir ≥ (r+1)² ⇔ ir ≥ 2r + 1 − x. Correct algebra.
5. *Case x = 0.* The condition is mr ≥ 2r+1.
   - m = 2 fails, since 2r < 2r+1; so m = 1 fails too by monotonicity (not said explicitly, trivial).
   - m = 3 holds ⇔ r ≥ 1.
   - So m = 3, and e_{r+1} = r² + 3r = (r+1)² + (r−1), giving x_{r+1} = r−1. Correct, including r = 1.
6. *Case 1 ≤ x ≤ r−1.*
   - m = 1 would need r ≥ 2r+1−x, i.e. x ≥ r+1, which is false.
   - m = 2 needs 2r ≥ 2r+1−x, i.e. x ≥ 1, which is true.
   - So e_{r+1} = r² + x + 2r = (r+1)² + (x−1), giving x_{r+1} = x−1. Correct.
7. *Scope.* The statement's case 1 hypothesis is only "x_r ≥ 1", while the proof treats 1 ≤ x ≤ r−1. The upper bound is supplied by [[entry-offset]] for every r ≥ 1, so the two cases are exhaustive and the proof covers every r the statement quantifies over. Case 1 is vacuous for r = 1 and r = 2, consistently.

**Finding.** Every step holds and I could justify each in a line or two. There is no "clearly" or "similarly" hiding an argument. The only dependency is the bound 0 ≤ x_r ≤ r−1 and the strict monotonicity, both from the cited lemma.

REASON: Each step of the block-exit argument checks out (m = 3 when x = 0, m = 2 when 1 ≤ x ≤ r−1, using only the cited bound x_r ≤ r−1), and exact computation for all r < 3000 found no counterexample.
VERDICT: pass
