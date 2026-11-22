{"id": "main", "title": "Integral cycles and paths", "rests_on_open": false, "verdict": "pass", "reason": "The proof is a complete, exhaustive case split whose cases match the hypotheses of the four cited lemmas exactly, and exact rational computation for n ≤ 40 confirms {1,2} for paths and {3,4,6} for cycles with no counterexample.", "usd": 0.5428, "seconds": 36, "error": ""}
---
**Referee report: `blueprint/main.md` ("Integral cycles and paths")**

**Statement, in my words.**
(a) For n ≥ 1, the adjacency matrix of the path P_n has only integer eigenvalues exactly when n is 1 or 2.
(b) For n ≥ 3, the adjacency matrix of the cycle C_n has only integer eigenvalues exactly when n is 3, 4 or 6.
This matches PROBLEM.md: same graphs, same ranges of n, same definition of "integral", and both directions are covered.

**What the statement rests on.**
There is no `lean/` directory in the folder, so nothing rests on Lean. The proof is purely a citation of four project lemmas, which I may take as given within their hypotheses:
- `path-small-integral`: P_1 and P_2 are integral.
- `path-not-integral`: for every n ≥ 3, P_n is not integral.
- `cycle-small-integral`: C_3, C_4 and C_6 are integral.
- `cycle-not-integral`: for n = 5 or n ≥ 7, C_n is not integral.

**Attempts to refute.**
- Exact computation with rational arithmetic, no floating point. Every eigenvalue lies in [−2, 2] because the maximum degree is 2. A symmetric matrix A is therefore integral iff Σ_{k=−2}^{2} dim ker(A − kI) = n. I computed these kernel dimensions by Gaussian elimination over ℚ.
  - Paths, n = 1..40: integral exactly for n ∈ {1, 2}.
  - Cycles, n = 3..40: integral exactly for n ∈ {3, 4, 6}.
  - No counterexample.
- Boundary cases:
  - P_1: the matrix is (0), eigenvalue 0. Fine.
  - P_2: eigenvalues ±1. Fine.
  - P_3: eigenvalue √2. This is the endpoint of the lemma's bound √2 ≤ λ < 2, and it is still strictly between 1 and 2.
  - C_5: 2cos(2π/5) = (√5−1)/2 ≈ 0.618, non-integer.
  - C_6: 2cos(2π/6) = 1 is an integer, and n = 6 is correctly excluded from the "not integral" lemma.
  - C_7: 2cos(2π/7) ≈ 1.247.
- Degenerate reading: for n ≥ 3 the cycle is a simple graph with two distinct neighbours per vertex, so the 0/1 adjacency matrix is unambiguous. The statement restricts to n ≥ 3, so the multigraph cases C_1 and C_2 do not arise.

**The proof, step by step.**
(a) "If" direction: n ∈ {1, 2} gives integral, by `path-small-integral`, whose statement covers exactly P_1 and P_2.
"Only if" direction: n ≥ 3 gives not integral, by `path-not-integral`, whose hypothesis is exactly n ≥ 3.
The cases {1, 2} and {n ≥ 3} partition n ≥ 1. Both directions hold.

(b) "If" direction: n ∈ {3, 4, 6} gives integral, by `cycle-small-integral`, which covers exactly these three.
"Only if" direction: n = 5 or n ≥ 7 gives a non-integer eigenvalue, by `cycle-not-integral`, whose hypothesis is exactly "n = 5 or n ≥ 7".
The cases {3, 4, 6} and {5} ∪ {n ≥ 7} partition n ≥ 3. Both directions hold.

The hypotheses of each cited lemma match the cases in which it is invoked, with no off-by-one. The case splits are exhaustive and disjoint.

**Cited lemmas.**
Their correctness belongs to other referees, but I read them for scope and found nothing that undermines the citation:
- The path eigenvector sin(iπ/(n+1)) is nonzero and gives λ = 2cos(π/(n+1)) ∈ [√2, 2) for n ≥ 3.
- The cycle spectrum 2cos(2πj/n) comes from the eigenvectors ω^{jk}; the listed values for n = 3, 4, 6 are correct.
- 2cos(2π/5) ∈ (0, 1), and 2cos(2π/n) ∈ (1, 2) for n ≥ 7.

**Minor remarks (not gaps).**
- The Notes of `main.md` are consistent with the lemmas.
- No literature result is used.

**Finding.** Every step of the proof holds. The statement is a correct and exhaustive assembly of the four cited lemmas and answers PROBLEM.md in full.

REASON: The proof is a complete, exhaustive case split whose cases match the hypotheses of the four cited lemmas exactly, and exact rational computation for n ≤ 40 confirms {1,2} for paths and {3,4,6} for cycles with no counterexample.
VERDICT: pass
