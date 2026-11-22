{"id": "twin-shift-quadratic-residue", "title": "Brocard at n = p-2 forces 2 to be a square mod p", "rests_on_open": false, "verdict": "pass", "reason": "Wilson's theorem (provable in three lines) gives (p−2)! ≡ 1 (mod p), so n!+1 ≡ 2 (mod p) and any square root m of n!+1 is a square root of 2 mod p; every step checks, and exact computation for all primes below 4000 found no failure.", "usd": 0.4319, "seconds": 27, "error": ""}
---
**Referee report: `twin-shift-quadratic-residue` ("Brocard at n = p-2 forces 2 to be a square mod p")**

**Statement in my words.** Let p ≥ 5 be prime and n = p − 2. If n! + 1 = m² for some integer m, then 2 is a quadratic residue mod p, i.e. some integer x has x² ≡ 2 (mod p). The statement cites no other blueprint entry and does not rest on Lean (there is no `lean/` directory in the folder, and none is needed here).

**Attempts to refute.**
- Exact computation for every prime p from 3 to 3999, with exact integer factorials:
  - (p−1)! + 1 ≡ 0 (mod p) held for every prime.
  - (p−2)! ≡ 1 and (p−2)! + 1 ≡ 2 (mod p) held for every prime p ≥ 5.
  - No assertion failed.
- Non-vacuity: in that range the hypothesis is satisfied exactly once, at p = 7, n = 5, where 5! + 1 = 121 = 11². There 2 has square roots 3 and 4 mod 7 (and 11 ≡ 4), so the conclusion holds.
- Boundary p = 5 (n = 3): 3! + 1 = 7 is not a square, so the case is vacuous. The congruence still holds (6 ≡ 1 mod 5), so nothing breaks at the lower edge.
- Excluded case p = 3 (n = 1): 1! + 1 = 2 is not a square, so the implication would hold vacuously there too. The hypothesis p ≥ 5 is therefore harmless but not needed; it is not a missing hypothesis.
- p = 2 is excluded by "odd"; n = 0 is not in play.
- Scope: the statement quantifies only over primes p ≥ 5 with n = p − 2 and claims only the existence of x. It does not claim p ≡ ±1 (mod 8); that is confined to the Notes and explicitly flagged as unused and unchecked. I do not referee the Notes.

**The proof, step by step.**
1. *Wilson: (p−1)! ≡ −1 (mod p).* This is used without proof and no source copy is in `refs/`. I can justify it in a few lines: in the field Z/p, pair each nonzero residue with its inverse; the self-inverse ones satisfy x² = 1, i.e. (x−1)(x+1) = 0, so x = ±1; the product of all nonzero residues is therefore 1·(−1) = −1. I accept the step as elementary and self-justified, not as a literature citation. It is also confirmed numerically above.
2. *(p−1)! = (p−1)·(p−2)! = (p−1)·n!.* This is the definition of the factorial, valid since p − 1 ≥ 1.
3. *p − 1 ≡ −1, so (p−1)! ≡ −n! (mod p).* Correct.
4. *Hence n! ≡ 1 (mod p).* From −n! ≡ −1, multiply by −1. Correct, with no division needed.
5. *n! + 1 ≡ 2 (mod p).* Correct.
6. *If n! + 1 = m², then m² ≡ 2 (mod p); take x = m.* Correct, and x is an integer as required.

Every step holds. The proof proves exactly the statement as written, for all primes p ≥ 5, with no computation carrying any of the logical weight.

**Minor remarks (not gaps).**
- "Odd prime with p ≥ 5" is redundant: p ≥ 5 prime already implies odd.
- The proof never uses p ≥ 5; steps 1–5 hold verbatim for p = 3 (1! + 1 = 2 ≡ 2 mod 3).
- Wilson's theorem is invoked by name only. A two-line proof, as in step 1, would make the entry self-contained under the project's "no uncopied literature" rule.
- The Notes' equivalence with p ≡ ±1 (mod 8) relies on the second supplementary law, which is not in the folder. It is correctly labelled as unused; anything downstream that uses the mod-8 form must justify it separately.

REASON: Wilson's theorem (provable in three lines) gives (p−2)! ≡ 1 (mod p), so n!+1 ≡ 2 (mod p) and any square root m of n!+1 is a square root of 2 mod p; every step checks, and exact computation for all primes below 4000 found no failure.
VERDICT: pass
