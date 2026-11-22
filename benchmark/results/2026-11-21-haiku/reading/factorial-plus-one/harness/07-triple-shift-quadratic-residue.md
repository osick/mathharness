{"id": "triple-shift-quadratic-residue", "title": "Brocard at n = p-3 forces 2 to be a square mod p", "rests_on_open": false, "verdict": "pass", "reason": "Every step (Wilson, the factorisation (p−1)! = (p−1)(p−2)·n!, the congruence n!+1 ≡ 2⁻¹, and x = 2m) is elementary and correct for all primes p ≥ 7, and exact checks over all 429 odd primes below 3000 found no failure.", "usd": 0.4382, "seconds": 29, "error": ""}
---
**Referee report: `triple-shift-quadratic-residue` ("Brocard at n = p-3 forces 2 to be a square mod p")**

**The statement, in my words.** Let p ≥ 7 be prime and n = p − 3. If n! + 1 = m² for some integer m, then 2 is a quadratic residue mod p, i.e. some integer x has x² ≡ 2 (mod p). The statement cites no other blueprint statement and does not rest on Lean (there is no `lean/` folder in this checkout), so it stands or falls on its own text.

**Attempts to refute.**
- Exact computation over all 429 odd primes p < 3000, with n = p − 3 and exact big-integer factorials:
  - the key congruence 2·(n! + 1) ≡ 1 (mod p) held for every prime, 0 failures;
  - by Euler's criterion, n! + 1 is a quadratic residue mod p exactly when 2 is, 0 mismatches;
  - the only prime in range where n! + 1 is actually a perfect square is p = 7 (n = 4, 4! + 1 = 25), and there 2 ≡ 3² (mod 7), so the conclusion holds.
- Known Brocard solutions: n = 4 gives p = 7, covered above. n = 5 gives n + 3 = 8 and n = 7 gives n + 3 = 10, neither prime, so they lie outside the hypothesis and give no counterexample.
- Boundary cases below the hypothesis: p = 5 (n = 2, 2! + 1 = 3) and p = 3 (n = 0, 0! + 1 = 2) are not squares, so the implication is vacuously true there too. The restriction p ≥ 7 is harmless; it only keeps n in a sensible range.
- The example in the Notes checks out: 3² = 9 ≡ 2 (mod 7).

**The proof, step by step.**
1. *Wilson's theorem, (p−1)! ≡ −1 (mod p).* It is used without citation and no source is in the folder, but I can justify it in a few lines: in the unit group mod p, each element pairs with its inverse except the self-inverse ones, which are the roots of x² = 1, namely ±1, so the product is −1. Holds.
2. *(p−1)! = (p−1)(p−2)·(p−3)!.* A plain identity for p ≥ 3. Holds.
3. *(p−1)(p−2) ≡ (−1)(−2) = 2 (mod p), so 2·n! ≡ −1 (mod p).* Holds.
4. *2 is invertible mod p because p is odd, so n! ≡ −2⁻¹.* Holds.
5. *n! + 1 ≡ 1 − 2⁻¹ = 2⁻¹ (mod p).* Multiplying by 2 gives 2 − 1 = 1 on both sides. Holds, and it is the congruence confirmed numerically above.
6. *If n! + 1 = m², then (2m)² = 4m² ≡ 4·2⁻¹ = 2 (mod p).* Holds, and x = 2m is an integer as required.

Every step is elementary and I could justify each one myself. The proof covers every prime p ≥ 7, with no case split and no reliance on computation. The conclusion proved is exactly the one stated: existence of an integer x with x² ≡ 2 (mod p).

**Remarks that do not affect the verdict.**
- Wilson's theorem could be cited or given its two-line proof for self-containment.
- The Notes rephrase the conclusion as p ≡ ±1 (mod 8). That uses the second supplementary law of quadratic reciprocity, which is not proved here, but it sits in the Notes and is not part of the statement or its proof.
- The Notes correctly say this is a filter, not a bound; the statement does not overclaim.

REASON: Every step (Wilson, the factorisation (p−1)! = (p−1)(p−2)·n!, the congruence n!+1 ≡ 2⁻¹, and x = 2m) is elementary and correct for all primes p ≥ 7, and exact checks over all 429 odd primes below 3000 found no failure.
VERDICT: pass
