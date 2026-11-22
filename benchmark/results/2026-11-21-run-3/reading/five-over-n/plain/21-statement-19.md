{"id": "Statement 19", "title": "Non-solvable n and non-solvable primes have density zero", "rests_on_open": null, "verdict": "gap", "reason": "Part (a) is complete, but part (b) rests on the prime number theorem for arithmetic progressions, which is neither proved in the write-up nor present as a source in the folder.", "usd": 0.6858, "seconds": 38, "error": ""}
---
**Referee report: Statement 19 (density zero)**

**The statement.** Let `q₁ < q₂ < …` be the primes `≡ 4 (mod 5)` and `Q_k = q₁⋯q_k`.
- (a) For all `k ≥ 1` and real `X ≥ 1`, the number of non-solvable `n ≤ X` is at most `X·∏_{i≤k}(1 − 1/q_i) + Q_k`; hence the non-solvable `n` have natural density 0.
- (b) The number of non-solvable primes `p ≤ X` is `o(π(X))`.

**Attempts to break it.**
- Brute force over all `1 ≤ n ≤ 3000` (exhaustive search for `x ≤ y ≤ z`): the only non-solvable `n` is `n = 1`. So no non-solvable `n` has `n + 1` divisible by any of 19, 29, 59, 79, 89, 109, consistent with the input from 15(a).
- The bound in (a) at `X = 3000` gives 2861.1 (`k = 1`), 3295.1 (`k = 2`), 35206.6 (`k = 3`), against a true count of 1. No violation.
- Boundary cases: `n = 1` is non-solvable and `n + 1 = 2` has no divisor `q_i`, so it sits in an allowed class. `X < Q_k` is covered by the `+1` per class. `q_i ≥ 19`, so `q_i − 2 > 0` in (b).
- Lean read-back of 15(a): `solvable_of_dvd_succ (n m) (hn : 0 < n) (hm : m % 5 = 4) (h : (n+1) % m = 0) : Solvable n`. It is not vacuous and matches the sentence beside it; `m = q_i` is admissible.

**Part (a), step by step: every step holds.**
1. If `n ≥ 1` is non-solvable, no `q_i` divides `n + 1` (15(a), contrapositive). OK.
2. By the Chinese remainder theorem, `n` lies in one of `∏(q_i − 1)` classes mod `Q_k`. OK.
3. Each class holds at most `X/Q_k + 1` positive integers `≤ X`. OK.
4. `∏(q_i − 1)·(X/Q_k + 1) = X·∏(1 − 1/q_i) + ∏(q_i − 1) ≤ X·∏(1 − 1/q_i) + Q_k`. OK.
5. Dividing by `X` gives upper density `≤ ∏_{i≤k}(1 − 1/q_i)` for every `k`. This product tends to 0 by Statement 15(b), which is cited and whose statement asserts exactly that. Dirichlet's theorem enters only through 15(b), so it is that referee's concern. OK.

**Part (b), step by step.**
1. A non-solvable prime `p ∉ {q₁..q_k}` has `p ≢ 0` and `p ≢ −1` mod each `q_i`, giving `∏(q_i − 2)` classes, all coprime to `Q_k`. OK.
2. **First step that fails:** "By the prime number theorem for arithmetic progressions each of them contains `(1 + o(1))·π(X)/φ(Q_k)` primes `p ≤ X`."
   - This is a literature theorem used directly inside the proof of 19(b), not through another statement of the write-up.
   - No copy of any source is in the folder (only `lean/`, `py/`, `PROBLEM.md`, `result.md`), and it is not proved in the write-up or in Lean (the project has no Mathlib).
   - The write-up's own header confirms the dependence: "Statement 19(b) the prime number theorem for arithmetic progressions".
   - Under the refereeing rules this input is not available, and I cannot supply it in a few lines.
   - Statement 15(b) does not substitute for it: divergence of `Σ 1/q_i` says nothing about the natural density of primes in the classes mod `Q_k`. An upper bound of Brun–Titchmarsh type would do, but that is also absent.
3. The rest is correct if step 2 is granted: `k` is fixed, so finitely many classes and the `o(1)` is uniform; the count is `≤ k + (1 + o(1))·π(X)·∏(q_i − 2)/(q_i − 1)`; the limsup ratio is `≤ ∏(1 − 1/(q_i − 1))`, which tends to 0 by 15(b).

**Minor remarks (not gaps).**
- Remark (i) quotes Vaughan "from memory"; it is not used.
- Remark (ii) rests on Statements 12 and 18, outside this proof.

**Conclusion.** Part (a) is fully proved from 15(a) and 15(b). Part (b) is very likely true and the argument is sound modulo its analytic input, but as written it rests on an unsourced, unproved literature theorem. The statement as a whole is therefore not proved within the permitted givens.

REASON: Part (a) is complete, but part (b) rests on the prime number theorem for arithmetic progressions, which is neither proved in the write-up nor present as a source in the folder.
VERDICT: gap
