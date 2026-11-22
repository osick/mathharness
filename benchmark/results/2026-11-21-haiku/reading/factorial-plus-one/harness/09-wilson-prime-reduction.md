{"id": "wilson-prime-reduction", "title": "Brocard at n = p-1 forces a Wilson prime", "rests_on_open": false, "verdict": "pass", "reason": "Wilson's theorem gives p | (p−1)!+1, and a prime dividing a square m² divides m, so p² | m²; every step checks, and exact computation for all primes below 3000 finds no counterexample.", "usd": 0.4192, "seconds": 24, "error": ""}
---
**Referee report: `blueprint/wilson-prime-reduction.md`**

**The statement, in my words.** For every prime p, if (p−1)!+1 is a perfect square, then p² divides (p−1)!+1, i.e. p is a Wilson prime. It is a one-way implication only; it makes no claim about which primes are Wilson primes or whether any square occurs.

**Dependencies.** The statement cites no other blueprint statement (`[[...]]` does not appear before the first heading or in the proof). There is no `lean/` directory in the folder, and the statement does not rest on Lean. The only outside fact used is Wilson's theorem.

**Attempts to break it.**
- Exact computation over all primes p < 3000 (integer arithmetic on (p−1)!+1):
  - p divides (p−1)!+1 in every case.
  - (p−1)!+1 is a square only at p = 5 (4!+1 = 25 = 5²).
  - p² divides (p−1)!+1 exactly at p = 5, 13, 563.
  - No prime has a square without p² dividing it: zero counterexamples.
- Boundary p = 2: n = 1, 1!+1 = 2, not a square, so the implication is vacuous, as the proof says.
- Boundary p = 3: 2!+1 = 3, not a square, vacuous.
- p = 5: 25 = 5², and 25 divides 25, so the only non-vacuous instance in range is consistent.
- The converse is false (p = 13: 12!+1 = 479001601 is divisible by 169 but is not a square), but the statement does not claim the converse.
- Scope: "square of an integer" allows m ≤ 0; the argument is insensitive to the sign of m, and m = 0 is impossible since N ≥ 2.

**The proof, step by step.**
1. *Wilson's theorem gives p | N := (p−1)!+1.* No source for Wilson's theorem is in `refs/`, so I checked that it is justifiable in a few lines rather than taking it as literature:
   - In the field Z/p, the only solutions of x² = 1 are x = ±1.
   - So the elements 2, …, p−2 pair off with their distinct inverses and multiply to 1.
   - Hence (p−1)! ≡ 1·(p−1) ≡ −1 (mod p); for p = 2, 1! = 1 ≡ −1 (mod 2) directly.
   
   The step holds for all primes.
2. *N = m² and p | N give p | m.* This is Euclid's lemma for a prime p. Holds.
3. *p | m gives p² | m² = N.* Write m = pk, so m² = p²k². Holds.
4. *The p = 2 remark* is correct and not needed: steps 1–3 already cover p = 2 uniformly.

Every step holds, and the proof covers exactly the objects quantified over (all primes p, n = p−1). The conclusion "p is a Wilson prime" is just the definition p² | (p−1)!+1, so nothing is hidden there.

**Notes section.** It correctly says this is a reduction and does not bound n. It explicitly flags the literature remark about known Wilson primes as unverified and unused, so nothing in the statement depends on it.

**Minor remark (not a gap).** Wilson's theorem is cited by name without a proof or reference in the folder. It is a three-line textbook fact, verified above and numerically for all primes below 3000; a one-line proof or a citation would make the file self-contained.

REASON: Wilson's theorem gives p | (p−1)!+1, and a prime dividing a square m² divides m, so p² | m²; every step checks, and exact computation for all primes below 3000 finds no counterexample.
VERDICT: pass
