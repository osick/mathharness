{"id": "Statement 15", "title": "Divisor ≡ 4 mod 5 of n+1; provable share tends to 1", "rests_on_open": null, "verdict": "gap", "reason": "Part (a) and the finite counting in (b) are correct, but \"both products tend to 0\" (hence \"share exceeds 1 − ε\") rests entirely on the divergence of Σ 1/q over primes q ≡ 4 (mod 5), a literature result (Dirichlet) with no proof and no source in the folder.", "usd": 0.785, "seconds": 54, "error": ""}
---
**Referee report: Statement 15 (`result.md`, lines 482–507)**

**The statement in my words.**
- (a) If `n ≥ 1` and some `m ≡ 4 (mod 5)` divides `n + 1`, then `5/n = 1/(ad) + 1/(adn) + 1/(dn)` with `d = (m+1)/5`, `a = (n+1)/m`.
- (b) Let `q₁ < q₂ < …` be the primes `≡ 4 (mod 5)` and `Q_k = q₁⋯q_k`. The `k` theorems `mod_{q_i}_{q_i−1}` leave uncovered a share `∏(1 − 1/q_i)` of all classes mod `Q_k`, and a share `∏(1 − 1/(q_i − 1))` of the coprime classes.
- (b, limit) Both products tend to 0, so for every `ε > 0` finitely many theorems of the required form cover more than `1 − ε` in both senses.
- (b, last sentence) The coprime share is never exactly 1 for theorems proved by polynomial identities, by Statement 14(c).

**Attempts to break it.**
- (a), exact rationals: every pair `(n, m)` with `1 ≤ n < 400`, `m ≡ 4 (mod 5)`, `m | n+1` satisfies the identity; 0 failures. Boundary case `m = 4`, `n = 3` gives `d = a = 1` and `1 + 1/3 + 1/3 = 5/3`.
- Lean read-back: `solvable_of_dvd_succ (n m) (hn : 0 < n) (hm : m % 5 = 4) (h : (n+1) % m = 0) : Solvable n`. This is literally (a); `m % 5 = 4` forces `m ≥ 4`, so `% m` has no zero-modulus edge case, and it is not vacuous (`n = 3`, `m = 4`). Lean certifies solvability, not the displayed triple; the hand computation covers the triple.
- Prime list: 19, 29, 59, 79, 89, 109 is correct.
- (b) counting, brute force for `Q₂ = 551`: uncovered share of all classes 0.914701 = 18·28/551; uncovered share of coprime classes 0.910714 = 17·27/(18·28). Both formulas match.
- Slow-convergence remark: over the first 4000 such primes (up to 176179) the products are 0.6969 and 0.6932, matching the quoted 0.69.
- Last sentence: a theorem `mod_M_r` with `M | L` covers the class `1 mod L` only if `r ≡ 1 (mod M)`, which is the case 14(c) covers (including `M = 1`, `r = 0`).

**The proof, step by step.**
1. (a) holds. With common denominator `adn` the sum is `(n + 1 + a)/(adn) = (am + a)/(adn) = (m+1)/(dn) = 5d/(dn) = 5/n`. `d` is a positive integer because `m ≡ 4 (mod 5)`, and `a ≥ 1`.
2. Each `n ≡ −1 (mod q_i)`, `n ≥ 2`, is solvable by (a) with `m = q_i`. Holds, and it has the form `mod_M_r` required in `PROBLEM.md`.
3. The CRT counting holds. Uncovered classes are tuples with no component `−1`, share `∏(q_i − 1)/q_i`. Coprime classes have no component `0`, and since `q_i ≥ 19` the residues `0` and `−1` are distinct, so the uncovered coprime share is `∏(q_i − 2)/(q_i − 1) = ∏(1 − 1/(q_i − 1))`.
4. `∏(1 − u_i) ≤ exp(−Σ u_i)` holds, and `1/(q_i − 1) > 1/q_i`.
5. **First step that fails:** "`Σ 1/q_i = ∞` (Dirichlet)". This is the quantitative form of Dirichlet's theorem for the progression `4 mod 5`. It is cited from the literature with no proof, and no copy of a source is in the folder (the only non-code text file is `py/uncovered.txt`). The write-up itself says 15(b) "uses Dirichlet's theorem" (lines 11, 638). Under the rules of this refereeing it cannot be taken as given, and I cannot supply it in a few lines.
   - It is not a removable convenience: for `0 < u_i ≤ 1/18` the product tends to 0 exactly when `Σ u_i` diverges, so "both products tend to 0" is equivalent to the cited fact.
   - The "Consequently … for every ε" sentence is derived from it and falls with it.
6. The last sentence is acceptable given Statement 14(c), which I may take as given; it is consistent with Remark (ii) of Statement 14. "Proved by polynomial identities" is informal but is fixed there. Statement 14 also rests on Dirichlet, but that is another referee's job.

**Summary.** Part (a), the two share formulas for every finite `k`, and the "never 1" remark are proved. The limit claim, which is the headline "provable share tends to 1", rests on an external theorem with no source in the folder.

REASON: Part (a) and the finite counting in (b) are correct, but "both products tend to 0" (hence "share exceeds 1 − ε") rests entirely on the divergence of Σ 1/q over primes q ≡ 4 (mod 5), a literature result (Dirichlet) with no proof and no source in the folder.
VERDICT: gap
