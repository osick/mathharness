{"id": "multiples", "title": "A multiple of a solvable number is solvable", "rests_on_open": false, "verdict": "pass", "reason": "The scaled triple (mx, my, mz) satisfies the defining equation for mn by a direct identity that I verified by hand and by computation, the proof covers all n and all m ≥ 1, and the Lean theorem `FiveOverN.Solvable.mul_left` states exactly the same thing non-vacuously.", "usd": 0.6498, "seconds": 48, "error": ""}
---
**Referee report: `blueprint/multiples.md` ("A multiple of a solvable number is solvable")**

**The statement, in my words.** Let n be a natural number for which positive integers x, y, z exist with 5xyz = n(yz + xz + xy) (the definition in `[[solvable]]`, identical to `Solvable` in `lean/FiveOverN/Solvable.lean`). Then for every integer m ≥ 1 the number mn has such a triple too. The quantifiers are: all natural n, all positive m.

**Attempts to break it.**
- **Brute force.** For every n in 0..40 I enumerated all triples x ≤ y ≤ z ≤ 60 satisfying the equation; 33 values of n have one. For each triple and each m in 1..12 I checked that (mx, my, mz) is positive and satisfies the equation for mn: 2952 scaled triples, 0 failures.
- **n = 0 and n = 1.** Neither has a triple (none found up to 60; in general 5xyz > 0 rules out n = 0, and 1/x + 1/y + 1/z ≤ 3 < 5 rules out n = 1). The statement is vacuously true there, not false.
- **m = 0.** Then mn = 0, which is not solvable, so the hypothesis "m positive" is necessary. It is present in both the statement and the Lean theorem (`hm : 0 < m`).
- **m = 1.** Trivial, consistent.
- **The two identities in the displayed chain.** 5(mx)(my)(mz) = m³·5xyz and m³(yz + xz + xy) = m((my)(mz) + (mx)(mz) + (mx)(my)) both held on 200000 random 4-tuples with entries up to 10⁹, and I expanded both by hand.
- **Term order.** The definition's bracket for the triple (X, Y, Z) is YZ + XZ + XY; with (mx, my, mz) this is exactly the bracket the proof writes.

**Lean read-back.** `lean/FiveOverN/Families.lean:62`:

`theorem Solvable.mul_left {n : Nat} (m : Nat) (hm : 0 < m) (h : Solvable n) : Solvable (m * n)`

- It sits in namespace `FiveOverN`, so its full name is `FiveOverN.Solvable.mul_left`, as the blueprint header says.
- `Families.lean` is imported by `lean/FiveOverN.lean`.
- It asserts literally the blueprint sentence: n any `Nat`, m > 0, `Solvable n` implies `Solvable (m * n)`. There are no extra hypotheses and none are missing.
- It is not vacuous: `Solvable 2` holds with (1, 1, 2), since 5·1·1·2 = 10 = 2·(2 + 2 + 1), and the lemma is applied to concrete witnesses elsewhere (e.g. `Classes.lean:16`).
- The Lean proof uses the same witness (m·x, m·y, m·z) as the prose proof, with positivity by `Nat.mul_pos` and the equation by `grind`.
- I did not rebuild the project; that it builds is given.

**The proof, step by step.**
1. Take positive x, y, z with 5xyz = n(yz + xz + xy). This is exactly the hypothesis "n solvable".
2. mx, my, mz are positive, as products of positive integers; this uses m ≥ 1. Holds.
3. 5·mx·my·mz = m³·5xyz, by commutativity and associativity. Holds.
4. m³·5xyz = m³n(yz + xz + xy), substituting the hypothesis. Holds.
5. m³n(yz + xz + xy) = mn(my·mz + mx·mz + mx·my), because the bracket on the right equals m²(yz + xz + xy). Holds.
6. Steps 2–5 are the definition of solvable for mn with the triple (mx, my, mz). Holds.

Every step is a one-line verification and the proof covers all n and m the statement quantifies over. There is no "clearly" or "similarly" hiding anything, and no cited result beyond the definition.

**Minor remarks, not gaps.**
- The Notes sentence "the conjecture holds for all n ≥ 2 as soon as it holds for all primes" is outside the statement. It is correct: every n ≥ 2 is (n/p)·p for a prime p dividing n, with n/p ≥ 1.
- The statement is vacuous for n = 0 and n = 1; this is harmless and consistent with the Notes of `[[solvable]]`.

REASON: The scaled triple (mx, my, mz) satisfies the defining equation for mn by a direct identity that I verified by hand and by computation, the proof covers all n and all m ≥ 1, and the Lean theorem `FiveOverN.Solvable.mul_left` states exactly the same thing non-vacuously.
VERDICT: pass
