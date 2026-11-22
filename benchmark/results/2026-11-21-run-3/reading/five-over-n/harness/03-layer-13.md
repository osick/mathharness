{"id": "layer-13", "title": "The class 1 modulo 210, outside 0 and 1 modulo 13", "rests_on_open": false, "verdict": "pass", "reason": "Every step holds — the eleven-class case split on n mod 13 is exhaustive by the Chinese remainder theorem, each class's explicit triple satisfies the divisor-pair hypotheses identically in t ≥ 0, the Lean theorem `layer_13` literally states the proposition, and exact computation found no counterexample.", "usd": 0.6421, "seconds": 36, "error": ""}
---
**Referee report: `blueprint/layer-13.md`**

**The statement, in my words.** Every integer n ≥ 2 with n ≡ 1 (mod 210) and n mod 13 ∉ {0, 1} admits positive integers x, y, z with 5xyz = n(yz + xz + xy), i.e. 5/n = 1/x + 1/y + 1/z.

**Attempts to break it.**
- Coverage (Step 1): I enumerated every n ≡ 1 (mod 210) below 3,000,000 with n mod 13 ∉ {0, 1} and looked for one lying in none of the eleven classes. There is none.
- Identities (Step 2): for each of the eleven classes and t = 0..2999 (33,000 cases), I computed x, s, y, z from the summary table with exact integer arithmetic. In every case 5x = n + a, x, y, z > 0 and 5xyz = n(yz + xz + xy).
- Boundary t = 0: the smallest members (41, 81, 56, 421, 331, 111, 151, 61, 36, 271, 51) all pass, including the class 36 mod 65, where x = 13(t+2) and a = 94 > M.
- Vacuity: the hypotheses are satisfiable (for example n = 211 has 211 mod 13 = 3 and lies in 81 mod 130), so the statement is not empty.

**Lean read-back.**
- `layer_13 (n : Nat) (hn : 2 ≤ n) (h210 : n % 210 = 1) (h0 : n % 13 ≠ 0) (h1 : n % 13 ≠ 1) : Solvable n` is literally the statement.
- `Solvable` is the given definition: ∃ x y z, all positive, with 5·x·y·z = n·(yz + xz + xy). Natural-number subtraction and division do not appear, so there is no truncation trap.
- The eleven `mod_M_r` theorems have exactly the form `(n : Nat) (hn : 2 ≤ n) (h : n % M = r) : Solvable n`, with M and r matching the blueprint's list.
- `Layer13.lean` is imported by `lean/FiveOverN.lean`, and a grep of `lean/` for `sorry`, `axiom` and `native_decide` finds nothing.
- I did not rebuild the project; that it builds is taken as given.

**The proof, step by step.**
- Step 1. Each of 5, 10, 15, 30, 35 divides 210 and is coprime to 13, so n ≡ 1 (mod m) for each. With k = n mod 13 ∈ {2, …, 12}, the table gives r ≡ k (mod 13) and r ≡ 1 (mod m). I checked all 22 written-out decompositions (e.g. 421 = 32·13 + 5 = 12·35 + 1, 331 = 25·13 + 6 = 11·30 + 1). Then 13 | n − r and m | n − r give 13m | n − r by coprimality. All eleven values of k are covered and the moduli 13m match the stated classes. Holds.
- Step 2, preliminaries. From n = Mt + r with 0 < r < M and n > 0 one gets t ≥ 0; in all eleven classes r < M. Holds.
- Step 2, use of [[divisor-pair]]. Its hypotheses are: n and a positive, 5x = n + a, d₁ and d₂ positive divisors of nx, and a | d₁ + d₂. For each class I checked:
  - 5x = n + a (e.g. 5·13(t+2) = 65t + 130 = (65t + 36) + 94);
  - the divisibility claims: t+1 or t+2 divides x; 13n or 26n divides nx because 13 or 26 divides x; 2n and 2 divide nx because x is even; 1, x and n trivially; 13 | x;
  - the sum factorisations: 1691 = 89·19, 534 = 89·6, 3381 = 49·69, 2107 = 49·43, 846 = 9·94, 729 = 9·81, 5916 = 34·174, 5474 = 34·161, 780t + 663 = 39(20t + 17), 1444 = 19·76, 1587 = 69·23, 470 = 94·5, 390t + 273 = 39(10t + 7), and 1 + (39t + 38) = 39(t + 1).
  
  All are correct. The displayed y and z agree with the lemma's formulas and with the summary table, which the numeric check confirms independently.
- Conclusion. Steps 1 and 2 together give the statement for all n it quantifies over. The proof does not rely on the computation: the algebra is polynomial in t and complete on its own, and the Lean theorem confirms it independently.

**Minor remarks (not gaps).**
- The Notes' closing claim about what the layers jointly leave (primes ≡ 1 mod 16380) is outside the statement and was not refereed.
- The Lean proofs give the triples directly rather than through the divisor-pair lemma; the blueprint says so.

REASON: Every step holds — the eleven-class case split on n mod 13 is exhaustive by the Chinese remainder theorem, each class's explicit triple satisfies the divisor-pair hypotheses identically in t ≥ 0, the Lean theorem `layer_13` literally states the proposition, and exact computation found no counterexample.
VERDICT: pass
