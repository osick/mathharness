{"id": "Statement 3", "title": "Reduction to n! = (m−1)(m+1), m odd", "rests_on_open": null, "verdict": "pass", "reason": "All three claims are one-line identities or parity facts that hold for every positive n, with n = 1 and the sign of m checked; the only flaw is a parity justification worded in the converse direction, repairable in one line.", "usd": 0.4208, "seconds": 28, "error": ""}
---
**Referee report — Statement 3 of `result.md` (Reduction to n! = (m−1)(m+1), m odd)**

**The statement in my words.** Three claims, for a positive integer n:
- (a) If n! + 1 = m² with m a positive integer, then n! = (m−1)(m+1).
- (b) If moreover n ≥ 2, then m is odd.
- (c) The problem "find all n with n! + 1 a perfect square" has the same solution set as "find all n with n! = (m−1)(m+1) for some integer m".

The proof offered is "Immediate from the definitions."

**Attempts to break it.**
- Exact computation for 1 ≤ n < 400: "n! + 1 is a square" and "n! = (m−1)(m+1) for some integer m" (m of either sign, near ±isqrt) agree for every n. The only hits are (n, m) = (4, 5), (5, 11), (7, 71), and m is odd in each.
- Boundary n = 1: 1! = 1 = m² − 1 would need m² = 2, so there is no m on either side. Claim (b) is restricted to n ≥ 2, so it says nothing here, and the equivalence holds (both sides fail).
- Quantifier on m in (c): the hypothesis says "positive integer", the conclusion says "some integer". This is harmless. m = 0 gives (−1)(1) = −1 ≠ n!, and a negative m gives the same m² as |m|, so "some integer m" and "some positive integer m" define the same set of n.
- The title's "m odd": adding this restriction does not change the solution set, since by (b) it is automatic for n ≥ 2 and n = 1 has no solutions at all.
- Scope: the statement quantifies over all positive n and the argument is algebraic, not computational, so nothing rests on the finite check.

**The proof, step by step.**
1. (a) n! + 1 = m² gives n! = m² − 1 = (m−1)(m+1). This is an identity in the integers and holds.
2. (c) Conversely, n! = (m−1)(m+1) = m² − 1 for an integer m gives n! + 1 = m², a perfect square. With step 1 this gives both directions, so the equivalence holds.
3. (b) The write-up's sentence is: "Since m² − 1 is even for odd m, and n! is even for n ≥ 2, m is odd for n ≥ 2."
   - As written this is the converse of what is needed. "m odd ⇒ m² − 1 even" does not by itself give "m² − 1 even ⇒ m odd".
   - The fact actually needed is "m even ⇒ m² − 1 odd". The repair is one line: for n ≥ 2, n! is even, so m² = n! + 1 is odd, so m is odd.
   - The conclusion is true and the missing direction is a single parity observation. I count this as a clumsy sentence, not a missing hypothesis or a gap in substance, but the author should reword it.

**Other remarks.**
- Statement 3 cites no other statement and no Lean theorem. The folder contains only `PROBLEM.md` and `result.md`; there is no `lean/` directory, so nothing here rests on Lean.
- The reduction is a restatement, not progress on the problem. The write-up does not claim otherwise; it says openly that the problem is unsolved.

**Finding.** Every claim in Statement 3 is true for all positive integers n, and each is justified in one line. The only defect is the parity sentence, which cites the wrong direction of an elementary implication. I could not break the statement.

REASON: All three claims are one-line identities or parity facts that hold for every positive n, with n = 1 and the sign of m checked; the only flaw is a parity justification worded in the converse direction, repairable in one line.
VERDICT: pass
