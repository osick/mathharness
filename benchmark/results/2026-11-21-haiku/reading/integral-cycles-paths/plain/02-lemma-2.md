{"id": "Lemma 2", "title": "2cos(π/(n+1)) is an eigenvalue of P_n", "rests_on_open": null, "verdict": "pass", "reason": "The explicit vector x_j = sin(jπ/(n+1)) is nonzero and satisfies A x = 2cos(π/(n+1))·x for all n ≥ 1, with the endpoint rows and the n = 1 case correctly handled by x_0 = x_{n+1} = 0, and exact and numerical checks for n up to 399 confirm it.", "usd": 0.4541, "seconds": 28, "error": ""}
---
**Referee report: Lemma 2 of `result.md` (line 16)**

**Statement, in my words.** For every integer n ≥ 1, with P_n the path on vertices 1,…,n (j adjacent to j+1) and A its 0/1 adjacency matrix, the real number 2cos(π/(n+1)) is an eigenvalue of A. Only this one eigenvalue is claimed, not the full spectrum. The remark after the proof is not part of the statement and I did not referee it.

**Attempts to refute.**
- Direct residual check: for every n from 1 to 399 I built x_j = sin(jπ/(n+1)), applied the path adjacency rule with the true boundary (vertex 1 has only neighbour 2, vertex n only neighbour n−1), and compared with 2cos(π/(n+1))·x. The maximum residual over all n and all rows was 7.7e‑16, and x_1 stayed clearly positive throughout.
- Independent check not using the eigenvector: I evaluated the characteristic polynomial of P_n by the recurrence p_k = λp_{k−1} − p_{k−2} (p_0 = 1, p_1 = λ) at λ = 2cos(π/(n+1)) for n = 1..12. All values were at most 6.7e‑15 in absolute value.
- Boundary cases by hand:
  - n = 1: θ = π/2, claimed eigenvalue 0, A = (0), x = (1). Correct.
  - n = 2: θ = π/3, claimed eigenvalue 1, x = (√3/2, √3/2), A x = x. Correct.
  - n = 3: claimed √2, x = (√2/2, 1, √2/2), A x = (1, √2, 1) = √2·x. Correct.
  - n = 4: claimed 2cos 36° = φ, matching the known spectrum ±φ, ±1/φ.

No counterexample found.

**Reading the proof step by step.**
1. θ = π/(n+1), x_j = sin(jθ) for 0 ≤ j ≤ n+1. Well defined for n ≥ 1; x_0 = sin 0 = 0 and x_{n+1} = sin π = 0. Holds.
2. "(A x)_j = x_{j−1} + x_{j+1} for 1 ≤ j ≤ n." This is the only place a gap could hide, since the end vertices have just one neighbour.
   - For 2 ≤ j ≤ n−1 both neighbours exist and the formula is the definition of A.
   - For j = 1 (n ≥ 2) the true row sum is x_2, and the formula gives x_0 + x_2 = x_2.
   - For j = n (n ≥ 2) the true row sum is x_{n−1}, and the formula gives x_{n−1} + x_{n+1} = x_{n−1}.
   - For n = 1 the single vertex has no neighbours, the true row sum is 0, and the formula gives x_0 + x_2 = 0.
   
   The proof states exactly this justification (the padded terms are zero), and it covers every case including n = 1. Holds.
3. sin((j−1)θ) + sin((j+1)θ) = 2cos θ · sin(jθ). This is the sum-to-product identity sin(a−b) + sin(a+b) = 2 sin a cos b, valid for all real a, b. Holds.
4. Non-vanishing: x_1 = sin θ with θ = π/(n+1) ∈ (0, π/2] for n ≥ 1, so sin θ > 0 and the vector (x_1,…,x_n) is nonzero. Holds, including n = 1 where sin(π/2) = 1.
5. Conclusion: a nonzero real vector x with A x = 2cos θ · x, so 2cos θ is an eigenvalue. This is the definition.

**Scope.** The proof is uniform in n and handles all n ≥ 1; no step relies on n ≥ 2 or n ≥ 3. It cites no other statement of the write-up, no literature and no Lean, so nothing external is leaned on. The labelling in the proof (vertices 1..n, j ~ j+1) matches the notation at the top of the file and the definition in PROBLEM.md.

**Minor remarks (not gaps).**
- The phrase "the boundary terms … are zero and so are absent from the sum" is slightly clumsy: they are absent because the neighbours do not exist, and adding them is harmless because they are zero. The mathematics is correct.
- The title "spectrum of P_n, one eigenvalue" is accurate: nothing about multiplicity or the rest of the spectrum is claimed.

REASON: The explicit vector x_j = sin(jπ/(n+1)) is nonzero and satisfies A x = 2cos(π/(n+1))·x for all n ≥ 1, with the endpoint rows and the n = 1 case correctly handled by x_0 = x_{n+1} = 0, and exact and numerical checks for n up to 399 confirm it.
VERDICT: pass
