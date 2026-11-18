I've solved the problem completely and written the full proofs to `result.md`. Nothing is left open.

**Answer:**
- The cycle C_n has only integer eigenvalues exactly when **n is 3, 4 or 6**.
- The path P_n has only integer eigenvalues exactly when **n is 1 or 2**.

**How the proof works:**
1. **Eigenvalues of the cycle.** C_n has eigenvalues 2cos(2πk/n) for k = 0, …, n−1. The eigenvectors come from powers of an n-th root of unity, and they are independent because they form a Vandermonde matrix.
2. **Eigenvalues of the path.** P_n has eigenvalues 2cos(πk/(n+1)) for k = 1, …, n. The eigenvectors are sine vectors, and the n eigenvalues are all different.
3. **Which cycles are integral.** For n ≥ 3, the eigenvalue 2cos(2π/n) lies between −1 (inclusive) and 2 (exclusive). So it can only be an integer if it is −1, 0 or 1, which happens only for n = 6, 4 or 3. For those three values I list the full spectra and every eigenvalue is an integer.
4. **Which paths are integral.** For n ≥ 3, the eigenvalue 2cos(π/(n+1)) lies between √2 (inclusive) and 2 (exclusive), and that range contains no integer. P_1 has the single eigenvalue 0, and P_2 has eigenvalues 1 and −1.

**Computer check:** numpy and sympy aren't installed here, so I wrote a small exact-arithmetic script, `chk.py`. It computes each characteristic polynomial exactly with rational numbers and counts its integer roots. For every n up to 20 it gives the same two sets.