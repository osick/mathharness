{"id": "path-not-integral", "title": "A path on at least three vertices is not integral", "rests_on_open": false, "verdict": "pass", "reason": "The explicit vector x_i = sin(iπ/(n+1)) is a nonzero eigenvector with eigenvalue 2cos(π/(n+1)), which lies in [√2, 2) for all n ≥ 3 and so is not an integer; every step checks and no counterexample exists.", "usd": 0.4298, "seconds": 26, "error": ""}
---
**Referee report: `blueprint/path-not-integral.md`**

**Statement in my words.** For every integer n ≥ 3, the number λ = 2cos(π/(n+1)) is an eigenvalue of the adjacency matrix of the path P_n, and λ is not an integer. Therefore P_n is not integral. The statement cites no other blueprint entry (`uses: []`) and does not rest on Lean; there is no `lean/` directory in the folder, so it stands or falls on the written proof alone.

**Attempts to break it.**
- Boundary n = 3: λ = 2cos(π/4) = √2 ≈ 1.41421, the bottom of the claimed range and not an integer. The known spectrum of P_3 is {√2, 0, −√2}, which agrees.
- Just outside the hypothesis: n = 1 gives λ = 2cos(π/2) = 0 and n = 2 gives λ = 2cos(π/3) = 1. Both are integers, so the bound n ≥ 3 is needed and is sharp. The statement correctly excludes these cases.
- Numerical check of the eigen-equation x_{i−1} + x_{i+1} = λx_i with x_i = sin(iπ/(n+1)) and x_0 = x_{n+1} = 0, for all n = 1..59 and n = 100, 1000. The maximum residual was below 1e-12 in every case (about 1e-16 to 1e-15), and x_1 > 0 throughout.
- For every n ≥ 3 in that range, √2 ≤ λ < 2 held. Sample values: n = 4 gives 1.6180, n = 5 gives 1.7321, n = 6 gives 1.8019, n = 100 gives 1.99903, n = 1000 gives 1.99999. λ approaches 2 but never reaches it, since cos θ = 1 would need θ = 0.
- I could not confirm the spectrum independently by exact characteristic polynomials: neither numpy nor sympy is installed. The check above is floating-point and tests the proof's own eigenvector, which is sufficient for the claim made.

No counterexample found.

**The proof, step by step.**
1. Setup: θ = π/(n+1), x_i = sin(iθ) for i = 0..n+1, so x_0 = sin 0 = 0 and x_{n+1} = sin π = 0. Correct.
2. (Ax)_i = x_{i−1} + x_{i+1} with the convention x_0 = x_{n+1} = 0. For 2 ≤ i ≤ n−1 both neighbours exist. For i = 1 the neighbour v_0 is absent and x_0 = 0; for i = n the neighbour v_{n+1} is absent and x_{n+1} = 0. So the convention reproduces the true row sum at both ends. This matches the adjacency matrix defined in PROBLEM.md. Correct.
3. sin((i−1)θ) + sin((i+1)θ) = 2cos θ · sin(iθ) is the sum-to-product identity, valid for all real arguments. So Ax = λx. Correct.
4. x ≠ 0 because x_1 = sin θ > 0 for 0 < θ < π. So λ is a genuine eigenvalue. Correct.
5. n ≥ 3 gives 0 < θ ≤ π/4. Cosine is strictly decreasing on [0, π], so cos(π/4) ≤ cos θ < cos 0 = 1, hence √2 ≤ λ < 2. Correct, with equality on the left exactly at n = 3.
6. √2 > 1, so 1 < λ < 2 and λ is not an integer. Correct.
7. P_n has a non-integer eigenvalue, so by the definition of integral in PROBLEM.md it is not integral. Correct.

**Scope.** The argument is uniform in n and covers every integer n ≥ 3; it does not depend on any enumeration. It only needs one non-integer eigenvalue, so not deriving the full spectrum (as the Notes say) leaves no hole. The statement makes no claim about n = 1, 2, which belong to another entry.

**Minor remark, not a gap.** The proof uses monotonicity of cosine on [0, π/4] without saying so; it is a one-line fact.

Every step holds.

REASON: The explicit vector x_i = sin(iπ/(n+1)) is a nonzero eigenvector with eigenvalue 2cos(π/(n+1)), which lies in [√2, 2) for all n ≥ 3 and so is not an integer; every step checks and no counterexample exists.
VERDICT: pass
