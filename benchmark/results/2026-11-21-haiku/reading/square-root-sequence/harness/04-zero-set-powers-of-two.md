{"id": "zero-set-powers-of-two", "title": "The indices r with zero offset are exactly the powers of 2", "rests_on_open": false, "verdict": "pass", "reason": "Every step follows in a few lines from the two cited lemmas within their hypotheses, including the r = 1 boundary, and an exact computation for r ≤ 31621 found exactly the powers of 2 and no violation of the recursion.", "usd": 0.419, "seconds": 23, "error": ""}
---
**Referee report: `blueprint/zero-set-powers-of-two.md`**

**The statement in my words.** For the sequence a₁ = 1, a_{k+1} = a_k + ⌊√a_k⌋, let e_r be the least term ≥ r² and x_r = e_r − r². The claim is that x_r = 0 holds exactly when r is a power of 2 (r = 2ⁿ, n ≥ 0).

**Attempts to break it.**
- I generated the sequence exactly (integer `isqrt`) up to 10⁹ and computed x_r for every r from 1 to 31621.
- The zero set in that range is {1, 2, 4, 8, …, 8192, 16384}: all 15 powers of 2 up to 31621 and nothing else.
- In the same run I checked the cited recursion (x_{r+1} = x_r − 1 if x_r ≥ 1, x_{r+1} = r − 1 if x_r = 0) for every consecutive pair: 0 violations.
- Boundary case r = 1 by hand: x₁ = 0, and rule (2) gives x₂ = 1 − 1 = 0, so 2 ∈ Z, consistent with a₄ = 4. The interval 1 < s < 2 is empty, so Claim A holds here.
- Boundary case r = 2: x₃ = 1 (e₃ = 10), x₄ = 0 (e₄ = 16), as the proof predicts.
- There is no `lean/` directory in the folder; the statement does not cite Lean, so nothing rests on it.

**The proof, step by step.**
1. *Claim A, base (i = 0).* From x_r = 0, `offset-recursion` (2) gives x_{r+1} = r − 1. This is within the hypotheses of the cited lemma (any r ≥ 1). Holds.
2. *Claim A, inductive step.* For 0 ≤ i ≤ r − 2, assume x_{r+1+i} = r − 1 − i. Then r − 1 − i ≥ 1, so `offset-recursion` (1), applied at index r+1+i, gives x_{r+2+i} = r − 2 − i. The index range is right: the step takes i to i + 1 ≤ r − 1. For r = 1 the range is empty and only the base is used. Holds.
3. *Reading off Claim A.* i = r − 1 gives x_{2r} = 0, so 2r ∈ Z. For 0 ≤ i ≤ r − 2 the value is ≥ 1, and r+1+i runs over exactly r+1, …, 2r−1, the integers strictly between r and 2r. Holds.
4. *Claim B.* a₁ = 1 is a term ≥ 1² and the sequence is increasing (shown in `entry-offset`), so e₁ = 1 and x₁ = 0. Holds.
5. *Conclusion, inclusion ⊇.* Induction on n with Claims B and A gives 2ⁿ ∈ Z for all n ≥ 0. Holds.
6. *Conclusion, inclusion ⊆.* Any z ≥ 1 has a unique n ≥ 0 with 2ⁿ ≤ z < 2ⁿ⁺¹. Since 2ⁿ ∈ Z by step 5, Claim A with r = 2ⁿ excludes every s with 2ⁿ < s < 2ⁿ⁺¹ from Z, so z = 2ⁿ. Holds.

**Scope.** The statement quantifies over all r ≥ 1 and the proof covers all of them: the two inductions are over unbounded ranges and the computation is used only as a sanity check. Both directions of the set equality are proved. The only inputs are `entry-offset` (existence of e_r, used implicitly for x_r to be defined) and `offset-recursion` (1) and (2), each used within its stated hypotheses.

**Minor remarks (not gaps).**
- Claim B writes "the least term of the sequence is a₁ = 1" without restating monotonicity; it is proved in the cited `entry-offset`.
- The Notes mention `code/explore_squares.py`; the proof does not depend on it.

REASON: Every step follows in a few lines from the two cited lemmas within their hypotheses, including the r = 1 boundary, and an exact computation for r ≤ 31621 found exactly the powers of 2 and no violation of the recursion.
VERDICT: pass
