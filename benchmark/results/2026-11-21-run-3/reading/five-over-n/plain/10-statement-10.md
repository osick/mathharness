{"id": "Statement 10", "title": "Shape of all solutions for prime n ≠ 5", "rests_on_open": null, "verdict": "pass", "reason": "Every step of the two-case divisibility argument checks out for all primes n ≠ 5 (including 2 and 3), and an exhaustive check of all 417 solutions for the primes n ≤ 113 found no counterexample.", "usd": 0.6074, "seconds": 42, "error": ""}
---
**Referee report — Statement 10 (shape of all solutions for prime n ≠ 5), `result.md` line 212**

**The statement in my words.** Let n be a prime other than 5 and let x, y, z be positive integers with 5/n = 1/x + 1/y + 1/z. Then, after permuting x, y, z, there are positive integers a, b, c, d, e with ce = a + b and either
- (II) x = abd, y = acdn, z = bcdn, 5abd = n + e, or
- (I) x = abdn, y = acd, z = bcd, 5abd = ne + 1.

It is a paper proof with no Lean theorem and no citation of other statements, so nothing is taken as given.

**Attempts to refute.**
- I enumerated all solutions x ≤ y ≤ z for the 29 primes n ≤ 113 other than 5 (n = 2, 3, 7, …, 113), which gave 417 triples, each verified by 5xyz = n(xy + yz + zx).
- For each triple I searched all permutations and all factorisations for (a, b, c, d, e) of shape (I) or (II). Every one of the 417 has such a representation.
- Boundary primes: n = 2 has only (1, 1, 2); n = 3 has (1, 2, 6) and (1, 3, 3); n = 7 has (2, 5, 70), (2, 6, 21), (2, 7, 14), (3, 3, 21). All fit.
- The test can fail: for n = 5 it rejects exactly (2, 3, 6), (2, 4, 4), (3, 3, 3), as the write-up says, and for composite n = 4, 6, 9 it rejects ten triples, e.g. (1, 6, 12) for n = 4. So both hypotheses, prime and ≠ 5, are needed and are used.

**The proof, step by step.**
1. *n | xyz.* From 5xyz = n(xy + yz + zx) and gcd(n, 5) = 1. Since n is prime, it divides at least one of x, y, z.
2. *Not all three.* If n divides all three, each n/x ≤ 1, so 5 = n/x + n/y + n/z ≤ 3, a contradiction. The cases "exactly two" and "exactly one" are therefore exhaustive.
3. *Case II (y = ny', z = nz', n ∤ x).*
   - The identity (5x − n)y'z' = x(y' + z') is correct.
   - With y' = ga, z' = gb, gcd(a, b) = 1, cancelling g gives (5x − n)·g·ab = x(a + b).
   - gcd(ab, a + b) = 1 gives ab | x; with x = abw, (5x − n)g = w(a + b).
   - With h = gcd(g, w), g = hc, w = hd', gcd(c, d') = 1: (5x − n)c = d'(a + b), so d' | 5x − n.
   - d' | w | x, so d' | n; d' = n is excluded by n ∤ x, hence d' = 1.
   - Then x = abh, y = n·a·c·h, z = n·b·c·h, and e := 5x − n satisfies ce = a + b > 0, so e ≥ 1, and 5abh = n + e. This is (II) with d = h.
4. *Case I (x = nx', n ∤ yz).*
   - The identity (5x' − 1)yz = nx'(y + z) is correct.
   - With y = ga, z = gb: (5x' − 1)·g·ab = nx'(a + b).
   - gcd(ab, a + b) = 1, and gcd(ab, n) = 1 because a | y, b | z and n ∤ yz; so ab | x'.
   - With x' = abw: (5x' − 1)g = nw(a + b). Since w | x', gcd(w, 5x' − 1) = 1, so w | g; put g = wc.
   - Then (5x' − 1)c = n(a + b). Since c | y, gcd(c, n) = 1, so n | 5x' − 1; put 5x' − 1 = ne, with e ≥ 1 because 5x' − 1 ≥ 4.
   - So ce = a + b, 5abw = ne + 1, x = abwn, y = acw, z = bcw. This is (I) with d = w.

Every step holds, and I could justify each in one or two lines. All parameters are positive integers, the reordering is only the choice of which variables carry the factor n, and n = 2 and n = 3 need no separate treatment.

**Remarks that do not affect the verdict.**
- The sentence after the proof ("the solutions are exactly the ones produced by Statements 2 and 3") adds a converse that belongs to those statements; I did not referee it.
- Cases (I) and (II) are not claimed to be mutually exclusive and need not be.

REASON: Every step of the two-case divisibility argument checks out for all primes n ≠ 5 (including 2 and 3), and an exhaustive check of all 417 solutions for the primes n ≤ 113 found no counterexample.
VERDICT: pass
