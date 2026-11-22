{"id": "Statement 4", "title": "Computation: only solutions up to 5000 are 4, 5, 7", "rests_on_open": null, "verdict": "pass", "reason": "The statement covers only 1 ≤ n ≤ 5000, and an exact exhaustive recomputation plus an independent quadratic-residue sieve modulo 60 primes both yield exactly n = 4, 5, 7.", "usd": 0.3943, "seconds": 24, "error": ""}
---
**Referee report — Statement 4 of `result.md` (line 19)**

**The statement in my words.** For every integer n with 1 ≤ n ≤ 5000, n! + 1 is a perfect square exactly when n is 4, 5 or 7. The write-up labels it "computational, not a proof" for all n, and it claims nothing beyond n = 5000.

**Scope.** The statement quantifies over a finite, explicit range, and the described verification enumerates exactly that range (every n ≤ 5000). So an exact exhaustive computation is a complete proof of the statement as written. The closing sentence ("says nothing about n > 5000") is correct and keeps the claim within what was enumerated.

**Attempts to break it.**

1. *Exact recomputation.* The folder contains no program (only `PROBLEM.md` and `result.md`; there is no `lean/` directory), so I could not run the author's code and re-ran the described method myself. I built n! incrementally with exact Python integers for n = 1..5000 and tested `isqrt(n!+1)**2 == n!+1`. The hits were (4, 5), (5, 11), (7, 71) and nothing else, matching the write-up's list including the square roots.

2. *Independent method, not relying on big-integer `isqrt`.* For the first 60 primes p above 5003 (so p does not divide n! for any n ≤ 5000), I tracked n! mod p and applied Euler's criterion to n! + 1 mod p. A perfect square must be a quadratic residue (or 0) modulo every prime. The only n in 1..5000 that survived all 60 primes were 4, 5 and 7. This rules out every other n by a completely different route, so a subtle `isqrt` or big-integer error cannot be hiding a missed solution.

3. *Boundary cases.*
   - n = 1, 2, 3, 6 give 2, 3, 7, 721, which are not squares; this agrees with Statement 2.
   - n = 4, 5, 7 give 25 = 5², 121 = 11², 5041 = 71²; this agrees with Statement 1.
   - n = 5000 is included in both of my runs (range end 5001 exclusive).
   - n = 0 is outside the statement's range and the problem's ("positive integers"); 0! + 1 = 2 is not a square anyway.

**Reading the verification step by step.**

- "Computed n! exactly with Python integers": Python integers are arbitrary precision, so there is no overflow or rounding. Sound.
- "Tested whether isqrt(n!+1)² = n!+1": `math.isqrt` returns the exact floor of the square root, so this test is a correct necessary-and-sufficient criterion for being a perfect square. Sound.
- "The hits were (4,5), (5,11), (7,71)": reproduced exactly, and confirmed by the modular sieve.
- "This is a finite check and says nothing about n > 5000": correct, and consistent with the statement's range.

Every step holds. The statement cites no other statement and does not rest on Lean.

**Minor remarks (not gaps).**

- The heading "(Computational, not a proof.)" undersells the statement: for the bounded range it asserts, the exhaustive exact computation is a proof. It is only not a proof of the unbounded problem, which the statement does not claim.
- The author's script is not included in the folder, so the write-up's computation is reproducible only by rewriting it. It is four lines, and I did so, with identical output.

REASON: The statement covers only 1 ≤ n ≤ 5000, and an exact exhaustive recomputation plus an independent quadratic-residue sieve modulo 60 primes both yield exactly n = 4, 5, 7.
VERDICT: pass
