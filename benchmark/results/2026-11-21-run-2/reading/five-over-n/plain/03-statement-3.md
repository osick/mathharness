{"id": "Statement 3", "title": "For prime n every solution is Type I or II", "rests_on_open": null, "verdict": "pass", "reason": "Every step of the two-case divisibility argument checks out by hand, the cases are exhaustive, the resulting triples and equations match Statements 1 and 2 exactly, and exhaustive computation over all solutions for primes below 1500 found no counterexample.", "usd": 1.2668, "seconds": 352, "error": ""}
---
**Referee report: Statement 3 (result.md, lines 121–150)**

**The statement in my words.** Let n be a prime other than 5 and let x, y, z be positive integers with 5/n = 1/x + 1/y + 1/z. Then, up to order, one of two things holds:
- **Type II:** (x, y, z) = (wYZ, nwhY, nwhZ) for positive integers w, Y, Z, h, k with Y + Z = hk and n + k = 5wYZ (the triple of Statement 1).
- **Type I:** (x, y, z) = (whX, whY, nwXY) for positive integers w, X, Y, h, k with X + Y = hk and nk + 1 = 5wXY (the triple of Statement 2).

It is a paper proof; no Lean theorem is involved, and it cites only the shapes of the triples in Statements 1 and 2.

**Attempts to break it.**
- **Exhaustive search, primes below 400.** I enumerated every solution x ≤ y ≤ z for every prime n < 400, n ≠ 5 (2024 solutions). For each I searched all 6 orderings and all divisor splittings for Type I or Type II parameters, without using the proof's construction. Every solution has a representation; no counterexample.
- **The test is not vacuous.** The same checker rejects solutions once a hypothesis is dropped:
  - n = 4: (1, 6, 12) is neither type.
  - n = 5: all three solutions (2,3,6), (2,4,4), (3,3,3) are rejected.
  - n = 6, 10, 20, 21, 30: every solution is rejected.
  
  So both "prime" and "n ≠ 5" are needed, and both are stated.
- **Boundary cases by hand.**
  - n = 2: the only solution is (1,1,2), Type I with w = X = Y = h = 1, k = 2.
  - n = 3: (1,2,6) is Type I with w = 1, X = 1, Y = 2, h = 1, k = 3; (1,3,3) is Type II with w = Y = Z = h = 1, k = 2.
- **Replay of the proof, primes below 1500.** For every solution (7944 in Case I, 2819 in Case II) I asserted each step in turn: n divides one or two of the variables, equations (1)–(6), each claimed divisibility, positivity of all five parameters, the two final equations and the final triple. No assertion failed.
- **Enumerator check.** A separate integer-only count agrees with the enumerator for n = 2, 3, 7, 11, 13.

**The proof, step by step.**
1. 5xyz = n(xy + yz + zx) and n ∤ 5, so the prime n divides xyz and hence one of x, y, z. Holds.
2. n does not divide all three, since otherwise 5 = 1/x' + 1/y' + 1/z' ≤ 3. Holds, so exactly one or exactly two are divisible by n and the two cases are exhaustive.
3. **Case II** (y = ny', z = nz', n ∤ x).
   - Dividing by n² gives (1): 5xy'z' = x(y' + z') + ny'z'. Checked.
   - With g = gcd(y', z'), dividing by g gives (2): 5xgYZ = x(Y + Z) + ngYZ. Checked.
   - x(Y + Z) = YZ(5xg − ng), and gcd(YZ, Y + Z) = 1 because gcd(Y, Z) = 1, so YZ | x and x = wYZ.
   - (3): 5wgYZ = w(Y + Z) + ng, so w | ng. Since w | x and n ∤ x, gcd(w, n) = 1 and w | g; write g = wh.
   - Then 5whYZ = (Y + Z) + nh, so h | Y + Z; with Y + Z = hk this gives 5wYZ = k + n.
   - The triple is (wYZ, nwhY, nwhZ), exactly that of Statement 1, with w, h ≥ 1 and k ≥ 1 because Y + Z ≥ 2. Every step holds.
4. **Case I** (z = nz', n ∤ x, n ∤ y).
   - (4): 5xyz' = xy + nz'(x + y). Checked.
   - With g = gcd(x, y), (5): 5gXYz' = gXY + nz'(X + Y). Checked.
   - nz'(X + Y) = gXY(5z' − 1); gcd(XY, X + Y) = 1 and gcd(XY, n) = 1 (X | x, Y | y), so XY | z' and z' = wXY.
   - (6): 5gwXY = g + nw(X + Y), so w | g; write g = wh.
   - Then 5whXY = h + n(X + Y), so h | n(X + Y). Since h | g | x and n ∤ x, h | X + Y; with X + Y = hk this gives 5wXY = 1 + nk.
   - The triple is (whX, whY, nwXY), exactly that of Statement 2, with all parameters positive. Every step holds.
5. **Scope.** The proof covers every prime n ≠ 5 (including 2 and 3) and every solution. Primality is used exactly where claimed: in step 1, for gcd(w, n) = 1, for gcd(XY, n) = 1 and for n ∤ h. The statement claims neither uniqueness of the parameters nor exclusivity of the two types, and the proof does not need them.

**Minor remarks (not gaps).** "gcd(w, n) = 1" silently uses w | x, and "gcd(YZ, Y + Z) = 1" is left as a one-line exercise; both are immediate.

REASON: Every step of the two-case divisibility argument checks out by hand, the cases are exhaustive, the resulting triples and equations match Statements 1 and 2 exactly, and exhaustive computation over all solutions for primes below 1500 found no counterexample.
VERDICT: pass
