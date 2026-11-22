# Referee report: `path-not-integral`

## Statement in my words

For every integer n >= 3, let P_n be the path on n vertices v_1,...,v_n with v_i adjacent to v_{i+1} and no other edges. The claim is that the adjacency matrix A of P_n has eigenvalue lambda = 2cos(pi/(n+1)), that this lambda is not an integer, and hence P_n is not integral (integral meaning every eigenvalue is an integer). The only hypotheses are n >= 3 (integer). No external results are assumed.

## Attempts to break it

1. Smallest case n = 3. Here theta = pi/4, lambda = sqrt(2), which is not an integer. Eigenvector x = (sqrt2/2, 1, sqrt2/2). Check: (Ax)_1 = x_2 = 1 and lambda*x_1 = sqrt2 * sqrt2/2 = 1. (Ax)_2 = x_1 + x_3 = sqrt2 and lambda*x_2 = sqrt2. Consistent. No counterexample.
2. Large n. As n grows, lambda -> 2 from below and stays in (sqrt2, 2) for n >= 3, so it never hits an integer. Checked the bounds: theta in (0, pi/4], cos is decreasing on (0, pi), so sqrt2/2 <= cos(theta) < 1, giving sqrt2 <= lambda < 2. No integer lies in [sqrt2, 2). No counterexample.
3. Degenerate/boundary checks: the convention x_0 = x_{n+1} = 0 matches sin(0) = 0 and sin((n+1)pi/(n+1)) = sin(pi) = 0, so the boundary rows are handled correctly. x is nonzero since x_1 = sin(theta) > 0.

## The proof, step by step

1. Definition of x_i = sin(i theta), i = 0..n+1, theta = pi/(n+1). x_0 = 0 and x_{n+1} = sin(pi) = 0. Correct.
2. Row i of Ax equals x_{i-1} + x_{i+1} with the convention x_0 = x_{n+1} = 0. This holds because in P_n the neighbours of v_i are exactly v_{i-1} and v_{i+1} when they exist; a missing neighbour contributes 0, matching the convention. Correct.
3. Addition formula: sin((i-1)theta) + sin((i+1)theta) = 2 sin(i theta) cos(theta). Correct identity (sum-to-product). Hence (Ax)_i = 2cos(theta) x_i for all i = 1..n, so Ax = lambda x with lambda = 2cos theta.
4. x != 0 since x_1 = sin theta > 0 for 0 < theta < pi. Correct.
5. n >= 3 gives theta = pi/(n+1) <= pi/4, and theta > 0. cos is decreasing on (0, pi), so cos(pi/4) = sqrt2/2 <= cos theta < 1. Hence sqrt2 <= lambda < 2, so 1 < lambda < 2, so lambda is not an integer. Correct.
6. An eigenvalue of A that is not an integer means A (hence P_n) is not integral, since integral requires all eigenvalues to be integers. Correct.

Scope: the proof is for every integer n >= 3, as stated; it does not rely on enumeration. Nothing outside the statement is used.

I found no gap. The argument is short and each step is a standard identity or bound with its hypotheses checked.

## Verdict

pass: I tried to break the statement (n = 3 explicit check, bounds as n grows, boundary convention) and could not; every step of the proof is justified.
