{"id": "cycle-not-integral", "title": "The cycles C_5 and C_n for n >= 7 are not integral", "rests_on_open": false, "verdict": "pass", "reason": "Every step holds — the cited lemma supplies the eigenvalue 2cos(2π/n) within its hypothesis n ≥ 3, and elementary cosine bounds place it strictly in (0,1) for n = 5 and in (1,2) for all n ≥ 7, confirmed numerically up to n = 2000.", "usd": 0.4537, "seconds": 29, "error": ""}
---
**Referee report: `blueprint/cycle-not-integral.md`**

**The statement in my words.** For n = 5 and for every integer n ≥ 7, the number 2cos(2π/n) is an eigenvalue of the adjacency matrix of the cycle C_n and is not an integer, so C_n is not integral. It cites one statement, `[[cycle-eigenvalues]]`, which for n ≥ 3 gives the eigenvalues of C_n as 2cos(2πj/n), j = 0..n−1, and names 2cos(2π/n) explicitly as an eigenvalue. There is no `lean/` directory in the folder and the statement does not rest on Lean, so nothing was taken from Lean.

**Attempts to break it.**
- Scope of the citation: the cited lemma needs n ≥ 3; the statement has n = 5 or n ≥ 7, so it is used within its hypotheses.
- Eigenvalue check, independent of the citation: for every n from 3 to 2000 I verified in floating point that the real vector y_k = cos(2πk/n) satisfies y_{k−1} + y_{k+1} = 2cos(2π/n)·y_k, with residual below 1e−9. The vector is nonzero since y_0 = 1.
- Non-integrality: for n = 5 and every n from 7 to 2000, λ = 2cos(2π/n) lay in the interval the proof claims and at distance more than 1e−9 from any integer. The numbers: n = 5 gives λ = 0.6180…, n = 7 gives λ = 1.2469…, n = 2000 gives 2 − λ ≈ 9.87e−6, which is positive.
- Boundary cases: the only n in 3..2000 where λ is an integer are exactly the excluded ones, n = 3 (λ = −1), n = 4 (λ = 0), n = 6 (λ = 1). So the hypothesis "n = 5 or n ≥ 7" is sharp for this particular eigenvalue and nothing is missing from it.
- Limit n → ∞: λ → 2 but never reaches it, because 2π/n > 0 gives cos < 1 strictly. The proof uses the strict inequality, which is what is needed for all n and not only those enumerated.

**The proof, step by step.**
1. "λ = 2cos(2π/n) is an eigenvalue of C_n." This is the j = 1 case of the cited lemma, valid for n ≥ 3. Holds.
2. Case n = 5: π/3 < 2π/5 < π/2, since 1/3 < 2/5 < 1/2. Cosine is strictly decreasing on [0, π] with cos(π/3) = 1/2 and cos(π/2) = 0, so 0 < cos(2π/5) < 1/2 and 0 < λ < 1. No integer lies strictly between 0 and 1. Holds.
3. Case n ≥ 7: 0 < 2π/n ≤ 2π/7 < π/3, since 2/7 < 1/3. Strict monotonicity on (0, π) gives cos(2π/n) > cos(π/3) = 1/2, so λ > 1. Holds.
4. Same case, upper bound: 0 < 2π/n < π gives cos(2π/n) < 1, so λ < 2. Holds; in fact cos x < 1 for all x in (0, 2π).
5. 1 < λ < 2 contains no integer, so λ is a non-integer eigenvalue. Holds.
6. "Hence C_n is not integral." By the definition in PROBLEM.md, integral means every eigenvalue is an integer; one non-integer eigenvalue refutes it. Holds.

The two cases cover exactly the hypothesis. The only facts used beyond the citation are the monotonicity of cosine on [0, π] and its values at 0, π/3 and π/2, each justifiable in a line. No "clearly" or "similarly" hides a step.

**Remarks that do not affect the verdict.**
- The Notes sentence that this "settles every n ≥ 3" together with `[[cycle-small-integral]]` is outside the statement and was not refereed.
- The proof of the cited lemma is another referee's job; I only confirmed numerically that the j = 1 eigenvalue claim is true for n up to 2000.

REASON: Every step holds — the cited lemma supplies the eigenvalue 2cos(2π/n) within its hypothesis n ≥ 3, and elementary cosine bounds place it strictly in (0,1) for n = 5 and in (1,2) for all n ≥ 7, confirmed numerically up to n = 2000.
VERDICT: pass
