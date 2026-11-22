{"id": "layer-17", "title": "The class 1 modulo 210, outside 0 and 1 modulo 17", "rests_on_open": false, "verdict": "pass", "reason": "Step 1's covering and all fifteen divisor-pair identities check exactly (600 covering cases, 45,000 triple checks, hand verification of each divisibility), and the Lean theorem `layer_17` literally states the proposition non-vacuously.", "usd": 0.9029, "seconds": 55, "error": ""}
---
**Referee report: `blueprint/layer-17.md`**

**The statement, in my words.** Every integer n ≥ 2 with n ≡ 1 (mod 210) and n mod 17 ∉ {0, 1} admits positive integers x, y, z with 5xyz = n(yz + xz + xy), i.e. 5/n = 1/x + 1/y + 1/z.

**Lean read-back.** `layer_17 (n : Nat) (hn : 2 ≤ n) (h210 : n % 210 = 1) (h0 : n % 17 ≠ 0) (h1 : n % 17 ≠ 1) : Solvable n` in `lean/FiveOverN/Layer17.lean`.
- It is literally the statement; `Solvable` is the given definition with x, y, z > 0.
- It is not vacuous: n = 211 satisfies the hypotheses (211 mod 17 = 7).
- The fifteen `mod_M_r` theorems have exactly the form PROBLEM.md asks for, with the M and r the blueprint lists.
- Each gives an explicit triple (by `omega`/`grind`); `layer_17` dispatches on n mod 17 with `omega`.
- A grep for `sorry`, `axiom` and `native_decide` over `lean/FiveOverN/*.lean` finds nothing.
- I did not run `lake build`; that the project builds is taken as given, as permitted.

**Attempts to break it (exact integer arithmetic, `python3 -c`).**
- Step 1: I checked all 600 values of n ≡ 1 (mod 210) below 210·17·40 with n mod 17 ∉ {0, 1}. Each lies in the class the table assigns to k = n mod 17. For every row, r ≡ k (mod 17), r ≡ 1 (mod m), M = 17m and m | 210. No failure.
- Step 2: for each of the fifteen classes and t = 0..2999 (45,000 cases), I checked 5x = n + a, the evenness of the three halved products, x, y, z > 0, and 5xyz = n(yz + xz + xy) for the triples of the summary table. No failure. The identities are polynomial in t of degree at most 6, so 3000 points settle them for all t.
- Boundary t = 0 (n = r, smallest are 16, 46, 76): covered above; x, d₁, d₂ > 0 in every class since all constant terms are positive.
- Even n in the odd-modulus classes (e.g. n = 16 gives 1/10 + 1/80 + 1/5 = 5/16): correct.
- Lean parity table (316 mod 595, 46 mod 85, 16 mod 85): I substituted t = 2u and t = 2u+1 by hand; all six rows for n, x, s agree with the blueprint's formulas.

**The proof, step by step.**
1. Step 1. The residues 2..16 exhaust n mod 17 once 0 and 1 are excluded. Each m ∈ {5, 10, 15, 30, 35, 70, 210} divides 210, so n ≡ 1 (mod m), and gcd(m, 17) = 1. Then 17 | n − r and m | n − r give 17m | n − r. All fifteen rows of written-out arithmetic are correct.
2. Step 2 preliminaries. From 0 < r < M and n ≥ 2 one gets t ≥ 0. The hypotheses of [[divisor-pair]] (n, a positive; 5x = n + a; d₁, d₂ positive divisors of nx; a | d₁ + d₂) are established in each class.
3. Divisibility claims, checked by hand for each class:
   - d₁ = t+1 (or t+4) divides x; d₂ = 17n or 51n divides nx because 17 | x or 51 | x (classes 121, 241, 481, 91, 211, 111, 151).
   - d₂ = nx/7 with 7 | x (701, 421, 316).
   - d₂ = 6 with x = 6(119t + 95) (2731).
   - d₁ = x/2 and d₂ = 2 (1051).
   - d₁ = 1 and d₂ = 17 with 17 | x (76).
   - d ∈ {n, x, nx} (46, 16).
4. Sums d₁ + d₂ = a·s. All products are verified, including:
   - 49·59 = 2891, 14·929 = 13006, 29·299 = 8671, 19·9 = 171, 119·23 = 2737;
   - the two quadratic expansions for 701 and 421;
   - n + 7 = 17(35t + 19), 1 + x = 17(t + 1), 1 + n = 17(5t + 1).
5. The three parity arguments (316, 46, 16) are complete two-case arguments and correct.
6. The resulting y, z match the summary table and the Lean triples.

Every step holds; I found no gap. The scope matches: the proof covers all n ≥ 2 in the stated set, with no computation standing in for a universal claim.

**Remarks that do not affect the verdict.**
- The closing Notes sentence, that the layers together leave the primes ≡ 1 (mod 278460), is a claim about other statements and outside this one. I only confirmed 16380·17 = 278460.
- The Notes remark "the other classes get by with a ≤ 299" is consistent with the table.

REASON: Step 1's covering and all fifteen divisor-pair identities check exactly (600 covering cases, 45,000 triple checks, hand verification of each divisibility), and the Lean theorem `layer_17` literally states the proposition non-vacuously.
VERDICT: pass
