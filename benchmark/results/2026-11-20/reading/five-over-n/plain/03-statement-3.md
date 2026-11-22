{"id": "Statement 3", "title": "For primes, (A) and (B) give every solution", "rests_on_open": null, "verdict": "pass", "reason": "Every step of the proof is a short verifiable divisibility argument valid for all primes p ≠ 5, and exhaustive checks (1132 solutions for p ≤ 260, 5029 proof traces for p ≤ 330) found no counterexample.", "usd": 1.2107, "seconds": 88, "error": ""}
---
Both checks are finished (exhaustive enumeration and a step-by-step trace of the proof); here is the report.

## Referee report: Statement 3 (`result.md`, lines 98–124)

**The statement in my words.** Let p be a prime other than 5, and let x, y, z be positive integers with 5/p = 1/x + 1/y + 1/z. Then, after reordering x, y, z, there are positive integers e, f, w, t such that either

- (A) 5efwt = pt + e + f and (x, y, z) = (efw, pfwt, pewt), or
- (B) 5efwt = p(t + f) + e and (x, y, z) = (efw, pfwt, ewt).

The statement rests on a paper proof only. `lean/FiveOverN/Basic.lean` contains `solvable_A`, `solvable_B`, `solvable_B1`, `solvable_A3` and `Solvable.mul`, and none of these is the converse direction, so there is no Lean theorem to read back.

**Attempts to break it.**

1. Exhaustive enumeration of all solutions x ≤ y ≤ z for every prime p ≤ 260, p ≠ 5 (53 primes, 1132 solutions). For each solution I tried all orderings and all factorisations x = e·f·w and tested (A) and (B) in exact integers. Every solution has a representation: 304 only as (A), 828 only as (B), none without one.
2. Small primes by hand and machine:
   - p = 2: the only solution (1, 1, 2) is (B) with (e, f, w, t) = (1, 1, 1, 1), since 5 = 2·2 + 1.
   - p = 3: (1, 3, 3) is (A) with (1, 1, 1, 1); (1, 2, 6) is (B) with (1, 2, 1, 1).
3. The hypothesis p ≠ 5 is necessary and is in the statement: for p = 5 none of (2, 3, 6), (2, 4, 4), (3, 3, 3) has a representation, because both forms need a coordinate divisible by p.
4. Trace of the proof itself for all primes p ≤ 330, p ≠ 5: for every solution and every choice of a coordinate x prime to p (5029 ordered choices) I asserted each intermediate claim and the final letters. No assertion failed; 755 traces ended in case (A), 4274 in case (B), and no solution had all three coordinates divisible by p.

**The proof, step by step.**

- *Not all of x, y, z are divisible by p.* If x = px₁, y = py₁, z = pz₁, then 5 = 1/x₁ + 1/y₁ + 1/z₁ ≤ 3. Holds. So after a permutation p ∤ x.
- *a := 5x − p > 0 and 1/y + 1/z = a/(px).* 1/x < 5/p strictly because 1/y + 1/z > 0, and 5/p − 1/x = (5x − p)/(px). Holds.
- *Equation (\*).* With g = gcd(y, z), y = gy′, z = gz′: (y′ + z′)/(gy′z′) = a/(px), which cross-multiplies to a·g·y′z′ = p·x·(y′ + z′). Holds.
- *gcd(a, px) = 1.* gcd(5x − p, p) = gcd(5x, p) = 1 because p is prime, p ≠ 5 and p ∤ x. gcd(5x − p, x) = gcd(p, x) = 1. Holds; this is where p ≠ 5 and primality are used.
- *a | y′ + z′.* From (\*), a divides px(y′ + z′) and is coprime to px. So t = (y′ + z′)/a is a positive integer, and dividing (\*) by a gives gy′z′ = pxt. Holds.
- *y′z′ | px.* gcd(y′, z′) = 1 gives gcd(y′z′, y′ + z′) = 1, and y′z′ divides px(y′ + z′) by (\*). Holds. Since y′, z′ are coprime, p divides at most one of them.
- *Case p ∤ y′z′.* Then y′z′ | x. With f = y′, e = z′, w = x/(ef): g = pxt/(ef) = pwt, so y = pfwt, z = pewt, x = efw. Further 5efwt = 5xt = (p + a)t = pt + y′ + z′ = pt + e + f. This is (A), all letters ≥ 1. Holds.
- *Case p | y′* (p | z′ after swapping y and z, which is a permutation). With y′ = pf, e = z′: pfe | px gives ef | x, w = x/(ef), g = pxt/(pfe) = wt, so y = pfwt, z = ewt, x = efw. Further 5efwt = (p + a)t = pt + pf + e = p(t + f) + e. This is (B), all letters ≥ 1. Holds.

The cases are exhaustive, and the two permutations used (choosing x, then possibly swapping y and z) compose to one permutation, as the statement allows.

**Scope.** The proof covers every prime p ≠ 5, including p = 2 and p = 3, and every solution; nothing is delegated to computation. The closing remark ("p ≠ 5 is solvable iff (A) or (B) has a solution") follows from this statement together with the cited Statements 1 and 2.

**Cosmetic.** The section title says "for primes" while the statement correctly excludes p = 5; the title is loose, the statement is not.

REASON: Every step of the proof is a short verifiable divisibility argument valid for all primes p ≠ 5, and exhaustive checks (1132 solutions for p ≤ 260, 5029 proof traces for p ≤ 330) found no counterexample.
VERDICT: pass
