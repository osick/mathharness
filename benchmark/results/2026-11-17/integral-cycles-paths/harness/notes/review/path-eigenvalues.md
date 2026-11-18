# Review: Eigenvalues of the path (`path-eigenvalues`)

## Statement in my words
For every integer n >= 1 and every ordering of the vertices of the path P_n, the adjacency matrix A
(n x n, symmetric 0/1) has characteristic polynomial prod_{j=1}^n (t - 2cos(pi j/(n+1))). So its
eigenvalues, counted with algebraic multiplicity, are the n numbers 2cos(pi j/(n+1)), j = 1..n. These are
pairwise distinct, so each one is simple.

## Attempts to break it
1. Degenerate and small cases. n = 1: A = (0), and the claimed eigenvalue is 2cos(pi/2) = 0. Correct. n = 2:
   A = [[0,1],[1,0]], with eigenvalues +-1 = 2cos(pi/3), 2cos(2pi/3). Correct. n = 3: the eigenvalues are
   0 and +-sqrt2, which equal 2cos(pi/4), 2cos(pi/2), 2cos(3pi/4). Correct.
2. Characteristic polynomial check. det(tI - A_n) satisfies p_n = t p_{n-1} - p_{n-2} (p_0 = 1, p_{-1} = 0).
   I evaluated p_n at every claimed value 2cos(pi j/(n+1)) for n = 1..39. The largest |p_n| was 4.0e-13,
   which is floating-point noise. A monic degree-n polynomial with these n distinct numbers as roots must be
   their product, so this agrees with the claim.
3. Direct eigenvector check. For n = 1..14 and every j, I checked numerically that x_k = sin(k theta)
   satisfies (Ax)_k = 2cos(theta) x_k. The check used the actual neighbour sums, not the boundary padding
   convention. It holds in every case.
4. Dependence on the ordering. Relabelling the vertices turns A into P^T A P, which is similar to A and has
   the same characteristic polynomial. No problem here.

No counterexample found.

## The proof, step by step
- Relabelling: a permutation similarity does not change the characteristic polynomial, so the eigenvalues
  with algebraic multiplicity do not depend on the ordering. Justified.
- (Ax)_k = x_{k-1} + x_{k+1} with x_0 = x_{n+1} = 0: row k has ones exactly in columns k-1 and k+1 when
  these lie in {1..n}. The padded zeros stand in for the missing neighbours at k = 1 and k = n. For n = 1
  both neighbours are padded and (Ax)_1 = 0. Correct.
- x_k = sin(k theta), theta = pi j/(n+1): x_0 = 0 and x_{n+1} = sin(pi j) = 0, so the padded values agree
  with the convention. The identity sin(a-b) + sin(a+b) = 2 sin a cos b gives (Ax)_k = 2cos(theta) x_k for
  all k = 1..n. Correct.
- The vector is nonzero: x_1 = sin theta > 0 because 0 < theta < pi for 1 <= j <= n. Correct.
- Distinctness: the angles are distinct points of (0, pi), and cos is strictly decreasing there, so the
  mu_j are pairwise distinct. Correct.
- Conclusion: det(tI - A) is monic of degree n and has the n distinct numbers mu_j as roots, so it equals
  prod (t - mu_j). Hence these are all the eigenvalues and each has algebraic multiplicity one. Correct. The
  proof does not say that the characteristic polynomial is monic, but this is standard.
- Scope: the argument works for every n >= 1 and every j at once; it does not rely on a search or an
  enumeration. It uses no other statements.

## Verdict
pass - every step is justified, and the proof covers all n >= 1 and every vertex ordering.
