{"id": "cycle-eigenvalues", "title": "The spectrum of the cycle C_n", "rests_on_open": false, "verdict": "pass", "reason": "The explicit eigenvectors ω^{jk} form an invertible Vandermonde matrix diagonalising A with diagonal entries 2cos(2πj/n), every step checks for all n ≥ 3, and exact computations for n = 3..24 agree.", "usd": 0.696, "seconds": 63, "error": ""}
---
**Referee report: `blueprint/cycle-eigenvalues.md` — "The spectrum of the cycle C_n"**

**The statement, in my words.** For every n ≥ 3, the adjacency matrix A of the cycle C_n has characteristic polynomial ∏_{j=0}^{n-1} (λ − 2cos(2πj/n)). So its eigenvalues with multiplicity are the numbers 2cos(2πj/n), j = 0..n−1, and in particular 2cos(2π/n) is an eigenvalue. The statement cites no other statement (`uses: []`) and does not rest on Lean; there is no `lean/` directory in the folder, so nothing was taken as given.

**Attempts to refute.**
- For each n = 3..24 I computed the exact integer characteristic polynomial of the circulant 0/1 matrix (Faddeev–LeVerrier in rational arithmetic) and compared it with the expanded product. The largest coefficient difference was 3.6e-11 (at n = 24), against integer coefficients as large as 252 among those printed.
- Samples: n = 3 gives λ³ − 3λ − 2 = (λ−2)(λ+1)², matching 2, −1, −1. n = 4 gives λ⁴ − 4λ², matching 2, 0, 0, −2. n = 5 gives λ⁵ − 5λ³ + 5λ − 2.
- Multiplicities: for j ≠ 0 and j ≠ n/2 the value 2cos(2πj/n) occurs twice (j and n−j). The exact polynomial and its derivative both vanish there (residuals ≤ 3e-7, consistent with float evaluation), and the derivative is nonzero at the simple roots 2 and, for even n, −2.
- Boundary n = 3: the neighbours k−1 and k+1 are distinct mod 3, so A is a genuine 0/1 matrix with row sums 2, as the proof says. The cases n = 1, 2, where k−1 ≡ k+1 or a loop appears, are correctly excluded by the hypothesis n ≥ 3.
- No counterexample was found.

**Reading the proof step by step.**
1. *Labelling by Z/nZ, A_{k,k±1} = 1, zeros elsewhere.* Correct for n ≥ 3. The problem's adjacency matrix depends on the vertex ordering, and the proof fixes one ordering without comment. Another ordering gives PAPᵀ for a permutation matrix P, which has the same characteristic polynomial. This is a one-line omission, not a gap.
2. *y^{(j)}_k = ω^{jk} is well defined mod n.* Yes, since ω^{jn} = 1. This is needed for the wrap-around rows k = 0 and k = n−1 and it is addressed.
3. *(A y^{(j)})_k = ω^{j(k−1)} + ω^{j(k+1)} = (ω^{−j} + ω^{j}) ω^{jk}.* Correct for all k, including the wrap-around rows by step 2. ω^{−j} + ω^{j} = 2cos(2πj/n) by Euler's formula. Each y^{(j)} is nonzero (entry 1 at k = 0), so it is an eigenvector.
4. *Linear independence.* V_{k,j} = (ω^j)^k is a Vandermonde matrix in the nodes ω^0, …, ω^{n−1}. These are pairwise distinct because ω has order exactly n, so det V = ∏_{i<j}(ω^j − ω^i) ≠ 0. This step matters: the eigenvalues repeat, so "distinct eigenvalues" would not give independence, and the proof correctly does not use that shortcut.
5. *AV = VD, hence A = VDV^{−1} and det(λI − A) = det(V(λI − D)V^{−1}) = det(λI − D) = ∏(λ − 2cos(2πj/n)).* Correct. The column of V indexed by j is y^{(j)}, matching the order of D's diagonal.
6. *"In particular" clauses.* The roots of the characteristic polynomial with multiplicity are the eigenvalues with algebraic multiplicity; A is real symmetric, so this equals geometric multiplicity as well. The j = 1 clause is immediate from the product, or directly from step 3 with the nonzero vector y^{(1)}.

**Scope.** The proof is a uniform argument for all n ≥ 3, not a computation over enumerated cases, and it proves exactly the displayed identity over C. The identity is between real polynomials, which is unaffected by passing through complex eigenvectors.

**Remarks (not gaps).**
- The independence of the characteristic polynomial from the vertex ordering could be stated in one sentence.
- "Counted with multiplicity" could be made explicit as algebraic multiplicity; here the two notions coincide.

Every step holds and I could justify each in a few lines.

REASON: The explicit eigenvectors ω^{jk} form an invertible Vandermonde matrix diagonalising A with diagonal entries 2cos(2πj/n), every step checks for all n ≥ 3, and exact computations for n = 3..24 agree.
VERDICT: pass
