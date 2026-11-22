{"id": "entry-offset", "title": "The first term at or above a square lies just above that square", "rests_on_open": false, "verdict": "pass", "reason": "The proof is a complete elementary argument (strict monotonicity, minimality of e_r, and ⌊√c⌋ ≤ r − 1 for c < r²) covering all r ≥ 1, and exact computation for r ≤ 200000 found no counterexample.", "usd": 0.3799, "seconds": 20, "error": ""}
---
**Referee report: `blueprint/entry-offset.md`**

**Statement in my words.** For the sequence a₁ = 1, a_{k+1} = a_k + ⌊√a_k⌋, and every integer r ≥ 1, there is a least term e_r with e_r ≥ r², and it satisfies r² ≤ e_r ≤ r² + r − 1. The statement cites no other statement (`uses: []`) and does not rest on Lean; there is no `lean/` directory in the folder, and none is needed here.

**Attempts to break it.**
- Exact integer computation (`math.isqrt`) of e_r for every r from 1 to 200000: no violation of 0 ≤ e_r − r² ≤ r − 1.
- First values of (r, e_r, x_r): (1,1,0), (2,4,0), (3,10,1), (4,16,0), (5,28,3), (6,38,2), (7,50,1), (8,64,0), (9,88,7), (10,106,6), (11,126,5), (12,148,4).
- Boundary r = 1: e₁ = 1 and x₁ = 0 = r − 1, so the bound is attained with equality; the statement's upper bound r − 1 is exactly right there.
- The stronger bound the proof actually derives for r ≥ 2 (x_r ≤ r − 2) also held for all r in 2..200000, and is attained at r = 3, 5, 9 (x = 1, 3, 7), so the proof's inequality is not off by one in the unsafe direction.
- Same run confirmed that the term before e_r is below r², as the proof uses.

**Reading of the proof, step by step.**
1. *Terms are positive integers and increments are ≥ 1.* By induction a_k ≥ 1, so ⌊√a_k⌋ ≥ 1 is an integer. Hence the sequence is strictly increasing, and a_k ≥ k by induction. Holds.
2. *Existence of e_r.* a_{r²} ≥ r², so the set is nonempty; a nonempty set of positive integers has a least element. Holds. The lower bound e_r ≥ r² is by definition.
3. *Case r = 1.* All terms are ≥ 1 = r² and a₁ = 1 is the smallest term, so e₁ = 1 and x₁ = 0 ≤ r − 1 = 0. Holds.
4. *Case r ≥ 2, k ≥ 2.* e = a_k for some k; a₁ = 1 < 4 ≤ r² ≤ e forces k ≠ 1. Holds, so c = a_{k−1} exists.
5. *c ≤ r² − 1.* c < e by strict monotonicity; if c ≥ r² it would be a smaller member of the set, contradicting minimality. c is an integer, so c ≤ r² − 1. Holds.
6. *⌊√c⌋ ≤ r − 1.* c < r² gives √c < r, and the floor of a real below the integer r is at most r − 1. Holds.
7. *Conclusion.* e = c + ⌊√c⌋ ≤ (r² − 1) + (r − 1) = r² + r − 2, so e − r² ≤ r − 2 ≤ r − 1. Holds.

**Scope.** The proof covers every r ≥ 1 (r = 1 separately, r ≥ 2 by the general argument) and proves all three assertions: nonemptiness, existence of the least element, and both bounds. The final line "x_r ∈ {0, …, r − 1}" is a restatement, since x_r is an integer. Nothing outside the statement is used.

**Minor remarks (not gaps).**
- The display writes "< r² + r − 1" where "= r² + r − 2" would be clearer; the inequality is correct as written.
- The Notes section mentions `[[offset-recursion]]` only as a downstream use; the proof does not depend on it.

**Finding.** Every step holds and each is justified in a line or two; I could not break the statement.

REASON: The proof is a complete elementary argument (strict monotonicity, minimality of e_r, and ⌊√c⌋ ≤ r − 1 for c < r²) covering all r ≥ 1, and exact computation for r ≤ 200000 found no counterexample.
VERDICT: pass
