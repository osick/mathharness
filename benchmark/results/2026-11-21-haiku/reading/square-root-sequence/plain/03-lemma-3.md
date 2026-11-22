{"id": "Lemma 3", "title": "Residue recurrence t_{m+1} ≡ t_m - 1 mod m", "rests_on_open": null, "verdict": "pass", "reason": "The congruence follows in three lines from Lemma 1's x_{m+1} ≡ x_m (mod m), the definition of t_m and (m+1)² ≡ 1 (mod m), for all m ≥ 1, and an exact check for m < 3000 found no counterexample.", "usd": 0.416, "seconds": 18, "error": ""}
---
**Referee report: Lemma 3 (residue recurrence), `result.md` line 28**

**The statement in my words.** For the sequence a_1 = 1, a_{k+1} = a_k + ⌊√a_k⌋, let x_m be the first term ≥ m² and t_m = x_m − m². The lemma claims that for every integer m ≥ 1, t_{m+1} ≡ t_m − 1 (mod m).

**Attempts to refute.**
- I computed the sequence exactly (integer square roots) and extracted x_m and t_m for all 1 ≤ m ≤ 3000.
- The congruence (t_{m+1} − (t_m − 1)) mod m = 0 held for every m in 1..2999, with no exceptions.
- The cited input x_{m+1} ≡ x_m (mod m) also held for every m in that range.
- First values: t_1..t_17 = 0, 0, 1, 0, 3, 2, 1, 0, 7, 6, 5, 4, 3, 2, 1, 0, 15, and x_1..x_8 = 1, 4, 10, 16, 28, 38, 50, 64, matching the write-up's own data.
- Boundary case m = 1: the congruence is modulo 1 and holds trivially (t_1 = 0, t_2 = 0).
- Boundary case t_m = 0: m = 2 gives t_3 = 1 ≡ −1 (mod 2); m = 4 gives t_5 = 3 ≡ −1 (mod 4); m = 8 gives t_9 = 7 ≡ −1 (mod 8). All consistent.
- Well-definedness: x_m exists for every m because the sequence is strictly increasing and unbounded (stated in the Notation paragraph, and immediate since each increment is ≥ 1). So t_m is defined for all m ≥ 1.

**The proof, step by step.**
1. "By Lemma 1, x_{m+1} ≡ x_m (mod m)." This is exactly the "In particular" clause of Lemma 1, stated for every m ≥ 1, the same range as Lemma 3. It is a cited statement of the same write-up and is used within its hypotheses. Holds.
2. "x_m = m² + t_m and m² ≡ 0, so x_m ≡ t_m (mod m)." This is the definition of t_m plus m | m². Holds.
3. "x_{m+1} = (m+1)² + t_{m+1} and (m+1)² = m² + 2m + 1 ≡ 1 (mod m), so x_{m+1} ≡ 1 + t_{m+1}." This is the definition of t_{m+1} and a correct expansion. Holds, including m = 1 where everything is ≡ 0.
4. "Therefore 1 + t_{m+1} ≡ t_m, i.e. t_{m+1} ≡ t_m − 1 (mod m)." This chains steps 1–3 and subtracts 1 from both sides. Holds.

**Scope.** The proof is an argument for all m ≥ 1, not a computation. It uses only the definition of t_m and the congruence from Lemma 1. It does not use Lemma 2 (the range of t_m), so no range hypothesis is hidden. The lemma asserts only a congruence; the upgrade to an exact value is Corollary 4, which is outside this referee's remit.

**Lean.** The proof of Lemma 3 does not cite the Lean project, so I did not read `lean/`; the verdict does not rest on it.

**Finding.** Every step holds and no step relies on "clearly" or "similarly". No typos found in this lemma.

REASON: The congruence follows in three lines from Lemma 1's x_{m+1} ≡ x_m (mod m), the definition of t_m and (m+1)² ≡ 1 (mod m), for all m ≥ 1, and an exact check for m < 3000 found no counterexample.
VERDICT: pass
