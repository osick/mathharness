{"id": "odd-prime-splitting", "title": "Odd prime powers of n! lie wholly in one of two consecutive factors", "rests_on_open": false, "verdict": "pass", "reason": "Every step is a one-line consequence of additivity of v_p, p odd, and gcd(a, a+1) = 1, the case split is exhaustive, and checks on n = 4, 5, 7 and all a < 20000 found no violation.", "usd": 0.4437, "seconds": 29, "error": ""}
---
**Referee report: `blueprint/odd-prime-splitting.md`**

**The statement, in my words.** Let n ≥ 1 and a ≥ 1 be integers with n! = 4a(a+1). Then for every odd prime p, the full power of p in n!, namely p^{v_p(n!)}, divides a or divides a+1. Nothing is claimed about the prime 2, about whether such an a exists, or about which of the two factors receives a given prime.

**Lean.** There is no `lean/` directory in the folder, and the statement does not cite a Lean theorem. It rests on its written proof alone, so I judged that proof.

**Attempts to break it.**
- Genuine instances: I searched n = 1..399 for n! + 1 a perfect square and found exactly n = 4, 5, 7, with a = 2, 5, 35. For each, every odd prime p ≤ n has p^{v_p(n!)} dividing a or a+1. For example, with n = 7: 5040 = 4·35·36, where 3² divides 36 and 5 and 7 divide 35.
- Generalised form: the proof never uses that the left side is a factorial, so if it is right the same claim must hold for every N = 4a(a+1). I checked all a = 1..19999 by full factorisation of N: 0 violations.
- Boundary cases:
  - p > n gives v = 0 and p⁰ = 1 divides a; the proof handles this in its third case.
  - n = 1, 2, 3 have no positive a (4a(a+1) ≥ 8 and 3! = 6), so the statement is vacuous there, which is harmless.
  - a = 0 is excluded by hypothesis; with a = 0 the equation would read n! = 0, which is impossible anyway.
  - p = 2 is correctly excluded: for n = 4, 2³ divides 24 but neither a = 2 nor a+1 = 3. The restriction to odd p is therefore necessary and is present.
- "Divides a or divides a+1" is an inclusive or. Both hold only when v = 0, so there is no hidden exclusivity claim.

**The proof, step by step.**
1. *v_p(a(a+1)) = v_p(n!) = v.* From n! = 4a(a+1) and additivity of v_p, v_p(n!) = v_p(4) + v_p(a(a+1)), and v_p(4) = 0 because p is odd. Both valuations are finite since a ≥ 1. Holds.
2. *a and a+1 are coprime, so p divides at most one.* A common divisor divides (a+1) − a = 1. Holds.
3. *v_p(a) + v_p(a+1) = v with at most one nonzero summand.* This is additivity of v_p plus step 2. Holds.
4. *Case p | a.* Then v_p(a+1) = 0, so v_p(a) = v and p^v | a. Holds.
5. *Case p | a+1.* Symmetric, giving p^v | a+1. Holds.
6. *Case p divides neither.* Both summands are 0, so v = 0 and p⁰ = 1 | a. Holds.

The three cases are exhaustive, and by step 2 the first two are mutually exclusive. Every step is justified in a line and none depends on anything outside elementary divisibility.

**Scope.** The proof covers all n, all positive a satisfying the hypothesis, and all odd primes p, exactly as quantified. No computation is used in the proof. The Notes section correctly disclaims that the lemma does not prove the main result.

**Minor remarks (not gaps).**
- The front matter lists `uses: [square-test-reformulation]`, but the proof does not invoke it and is self-contained. The dependency is spurious and harmless.
- The proof's final `$\blacksquare` is missing its closing `$`, a typesetting slip.
- The Notes phrase "differ by 1 (up to the factor 4 and the power of 2)" is loose, but it is commentary and not part of the statement.

REASON: Every step is a one-line consequence of additivity of v_p, p odd, and gcd(a, a+1) = 1, the case split is exhaustive, and checks on n = 4, 5, 7 and all a < 20000 found no violation.
VERDICT: pass
