# Referee report: cycle-small-integral

## Statement in my words

For the cycles C_3, C_4, C_6 (n-vertex cycles, adjacency matrix A), every eigenvalue of A is an integer, with the listed multisets: C_3 has {2, -1, -1}; C_4 has {2, 0, 0, -2}; C_6 has {2, 1, 1, -1, -1, -2}. Hypotheses: none beyond n in {3, 4, 6}. Quantifiers: for each of the three n, the claim is that the multiset of eigenvalues is the one listed, which in particular is all integers. The proof may use the cycle-eigenvalues lemma as stated: for n >= 3, det(lambda I - A) = prod_{j=0}^{n-1} (lambda - 2cos(2 pi j / n)).

## Attempts to break it

1. Recomputed the values 2cos(2 pi j / n) by hand. C_3: j=0,1,2 give 2, -1, -1. C_4: j=0,1,2,3 give 2, 0, -2, 0. C_6: j=0..5 give 2, 1, -1, -2, -1, 1. All match the listed multisets, and the multisets have the right sizes (3, 4, 6). No counterexample. Outcome: statement survives.
2. Checked the multiplicities against the trace. C_3: trace 2 - 1 - 1 = 0, and A has zero diagonal, so trace 0 holds. C_4: 2 + 0 + 0 - 2 = 0. C_6: 2 + 1 + 1 - 1 - 1 - 2 = 0. Sum of squares equals 2|E| = 2n: C_3 gives 4+1+1=6; C_4 gives 4+0+0+4=8; C_6 gives 4+1+1+1+1+4=12. All consistent. Outcome: statement survives.
3. Degenerate-case check: n = 3 is the smallest allowed value, so no further degenerate case arises. Outcome: nothing found.

## The proof, step by step

1. Cites cycle-eigenvalues: the eigenvalues of C_n are 2cos(2 pi j / n), j = 0..n-1, counted with multiplicity. This is the stated lemma and is used exactly as stated, with n >= 3 satisfied. The lemma itself is marked "claimed, not solid yet" in the packet; I judge only whether this proof uses it correctly, and it does, so the dependency is accepted as stated.
2. n = 3: the values 2cos 0 = 2, 2cos(2pi/3) = -1, 2cos(4pi/3) = -1. Each is correct by the standard values of cosine at these angles. Integer.
3. n = 4: 2cos 0 = 2, 2cos(pi/2) = 0, 2cos pi = -2, 2cos(3pi/2) = 0. Correct. Integers.
4. n = 6: 2cos 0 = 2, 2cos(pi/3) = 1, 2cos(2pi/3) = -1, 2cos pi = -2, 2cos(4pi/3) = -1, 2cos(5pi/3) = 1. Correct. Integers.
5. Conclusion: every eigenvalue listed is an integer, so each of the three cycles is integral. The multisets listed in the statement agree with the computed values (checked in attempt 1), so the stated spectra are also correct.

Scope: the statement asserts only C_3, C_4, C_6, and the proof treats exactly those three. It does not claim anything about all n, so no scope gap arises.

## Verdict

pass. I tried to refute the statement, and the values, multisets, trace and sum-of-squares checks all agree. Every step is either an explicit cosine evaluation or a direct application of the cited cycle-eigenvalues lemma as stated. The only caveat is that the cited lemma is marked as not yet solid in the project; this proof depends on it, but it is a standard fact and the statement is correct under it.
