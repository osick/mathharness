{"id": "wilson-subcase-p-minus-1", "title": "Square case n = p-1 forces a Wilson prime", "rests_on_open": false, "verdict": "pass", "reason": "Wilson's theorem gives p | m², Euclid's lemma gives p | m, hence p² | m² = (p−1)!+1; every step is elementary and checked, and exact computation over all primes below 3000 found no counterexample.", "usd": 0.4522, "seconds": 32, "error": ""}
---
**Referee report: `blueprint/wilson-subcase-p-minus-1.md`**

**The statement, in my words.** Let p be a prime with p ≥ 2001. If (p−1)!+1 = m² for some integer m, then p² divides (p−1)!+1, i.e. p is a Wilson prime. The statement cites no other project statement; `[[tail-beyond-2000]]` appears only in the Notes. There is no `lean/` directory in the folder, so nothing rests on Lean.

**Attempts to refute.**
- Exact computation over all primes p < 3000, with the running factorial in exact integers:
  - p | (p−1)!+1 held for every prime.
  - The only prime with (p−1)!+1 a perfect square is p = 5 (4!+1 = 25 = 5²), and there 25 | 25. No prime gave a square with p² ∤ (p−1)!+1.
  - The primes with p² | (p−1)!+1 below 3000 are 5, 13 and 563.
- In the stated range, for primes 2001 ≤ p < 3000, the hypothesis is never satisfied, so the implication is vacuously true there. This is consistent with the lemma, not a defect: it is an implication, and its proof does not depend on the size of p.
- Boundary cases: p = 2 gives 1!+1 = 2 and p = 3 gives 2!+1 = 3, neither a square. The argument below works for every prime, so the bound p ≥ 2001 is superfluous but harmless; it only makes the statement weaker.
- Sign and zero cases: m may be any integer. m = 0 is impossible since (p−1)!+1 ≥ 2, and the sign of m is irrelevant because only m² is used.

**The proof, step by step.**
1. *Assume (p−1)!+1 = m².* This is the hypothesis.
2. *Wilson's theorem: (p−1)! ≡ −1 (mod p).* This is used without a source in the folder, so I checked that it is self-justifying in a few lines:
   - Z/p is a field, so x² = 1 has only the roots ±1.
   - In the product 1·2⋯(p−1), every factor other than ±1 pairs with a distinct inverse and cancels.
   - What remains is 1·(−1) = −1. For p = 2 the claim is trivial since 1 ≡ −1.
   
   I accept this as an elementary step, not a literature dependency; the computation above also confirms it for every prime below 3000.
3. *Hence p | m².* Immediate from steps 1 and 2.
4. *p prime, so p | m.* This is Euclid's lemma.
5. *So p² | m² = (p−1)!+1.* Immediate; this is the definition of a Wilson prime.

Every step holds, and the proof covers all the objects the statement quantifies over (all primes p ≥ 2001, all integers m).

**Scope.**
- The statement claims only the divisibility conclusion, and the proof delivers exactly that.
- The Notes say explicitly that the sub-case n = p−1 is not settled by this lemma.
- The Notes also flag the list of known Wilson primes (5, 13, 563) as an uncited recollection that is not to be relied on. It is not part of the statement and is not used in the proof, so it does not affect the verdict.
- Any downstream use that needs "there is no Wilson prime ≥ 2001 with (p−1)!+1 a square" would not be supported by this lemma; that is a matter for the referee of the citing statement.

**Minor remarks (not gaps).**
- The hypothesis p ≥ 2001 is unnecessary; the lemma holds for all primes.
- Wilson's theorem is invoked by name without proof or reference. A one-line proof or a pointer would make the file self-contained.

REASON: Wilson's theorem gives p | m², Euclid's lemma gives p | m, hence p² | m² = (p−1)!+1; every step is elementary and checked, and exact computation over all primes below 3000 found no counterexample.
VERDICT: pass
