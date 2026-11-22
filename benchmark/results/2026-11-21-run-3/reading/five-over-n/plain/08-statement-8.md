{"id": "Statement 8", "title": "Family K: divisors d₁, d₂ of nx", "rests_on_open": null, "verdict": "pass", "reason": "Statement 8 is a direct instantiation of Statement 1 (Lean `key`), whose four hypotheses follow immediately from the divisibility assumptions, and an exhaustive check of 4800 small instances including n = 1 found no counterexample.", "usd": 0.581, "seconds": 29, "error": ""}
---
**Referee report — Statement 8 (family K), `result.md` line 181**

**The statement in my words.** Let n ≥ 1 (section convention) and a ≥ 1 with 5 | n + a. Put x = (n + a)/5. If nx has two divisors d₁, d₂ (positive, possibly equal) with a | d₁ + d₂, then there are positive integers x, y, z with 5/n = 1/x + 1/y + 1/z.

**Attempts to refute.**
- Exhaustive check over 1 ≤ n ≤ 40, 1 ≤ a ≤ 30 with 5 | n + a, and all ordered pairs of divisors (d₁, d₂) of nx with a | d₁ + d₂: 4800 hypothesis instances. In each, the triple (x, s·nx/d₁, s·nx/d₂) with s = (d₁ + d₂)/a satisfied both the exact rational identity and `5xyz = n(yz + xz + xy)`. No failure.
- Boundary n = 1: 1 is not solvable (Lean: `not_solvable_one`), so the hypotheses must be unsatisfiable there. They are in the range tested (e.g. a = 4, x = 1: d₁ + d₂ = 2, and 4 ∤ 2; a = 9, x = 2: sums 2, 3, 4, none divisible by 9). The n = 1 cases were inside the 4800-instance run without a violation, so no contradiction.
- Boundary d₁ = d₂ and a = d₁ + d₂ (s = 1): covered by the enumeration, fine.
- Degenerate readings: a ≥ 1 and n ≥ 1 give n + a ≥ 5 (as a positive multiple of 5), so x ≥ 1 and nx ≥ 1. Hence "divisor of nx" is unambiguous and forces d₁, d₂ ≥ 1; no 0-divides-0 loophole.

**The cited result, read back.** Statement 1 is Lean `FiveOverN.key` (`lean/FiveOverN/Key.lean:7`):
`(n x a s d1 d2 u v : Nat) (0 < n) (5*x = n + a) (a*s = d1 + d2) (n*x = d1*u) (n*x = d2*v) : Solvable n`.
- It is not vacuous: n = 2, x = 1, a = 3, s = 1, d₁ = 1, d₂ = 2, u = 2, v = 1 satisfies it and gives 5/2 = 1 + 1/2 + 1.
- Its conclusion is exactly `Solvable n` as defined in PROBLEM.md, with positivity of all three entries.
- It needs no positivity hypothesis on a, s, d₁, d₂, u, v; the paper proof of Statement 1 derives these too.

**The proof, step by step.** The proof is one line: "Statement 1 with s = (d₁ + d₂)/a, u = nx/d₁, v = nx/d₂." Checking the four hypotheses of Statement 1:
1. 5x = n + a: holds because 5 | n + a and x is defined as the quotient.
2. a·s = d₁ + d₂: holds because a | d₁ + d₂ and a ≥ 1, so s is a natural number.
3. n·x = d₁·u: holds because d₁ | nx and d₁ ≥ 1, so u is a natural number.
4. n·x = d₂·v: same as step 3.
5. n ≥ 1: section convention ("In each statement n ≥ 1").

All hypotheses are met, and Statement 1 yields the solution (x, su, sv) in positive integers. Every step holds, and the proof covers every object the statement quantifies over. No "clearly" or "similarly" is involved.

**Remarks (not gaps).**
- The preamble says Statements 5–9 are "in addition checked by Lean". There is no Lean theorem stating Statement 8 in its general divisor form. `Families.lean` has `famIk` (Statement 9(c), (d)), which calls `key` directly, and the header of that file lists only Statements 5, 6, 9(a), 15, 16. This does not affect the verdict: Statement 8 is a direct instantiation of `key`, and the paper proof is complete on its own. The bookkeeping sentence is slightly generous, though.
- "Divisors" implicitly means positive divisors; as shown above this is forced, so there is no missing hypothesis.
- The hypothesis a ≥ 1 is not needed (a = 0 would make a | d₁ + d₂ impossible), but it is harmless.

REASON: Statement 8 is a direct instantiation of Statement 1 (Lean `key`), whose four hypotheses follow immediately from the divisibility assumptions, and an exhaustive check of 4800 small instances including n = 1 found no counterexample.
VERDICT: pass
