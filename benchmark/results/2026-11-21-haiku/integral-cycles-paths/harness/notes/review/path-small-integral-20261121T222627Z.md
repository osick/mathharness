# Review of `path-small-integral`

## Statement in my words

For the path P_1 (one vertex) and the path P_2 (two vertices joined by one edge), the adjacency matrix of P_1 has spectrum {0} and the adjacency matrix of P_2 has spectrum {1, -1}. Both spectra consist of integers, so both graphs are integral. No quantifiers beyond the two named graphs; no hypotheses; nothing is assumed from other statements.

## Attempts to break it

- Direct computation for P_1: the adjacency matrix is the 1x1 zero matrix (0), with eigenvalue 0 only. Integer. No counterexample.
- Direct computation for P_2: A = [[0,1],[1,0]], det(A - t I) = t^2 - 1, roots t = 1 and t = -1. Both integers. No counterexample.
- Degenerate-case check: the definition of P_n for n = 1 and n = 2 matches the problem's convention (single vertex, single edge), so the graphs in the statement are the ones intended. No ambiguity in the adjacency matrix (no loops, simple graph).

No attempt produced a counterexample.

## The proof, step by step

1. "The adjacency matrix of P_1 is the 1x1 zero matrix (0)". Correct: P_1 has one vertex and no edges, so the single entry is 0.
2. "whose only eigenvalue is 0". Correct: the eigenvalues of (0) are the roots of t = 0.
3. "A = [[0,1],[1,0]]". Correct: v_1 and v_2 are joined by an edge, so entries (1,2) and (2,1) are 1 and diagonal entries are 0.
4. "characteristic polynomial is lambda^2 - 1". Correct: det([[-t,1],[1,-t]]) = t^2 - 1.
5. "eigenvalues are 1 and -1. Both are integers." Correct: the roots of t^2 - 1 are exactly 1 and -1, and both are integers.

Every step is a direct, self-contained computation. No step relies on an external result. The proof covers exactly the two graphs named in the statement, which is the full scope of the statement.

## Verdict

pass: both spectra are computed correctly, every step is justified, and the statement is proved as written.
