## Statement in my words

For every integer n >= 3, let A be the adjacency matrix of the n-cycle C_n (vertices k in Z/nZ, with k adjacent to k-1 and k+1; these are two distinct neighbours since n >= 3). Then det(lambda I - A) = prod_{j=0}^{n-1} (lambda - 2cos(2 pi j / n)). Consequently the eigenvalues of C_n, with multiplicity, are exactly the n numbers 2cos(2 pi j/n), j = 0..n-1, and in particular 2cos(2 pi/n) is an eigenvalue. No hypotheses beyond n >= 3; no external results are invoked.

## Attempts to break it

1. Small cases. n = 3: C_3 = K_3, adjacency eigenvalues are 2, -1, -1; the formula gives 2cos(0)=2 and 2cos(2pi/3)=2cos(4pi/3)=-1 (twice). Matches. n = 4: C_4 = K_{2,2}, eigenvalues 2, 0, 0, -2; formula gives 2, 2cos(pi/2)=0, 2cos(pi)=-2, 2cos(3pi/2)=0. Matches. Outcome: no counterexample.
2. Invariant checks for general n. Trace of A is 0 and sum_j 2cos(2 pi j/n) = 0 for n >= 2 (sum of omega^j over all j vanishes). Trace of A^2 equals 2n (each vertex has degree 2), and sum_j 4cos^2(2 pi j/n) = 2n + 2 sum_j cos(4 pi j/n) = 2n, since the last sum vanishes for n not dividing 2, i.e. n >= 3. Outcome: consistent for all n >= 3.
3. Degenerate-index check. The wrap-around at k = 0 and k = n-1 uses omega^{-j} = omega^{j(n-1)}, which is consistent because omega^{jn} = 1. The distinctness of neighbours is used only to say A has entries exactly 1 at k +- 1; for n >= 3 this holds. Outcome: no gap.

No counterexample was found.

## The proof, step by step

Step 1 (adjacency entries). Since n >= 3, k-1 and k+1 are distinct mod n, so A_{k,k+-1} = 1 and all other entries are 0. Justified directly from the definition of C_n.

Step 2 (eigenvectors). Define y^{(j)}_k = omega^{jk}, omega = e^{2 pi i/n}. Well defined on Z/nZ because omega^{jn} = 1. Then (A y)_k = y_{k-1} + y_{k+1} = omega^{jk}(omega^{-j} + omega^{j}) = 2cos(2 pi j/n) y_k, using omega^{-j}+omega^j = 2cos(2 pi j/n). Justified; each y^{(j)} is nonzero (entry at k = 0 is 1), so it is an eigenvector with eigenvalue 2cos(2 pi j/n).

Step 3 (linear independence). V = (omega^{jk})_{k,j} is the transpose of a Vandermonde matrix in nodes omega^0, ..., omega^{n-1}. These nodes are pairwise distinct since omega is a primitive n-th root of unity (omega^a = omega^b with 0 <= a < b <= n-1 would give omega^{b-a} = 1 with 0 < b-a < n, contradicting primitivity). Hence det V = prod_{a<b}(omega^b - omega^a) != 0, so the columns are a basis of C^n.

Step 4 (diagonalisation and char. polynomial). Since each column of V is an eigenvector with the stated eigenvalue, AV = V D with D = diag(2cos(2 pi j/n))_j. V is invertible, so A = V D V^{-1}. Then det(lambda I - A) = det(V (lambda I - D) V^{-1}) = det(lambda I - D) = prod_j (lambda - 2cos(2 pi j/n)). Justified by elementary linear algebra.

Step 5 (consequences). The multiset of eigenvalues is the multiset of roots of the characteristic polynomial, which is the list 2cos(2 pi j/n), j = 0..n-1, with multiplicity. With j = 1 this gives 2cos(2 pi/n) as an eigenvalue. Justified.

Scope check: the proof covers all n >= 3 uniformly; it does not rely on enumeration. The lemma is stated for general n, and the proof proves it for general n. The "What it may use" section is empty and the proof uses only elementary facts (primitive roots of unity, Vandermonde determinant, diagonalisation by an invertible matrix).

Minor remark (not a gap): the proof says "the entries A_{k,k+-1} = 1" with indices mod n; the eigenvector computation uses this for all k in {0..n-1} including the wrap-around, which is handled by the well-definedness remark.

## Verdict

pass. Every step is justified from the definition of C_n and elementary linear algebra; the statement is proved as written for all n >= 3, including the claim about j = 1 and the multiplicity statement, which follows from the characteristic polynomial identity.
