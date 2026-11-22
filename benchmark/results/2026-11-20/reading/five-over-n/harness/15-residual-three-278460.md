{"id": "residual-three-278460", "title": "Every n in the residue classes 1, 98281, 114661 modulo 278460 is solvable", "rests_on_open": true, "verdict": "pass", "reason": "The two-case deduction from the cited cover-one-278460 and residual-one-278460 is complete with matching hypotheses and no counterexample among 1199 tested n, though the statement is only as proved as residual-one-278460, whose chain ends in a declared conjecture.", "usd": 1.282, "seconds": 128, "error": ""}
---
**Referee report: `blueprint/residual-three-278460.md`**

**Outcome.** The deduction is correct and complete given the two statements it cites, and I could not break it. It is not an unconditional proof: the class 1 mod 278460 is carried entirely by a cited statement whose own chain ends in a declared conjecture.

**The statement in my words.** Every integer n ≥ 2 whose remainder modulo 278460 is 1, 98281 or 114661 admits positive integers x, y, z with 5xyz = n(yz + xz + xy).

**What I tried in order to break it.**
- **Independent search.** I wrote my own search, not the project's code: take x = (n+p)/5 for small p, then look for a divisor d of Q² with d ≡ −Q (mod P), where P/Q = 5/n − 1/x in lowest terms. I ran it on the first 400 members of each class (399 for class 1, since n = 1 is excluded), so n up to about 1.11·10^8. All 1199 were solved and each solution was checked in the cleared-denominator form.
  - 278461: (55693, 3877082139, 724422449739921009)
  - 98281: (19657, 482977851, 522143007915441)
  - 114661: (22933, 657380196, 24346406221098588)
- **Boundary n = 1.** It lies in class 1 and is not solvable (1/x + 1/y + 1/z ≤ 3 < 5). The body says n ≥ 2, so it is excluded. The title omits "at least 2" and is literally false for n = 1; this is an imprecision in the title only, not a gap.
- **Arithmetic behind the two non-trivial classes.** 278460 = 1190·234, 98281 ≡ 701 and 114661 ≡ 421 (mod 1190); both are ≡ 1 (mod 70) and ≡ 4, 13 = ±4 (mod 17), as the notes say. The identity (b = 34t + 13 or 34t + 21, d = 7, 34k = 35b² + 1, a = k − b, giving x = abdn, y = ad, z = bd) held exactly for t < 2000 in both classes.
- **Circularity.** I walked the `uses` graph from both cited statements. Neither closure contains `residual-three-278460`, so the proof does not lean on itself.
- **Lean.** The statement has no `lean:` field and no Lean theorem asserts it, so nothing here rests on Lean. For reference, the cited `cover_278460_one` literally reads `(n : Nat) (hn : 2 ≤ n) (h1 : n % 278460 ≠ 1) : Solvable n`, which matches the blueprint sentence and is not vacuous.

**The proof, step by step.**
1. Let n ≥ 2 with n mod 278460 ∈ {1, 98281, 114661}. The two cases, remainder ≠ 1 and remainder = 1, are exhaustive.
2. Remainder ≠ 1: then n ≢ 1 (mod 278460) and n ≥ 2, which are exactly the hypotheses of [[cover-one-278460]]. Holds.
3. Remainder = 1: then n ≡ 1 (mod 278460) and n ≥ 2, which are exactly the hypotheses of [[residual-one-278460]]. Holds.
4. Both cited statements conclude "solvable" in the sense of [[solvable]], the same notion as here. No hypothesis is lost, and the `uses` list matches the citations.

Every step holds; there is no "clearly" or "similarly" to hide a gap.

**What the pass does and does not certify.**
- Unconditional content: only the classes 98281 and 114661, via [[cover-one-278460]], which is in Lean.
- Conditional content: the class 1 mod 278460. The chain is `residual-one-278460` → `residual-6404580` → `residual-32022900` → `residual-608435100` → `residual-fourteen-608435100`, and the last is `kind: conjecture`.
- The statement's own notes say this ("conditional on [[residual-one-278460]], which is the open problem itself").
- My computation covers class 1 only for the 399 values n = 278460k + 1 with 1 ≤ k ≤ 399, and nothing beyond.
- Under the rules of this review the cited statements are taken as given, so the verdict concerns this deduction alone. It must not be read as "the class 1 mod 278460 is proved".

REASON: The two-case deduction from the cited cover-one-278460 and residual-one-278460 is complete with matching hypotheses and no counterexample among 1199 tested n, though the statement is only as proved as residual-one-278460, whose chain ends in a declared conjecture.
VERDICT: pass
