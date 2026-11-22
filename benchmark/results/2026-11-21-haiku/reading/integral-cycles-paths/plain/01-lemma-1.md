{"id": "Lemma 1", "title": "Spectrum of the cycle C_n", "rests_on_open": null, "verdict": "pass", "reason": "The explicit vectors v_k are verified eigenvectors for 2cos(2πk/n), they are pairwise orthogonal and nonzero hence a basis diagonalising A, which yields the full spectrum with multiplicity for all n ≥ 3; exact checks for n = 3..30 found no discrepancy.", "usd": 0.477, "seconds": 32, "error": ""}
---
**Referee report: Lemma 1 (spectrum of C_n), `result.md` line 10**

**Statement in my words.** For every n ≥ 3, the adjacency matrix of the n-cycle (vertices 0..n−1, j adjacent to j±1 mod n) has characteristic multiset exactly {2cos(2πk/n) : k = 0,…,n−1}, counted with multiplicity. So each such number is an eigenvalue, and there are no others.

**Attempts to refute.**
- For n = 3..30 I built A from the definition and checked every row sum is 2.
- I computed the exact integer characteristic polynomial (Faddeev–LeVerrier in integer arithmetic) and compared it coefficient by coefficient with ∏ₖ (x − 2cos(2πk/n)).
- I also checked the residual of A·v_k − 2cos(2πk/n)·v_k for every k.
- The largest deviation over all of these was 1.5e−9, which is floating-point noise against coefficients that grow large by n = 30. No discrepancy in eigenvalues or multiplicities.
- Boundary case n = 3 (C_3 = K_3): 0−1 ≡ 2 and 0+1 = 1 are distinct, so row j has exactly two 1s; the claimed spectrum {2, −1, −1} matches K_3.
- Boundary case n = 4: {2, 0, −2, 0}, which matches C_4 = K_{2,2}.
- The hypothesis n ≥ 3 is needed and is used. For n = 2, j−1 ≡ j+1 and the formula "row j = v_{j−1} + v_{j+1}" would double-count; the lemma excludes this.
- Multiplicity: for 0 < k < n/2 the values at k and n−k coincide, giving double eigenvalues. The lemma says "with multiplicity", and the proof delivers this through a basis rather than a set of values.

**Proof, step by step.**
1. *Row j of A v_k equals (v_k)_{j−1} + (v_k)_{j+1}.* This holds because for n ≥ 3 the neighbours j−1 and j+1 (mod n) are distinct and differ from j, so row j of A has 1s in exactly those two columns. The proof does not spell out the distinctness, but it is immediate from n ≥ 3 and the definition in the Notation.
2. *Indices mod n are consistent.* Since ω^n = 1, ω^{jk} depends only on j mod n, so the wrap-around rows j = 0 and j = n−1 are covered by the same computation.
3. *ω^{(j−1)k} + ω^{(j+1)k} = (ω^k + ω^{−k}) ω^{jk} = 2cos(2πk/n) ω^{jk}.* Correct, by Euler's formula. And v_k ≠ 0 since its 0-th entry is 1. So v_k is an eigenvector for 2cos(2πk/n).
4. *Orthogonality.* ⟨v_k, v_l⟩ = Σ_j ω^{j(k−l)}. For 0 ≤ k ≠ l ≤ n−1, the ratio r = ω^{k−l} ≠ 1 because 0 < |k−l| < n, and the geometric sum is (1 − r^n)/(1 − r) = 0. Correct.
5. *Basis.* n pairwise orthogonal nonzero vectors in ℂ^n are linearly independent, hence a basis. Correct.
6. *"This gives the full spectrum."* In the basis v_0,…,v_{n−1}, A is diag(2cos(2πk/n))ₖ. So the characteristic polynomial is ∏ₖ (x − 2cos(2πk/n)), and the eigenvalue multiset is exactly the n listed values with multiplicity. This is a one-line standard consequence that I can justify myself; I do not count it as a gap.

**Scope.** The argument is uniform in n ≥ 3 and k, with no case split and no reliance on computation, on Lean, or on other statements of the write-up. It proves the statement as written for all objects quantified.

**Minor remarks (not gaps).**
- The proof writes "A" for A_{C_n}.
- The distinctness of j−1 and j+1 mod n (where n ≥ 3 enters) is left implicit.
- The final sentence could say "A is diagonal in this basis, so the characteristic polynomial is ∏(x − λ_k)".

REASON: The explicit vectors v_k are verified eigenvectors for 2cos(2πk/n), they are pairwise orthogonal and nonzero hence a basis diagonalising A, which yields the full spectrum with multiplicity for all n ≥ 3; exact checks for n = 3..30 found no discrepancy.
VERDICT: pass
