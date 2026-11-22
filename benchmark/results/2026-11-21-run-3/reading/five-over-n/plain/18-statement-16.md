{"id": "Statement 16", "title": "One equation per type characterises solvable primes", "rests_on_open": null, "verdict": "pass", "reason": "Both identities check by direct expansion and match the Lean theorems, the converse follows from Statement 10 by multiplying by `c`, the divisor reformulation is a correct rewriting in both directions, and neither the folder's check nor my own found a counterexample.", "usd": 0.7876, "seconds": 48, "error": ""}
---
**Referee report — Statement 16 (one equation per type)**

**The statement in my words.** Let `n ≥ 1`.
- (II) If `a, b, c, d ≥ 1` and `5abcd = a + b + cn`, then `(abd, acdn, bcdn)` satisfies `5xyz = n(yz + xz + xy)`.
- (I) If `a, b, c, d ≥ 1` and `5abcd = c + (a + b)n`, then `(abdn, acd, bcd)` does.
- Converse: a solvable prime `n ≠ 5` admits positive `a, b, c, d` satisfying one of the two equations.
- Reformulation: a prime `n ≠ 5` is solvable iff some `a, b ≥ 1` make `an + b` or `(a + b)n` have a positive divisor `≡ −1 (mod 5ab)`.

**Attempts to break it.**
- I ran `py/check16.py 200`: 45 primes checked, 0 mismatches between brute force and the one-equation search.
- I ran my own check of the divisor reformulation (not the four-variable form) for all `1 ≤ n < 400`, with `a, b < 12`. Every witness found, for prime or composite `n`, rebuilt to an exact solution of `5xyz = n(yz + xz + xy)`. For primes `n ≠ 5`, brute-force solvability and existence of a witness agreed in every case (0 mismatches).
- Boundary `n = 1`: not solvable, and no divisor witness exists for `a, b < 30`, consistent with the "if" part holding for all `n ≥ 1`.
- Boundary `n = 2`: `a = b = c = d = 1` gives `5 = 1 + 2·2` (type I), solution `(2, 1, 1)`, and indeed `5/2 = 1/2 + 1 + 1`.
- Excluded case `n = 5`: solvable via `(2, 3, 6)`, but no witness with `a, b < 30`; this suggests the exclusion is needed and does not contradict the statement.

**Lean read-back.**
- `typeII (n a b c d) (0<n) (0<b) (0<c) (0<d) (5*a*b*c*d = c*n + b + a) : Solvable n`, with witness `(abd, acdn, bcdn)`. It derives `a > 0` itself, so it is slightly stronger than (II). It is not vacuous: `n = 3, a = b = c = d = 1` gives `5 = 5`.
- `typeI (n a b c d) (0<n) (0<a) (0<b) (5*a*b*c*d = c + (a+b)*n) : Solvable n`, with witness `(abdn, acd, bcd)`. It derives `c, d > 0`.
- Both match the "if" part exactly, with the same triples as the write-up. The converse and the reformulation are not in Lean, as the write-up says, so I checked them by hand.

**The proof, step by step.**
1. (II): `yz + xz + xy = abcd²n(cn + b + a)`. Multiplying by `n` and using the hypothesis gives `abcd²n²·5abcd = 5·abd·acdn·bcdn`. Positivity is clear. Holds.
2. (I): `yz + xz + xy = abcd²(c + bn + an)`. Multiplying by `n` gives `n·abcd²·5abcd = 5·abdn·acd·bcd`. Holds.
3. Converse: Statement 10 (taken as given, hypotheses "`n ≠ 5` prime, positive solution" met) yields `a, …, e ≥ 1` with `ce = a + b` and either `5abd = n + e` or `5abd = ne + 1`. Multiplying by `c` and substituting `ce = a + b` gives `5abcd = cn + a + b`, respectively `5abcd = (a + b)n + c`. Holds; `a, b, c, d` are positive as Statement 10 delivers them.
4. Reformulation, "only if": the type II equation is `a(5bcd − 1) = cn + b`, so `cn + b` has the positive divisor `5bcd − 1 ≡ −1 (mod 5bc)`, with the pair `(c, b)` playing `(a, b)`. The type I equation is `c(5abd − 1) = (a + b)n`, so `(a + b)n` has the divisor `5abd − 1 ≡ −1 (mod 5ab)`. Holds.
5. Reformulation, "if": a positive `m ≡ −1 (mod 5ab)` equals `5abd − 1` with `d ≥ 1`, since `5ab ≥ 5`. If `m | an + b`, the cofactor `A ≥ 1` satisfies `A(5abd − 1) = an + b`, i.e. `5Aabd = A + b + an`, which is type II with `(a, b, c, d) := (A, b, a, d)`; step 1 applies. If `m | (a + b)n`, the cofactor `c ≥ 1` gives type I; step 2 applies. Holds, and for every `n ≥ 1`, not only primes.

**Scope.** The "if" direction is proved for all `n ≥ 1`. The "only if" direction is claimed only for primes `n ≠ 5`, exactly the hypothesis of Statement 10. "Equivalently" is justified by steps 4 and 5. The computation over primes below 200 is offered as a check, not as proof, and nothing rests on it.

**Minor remarks (not gaps).**
- The proof of (II) writes the common factor as `abcd²n`; this is correct (`yz = abc²d²n²`, `xz = ab²cd²n`, `xy = a²bcd²n`).
- The header's "Lean: … for the 'if' part" correctly limits what Lean certifies.
- The converse depends entirely on Statement 10, whose proof is another referee's job.

REASON: Both identities check by direct expansion and match the Lean theorems, the converse follows from Statement 10 by multiplying by `c`, the divisor reformulation is a correct rewriting in both directions, and neither the folder's check nor my own found a counterexample.
VERDICT: pass
