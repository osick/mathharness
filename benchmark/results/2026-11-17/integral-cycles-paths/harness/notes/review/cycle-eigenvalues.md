## Statement in my words

For every integer n >= 3 and every ordering of the vertices of the cycle C_n, the adjacency matrix A has
characteristic polynomial prod_{j=0}^{n-1} (t - 2cos(2 pi j/n)); i.e. its eigenvalue multiset (algebraic
multiplicity) is {2cos(2 pi j/n) : j = 0..n-1}, repeated values counted with their repetition.

## Attempts to break it

1. Smallest cases by hand. n = 3: A = J - I, eigenvalues 2, -1, -1; formula gives 2, 2cos(2pi/3) = -1,
   2cos(4pi/3) = -1. Match. n = 4: eigenvalues 2, 0, 0, -2; formula gives 2, 0, -2, 0. Match. Multiplicities
   agree, including the repeated values.
2. Degenerate case n = 2 (where the "neighbours" k-1, k+1 coincide and the circulant would have a 2): excluded
   by the hypothesis n >= 3; the proof explicitly uses n >= 3 at exactly this point. No issue.
3. Computation (pure Python, exact integer matrix powers): for n = 3..11 compared tr(A^m) with
   sum_j (2cos(2 pi j/n))^m for m = 1..n. The power sums for m = 1..n determine the multiset of n
   eigenvalues (Newton's identities); max discrepancy < 1e-12 for all n tested. No counterexample.
   (This is a sanity check only, not part of the proof.)

## The proof, step by step

1. Relabelling: A -> P^T A P with P a permutation matrix, P^T = P^{-1}, so similar; characteristic polynomial
   unchanged. Correct. Also correct that C_n admits the labelling with edges {k, k+1} mod n (definition of C_n).
2. For n >= 3, k-1, k+1, k are pairwise distinct mod n (k+1 = k-1 mod n iff n | 2), so row k has exactly two
   1's, at columns k±1, and (Ax)_k = x_{k-1} + x_{k+1}. Correct.
3. v^(j)_k = omega^{jk}, well defined mod n since omega^n = 1. (A v^(j))_k = omega^{jk}(omega^{-j} + omega^{j})
   = 2cos(2 pi j/n) omega^{jk}, as omega^{-j} is the conjugate of omega^j. Correct; v^(j) != 0 (v_0 = 1).
4. V_{k,j} = (omega^j)^k is a Vandermonde matrix in the nodes omega^j, j = 0..n-1, which are distinct since
   omega is primitive. So det V = prod_{j<j'} (omega^{j'} - omega^j) != 0. Correct.
5. AV = V diag(lambda), so V^{-1} A V = diag(lambda), and the characteristic polynomial is
   prod (t - lambda_j). This gives algebraic multiplicities exactly. Correct.

Every step uses only the hypothesis n >= 3 and elementary linear algebra; no dependencies are needed. The proof
covers all n >= 3 and all orderings, i.e. the statement as written.

## Verdict

pass
