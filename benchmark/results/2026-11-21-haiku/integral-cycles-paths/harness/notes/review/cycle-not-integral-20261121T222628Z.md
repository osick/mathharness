# Referee report: cycle-not-integral

## Statement in my words

For n = 5 or n >= 7, the number lambda = 2cos(2pi/n) is an eigenvalue of the adjacency matrix of the cycle C_n, and lambda is not an integer. Consequently C_n is not integral. No hypotheses beyond n being in {5} or {7, 8, 9, ...}. The eigenvalue fact is taken from the dependency `cycle-eigenvalues` (characteristic polynomial of C_n is the product over j=0..n-1 of (x - 2cos(2pi j/n)), valid for n >= 3).

## Attempts to break it

1. Small cases by direct computation. n = 5: 2cos(72 deg) = (sqrt5 - 1)/2 = 0.618..., not an integer. n = 7: 2cos(2pi/7) = 1.247..., not an integer. n = 8: 2cos(pi/4) = 1.414..., not an integer. n = 9: 2cos(40 deg) = 1.532..., not an integer. All consistent with the claim. Outcome: no counterexample.
2. Boundary and degenerate cases. The excluded values are n = 3, 4, 6. For n = 3, 2cos(2pi/3) = -1 (integer); n = 4, 2cos(pi/2) = 0 (integer); n = 6, 2cos(pi/3) = 1 (integer). So the exclusion of exactly these n is exactly what is needed, and the hypothesis n = 5 or n >= 7 is not too weak: no n in the excluded set is wrongly included. Outcome: no counterexample; the boundary is sharp and matches the statement.
3. Inequality check for n >= 7. 2pi/7 < pi/3 since 2/7 < 1/3 (6 < 7). Then cos(2pi/n) > cos(pi/3) = 1/2 because cos is strictly decreasing on (0, pi) and 0 < 2pi/n < pi/3. And cos(2pi/n) < 1 because 0 < 2pi/n < pi. Hence 1 < lambda < 2. Outcome: holds.
4. Inequality check for n = 5. 2pi/5 lies in (pi/3, pi/2) since 1/3 < 2/5 < 1/2. On that interval cos lies in (0, 1/2), so lambda = 2cos(2pi/5) lies in (0, 1). Outcome: holds.

No attempt refutes the statement.

## The proof, step by step

Step 1 (eigenvalue). By `cycle-eigenvalues` with j = 1 and n >= 3, 2cos(2pi/n) is an eigenvalue of C_n. The dependency is cited exactly as stated, and its hypothesis n >= 3 holds for n = 5 and n >= 7. Its status is "claimed, not solid yet"; I checked its content independently and it is the standard circulant-graph spectrum (the adjacency matrix of C_n is circulant with eigenvalues omega^j + omega^{-j} for omega a primitive n-th root of unity), so the dependency is mathematically correct as stated. I treat its use here as justified. This is the only point where a reader could object, and it is an objection to the dependency's status, not to this proof's logic.

Step 2 (n = 5). 2pi/5 is strictly between pi/3 and pi/2. On (pi/3, pi/2) the cosine is strictly between 0 and 1/2, so 0 < lambda < 1. No integer lies in the open interval (0, 1), so lambda is not an integer. Justified.

Step 3 (n >= 7). 0 < 2pi/n <= 2pi/7 < pi/3. Cosine is strictly decreasing on (0, pi), so cos(2pi/n) > cos(pi/3) = 1/2, giving lambda > 1. Also 0 < 2pi/n < pi gives cos(2pi/n) < 1, so lambda < 2. Hence 1 < lambda < 2 and lambda is not an integer. Justified.

Step 4 (conclusion). In both cases C_n has a non-integer eigenvalue, so C_n is not integral by the definition (integral means every eigenvalue is an integer). Justified.

Scope check. The proof covers every n in the stated set, uniformly for n >= 7 via a bound valid for all such n, and handles n = 5 separately. It proves exactly the statement as written, with no enumeration or special-casing beyond n = 5.

## Verdict

pass

I tried to break the statement with small cases, boundary cases (n = 3, 4, 6 correctly excluded), and both inequality chains; none failed. Every step is justified from the cited dependency `cycle-eigenvalues` and elementary facts about cosine.
