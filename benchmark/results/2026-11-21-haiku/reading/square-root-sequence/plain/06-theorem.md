{"id": "Theorem", "title": "t_m = 0 iff m power of 2; squares are 4^n", "rests_on_open": null, "verdict": "pass", "reason": "Every step follows in a few lines from Corollary 4, Lemma 2 (t_1 = 0) and Lemma 5 for all m ≥ 1, and exact computation for m ≤ 2000 found no counterexample.", "usd": 0.4811, "seconds": 28, "error": ""}
---
**Referee report — Theorem, `result.md` line 46**

**The statement.** With x_m the first term of the sequence that is ≥ m² and t_m = x_m − m² (m ≥ 1): t_m = 0 exactly when m is a power of 2 (including m = 1 = 2⁰). Consequently the perfect squares in the sequence are exactly 4ⁿ, n ≥ 0.

**Note on Lean.** There is no `lean/` directory in the folder, so nothing rests on Lean. I judged the written proof alone, taking Lemma 2, Corollary 4 and Lemma 5 as given.

**Attempts to refute.** Exact integer computation (`math.isqrt`) of the sequence up to (2002)², for all m ≤ 2000:
- t_1..t_16 = 0, 0, 1, 0, 3, 2, 1, 0, 7, 6, 5, 4, 3, 2, 1, 0.
- {m ≤ 2000 : t_m = 0} = {1, 2, 4, 8, …, 1024}.
- {m in 0..2000 : m² is a term} = {1, 2, 4, …, 1024}, found by direct membership and not via t_m; m = 0 is correctly absent.
- Corollary 4's recurrence holds for every m < 2000, and 0 ≤ t_m ≤ m−1 throughout.
- The claim (*) t_{m+j} = m−j for 1 ≤ j ≤ m holds for every m ≤ 1000 with t_m = 0.
- Boundary m = 1: t_1 = 0 and (*) has the single case j = 1, giving t_2 = 0, which matches x_2 = 4.

No counterexample found.

**The proof, step by step.**
1. *Claim (*), base j = 1.* t_m = 0, so Corollary 4 at index m (second case) gives t_{m+1} = m−1. Holds; for m = 1 it gives t_2 = 0.
2. *Claim (*), inductive step, 1 ≤ j ≤ m−1.* t_{m+j} = m−j ≥ 1, so Corollary 4 at index m+j (first case) gives t_{m+j+1} = m−j−1. Holds. Corollary 4 is stated for every index ≥ 1, and its first case depends only on t ≥ 1, not on the size of the index, so applying it at m+j is legitimate. For m = 1 the range of j is empty, which is consistent.
3. *t_{2m} = 0 and no zero strictly between.* j = m gives t_{2m} = 0; for 1 ≤ j ≤ m−1, t_{m+j} = m−j ≥ 1. Holds. The indices m+1, …, 2m−1 are exactly those strictly between m and 2m.
4. *Z = {2ⁿ}.* The write-up says "induction gives". The unpacking is short:
   - 1 ∈ Z by Lemma 2 (t_1 = 0), and step 3 gives 2ⁿ ∈ Z ⇒ 2ⁿ⁺¹ ∈ Z, so all powers of 2 are in Z.
   - Conversely, every m ≥ 1 lies in a unique interval [2ⁿ, 2ⁿ⁺¹). If m ≠ 2ⁿ then m is strictly between 2ⁿ ∈ Z and 2ⁿ⁺¹, so t_m ≥ 1 by step 3.
   
   The step is terse but complete, and covers all m ≥ 1.
5. *Consequence for squares.* A positive perfect square is m² with m ≥ 1. By Lemma 5 it is a term iff t_m = 0, iff m = 2ⁿ, iff m² = 4ⁿ. The square 0 is not a term because all terms are ≥ 1. Holds; both directions (each 4ⁿ occurs, no other square does) are covered.

**Scope.** The proof quantifies over all m ≥ 1 and all n ≥ 0 and uses no computation. The hypotheses of the cited statements are met: Corollary 4 needs only m ≥ 1, and Lemma 5 needs only m ≥ 1.

**Remarks that do not affect the verdict.**
- Line 4 of the Answer (outside the refereed statement) has a typo: "{m² : m occurs as a term}" should read "{m² : m² occurs as a term}".
- The quoted sentence "2m is the next index after m with t_{2m} = 0, and no index in between has t = 0" is redundant, but correct.

REASON: Every step follows in a few lines from Corollary 4, Lemma 2 (t_1 = 0) and Lemma 5 for all m ≥ 1, and exact computation for m ≤ 2000 found no counterexample.
VERDICT: pass
