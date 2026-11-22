{"id": "residual-one-278460", "title": "Every n at least 2 congruent to 1 modulo 278460 is solvable", "rests_on_open": true, "verdict": "pass", "reason": "The two-case split on n mod 6404580 ∈ {1, 5012281, 5569201} is exhaustive and each case cites a project statement exactly within its hypotheses, so the proof is complete relative to its citations — but it stays conditional, because the chain behind `[[residual-6404580]]` ends in the conjecture `residual-fourteen-608435100`.", "usd": 1.2019, "seconds": 113, "error": ""}
---
**Referee report: `blueprint/residual-one-278460.md`**

**The statement.** Every integer n ≥ 2 with n ≡ 1 (mod 278460) has positive integers x, y, z with 5xyz = n(yz + xz + xy). It is `kind: theorem`, has no `lean:` field, and cites `[[solvable]]`, `[[cover-6404580]]` and `[[residual-6404580]]`.

**Attempts to break it.**
- *Boundary.* n = 1 lies in the class and is not solvable (1/x + 1/y + 1/z ≤ 3 < 5). The hypothesis n ≥ 2 excludes it, so the smallest n in scope is 278461.
- *Exact search.* For n = 1 + 278460k, k = 1..3000 (n up to 835,380,001), I searched x = (n+j)/5 with j ≡ 4 (mod 5) and a divisor d of b² with d ≡ −b (mod a), where a/b = j/(nx) in lowest terms. Every solution was confirmed by the exact integer identity.
  - All 3000 values are solvable, and j ≤ 24 always sufficed.
  - 390 of them lie in the three classes {1, 5012281, 5569201} mod 6404580, which are the ones no Lean theorem covers.
  - Examples: 278461 → x = 55693, y = 3877082139, z = 724422449739921009; 5012281 → x = 1002458 (j = 9); 5569201 → x = 1113841; 6404581 → x = 1280917.
  - No counterexample. This is evidence only for the n enumerated.
- *Circularity.* The transitive dependencies of this statement do not contain the statement itself. Its only user is `residual-three-278460`, which is not among them.
- *Lean.* The statement does not rest on Lean. There is no `mod_278460_1` in `lean/`, and no `sorry`, `axiom` or `native_decide` in the sources.
- *Lean read-back of the cited cover.* `FiveOverN.cover_6404580 (n) (hn : 2 ≤ n) (h1 : n % 6404580 ≠ 1) (h2 : n % 6404580 ≠ 5012281) (h3 : n % 6404580 ≠ 5569201) : Solvable n` says literally what `[[cover-6404580]]` says. It is not vacuous: the hypotheses are satisfiable, e.g. n = 2.

**The proof, step by step.**
1. Let n ≥ 2 with n ≡ 1 (mod 278460), and split on whether n mod 6404580 lies in S = {1, 5012281, 5569201}. The split is exhaustive.
2. If n mod 6404580 ∉ S, cite `[[cover-6404580]]`. Its hypotheses are exactly n ≥ 2 and n mod 6404580 ∉ S, with the same set S, so the citation is within its hypotheses. This step holds.
3. If n mod 6404580 ∈ S, cite `[[residual-6404580]]`. Its hypotheses are exactly n ≥ 2 and n mod 6404580 ∈ S, with the same set S. This step holds.
4. The conclusion follows. The hypothesis n ≡ 1 (mod 278460) is never used, since the two cited statements together cover all n ≥ 2; that is harmless.

Every step holds, given the two cited statements as the referee rules allow.

**What a reader must not miss.** This verdict covers the local inference only. The statement is not established unconditionally.
- The chain runs `residual-6404580` → `residual-32022900` → `residual-608435100` → `residual-fourteen-608435100`, and the last is `kind: conjecture`: fourteen classes mod 608435100, the open problem itself.
- The statement's own Notes say so: "The proof is conditional on [[residual-6404580]], which is the open problem itself."
- Nothing here licenses a Lean result `mod_278460_1`, and none exists.
- The unconditional content is `[[cover-6404580]]`: among n ≡ 1 (mod 278460), those with n mod 23 ∉ {1, 4, 6} are solvable.

**Minor remarks, not gaps.**
- The Notes' count is consistent: 19 classes, the multiples of 23 and 3 left over make the 23 subclasses.
- The label `kind: theorem` for a statement whose proof bottoms out in a conjecture is misleading to a casual reader. A title or statement marked "conditional on …" would be more honest, though the Notes disclose it.

REASON: The two-case split on n mod 6404580 ∈ {1, 5012281, 5569201} is exhaustive and each case cites a project statement exactly within its hypotheses, so the proof is complete relative to its citations — but it stays conditional, because the chain behind `[[residual-6404580]]` ends in the conjecture `residual-fourteen-608435100`.
VERDICT: pass
