{"id": "quadshift-four-residue", "title": "Brocard at n = p-4 forces 42 to be a square mod p", "rests_on_open": false, "verdict": "pass", "reason": "The proof is a complete, correct three-line consequence of Wilson's theorem (6·(p−4)! ≡ 1, hence (6m)² ≡ 42 mod p), and exact checks over all 426 primes 11 ≤ p < 3000 found no counterexample.", "usd": 0.4044, "seconds": 24, "error": ""}
---
**Referee report: `blueprint/quadshift-four-residue.md`**

**Statement in my words.** Let p ≥ 11 be prime and n = p − 4. If n! + 1 = m² for an integer m, then 42 is a square modulo p, that is, some integer x satisfies x² ≡ 42 (mod p). The statement cites no other project statement and no Lean theorem; the proof is self-contained and uses only Wilson's theorem.

**Attempts to refute.**
- Exact computation for all 426 primes 11 ≤ p < 3000, with exact integer factorials:
  - 6·(p−4)! ≡ 1 (mod p) held in every case;
  - 36·((p−4)! + 1) ≡ 42 (mod p) held in every case;
  - the only square (p−4)! + 1 was at p = 11 (7! + 1 = 71²), and 42 ≡ 9 = 3² (mod 11), consistent with the statement;
  - no counterexample.
- Boundary p = 11: n = 7, m = 71, x = 6m = 426 ≡ 8 (mod 11), and 8² = 64 ≡ 9 ≡ 42 (mod 11). Correct.
- Below the hypothesis (p = 5, 7): n = 1, 3 give 2 and 7, which are not squares. So p ≥ 11 excludes nothing awkward; it is used only to make 6 invertible, and p ≥ 5 would already suffice.
- Degenerate reading "p divides 42": impossible for p ≥ 11, and x² ≡ 0 would still be a square. No issue.
- Sign of m: irrelevant, since x = 6m works for either sign.
- The project's `code/quadshift4_check.py` (primes below 400) is only a sanity check; the proof does not rest on it, and my own check covers a wider range.

**The proof, step by step.**
1. Wilson: (p−1)! ≡ −1 (mod p) for p prime. Standard and elementary; I accept it.
2. (p−1)! = n!·(n+1)(n+2)(n+3) with n = p−4, so the three factors are p−3, p−2, p−1. Correct, and n = p−4 ≥ 7 > 0, so n! is the ordinary factorial.
3. (p−3)(p−2)(p−1) ≡ (−3)(−2)(−1) = −6 (mod p). Correct.
4. Hence −6·n! ≡ −1, so 6·n! ≡ 1 (mod p). Correct, and confirmed numerically for all 426 primes.
5. p ≥ 11 does not divide 6, so 6 is invertible and n! ≡ 6⁻¹; then n! + 1 ≡ 6⁻¹·7 (mod p). Correct.
6. If n! + 1 = m², then 36·m² ≡ 36·6⁻¹·7 = 42 (mod p), so (6m)² ≡ 42 and x = 6m. Correct. This step can also be done without inverses: 36(n!+1) = 6·(6·n!) + 36 ≡ 6 + 36 = 42.

Every step holds and is justified in a line. The conclusion is exactly the statement as written, for all primes p ≥ 11, with no hidden case split and no reliance on computation.

**Scope remarks (not defects).**
- The Notes correctly say this is a filter and does not settle the open tail.
- The Notes sentence "in the computed range the only n = p−4 … is n = 7" is outside the statement (the text before the first `## `); it agrees with my computation up to p < 3000.

REASON: The proof is a complete, correct three-line consequence of Wilson's theorem (6·(p−4)! ≡ 1, hence (6m)² ≡ 42 mod p), and exact checks over all 426 primes 11 ≤ p < 3000 found no counterexample.
VERDICT: pass
