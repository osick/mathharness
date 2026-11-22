{"id": "outside-residual", "title": "Every n outside the class 1 modulo 278460 is solvable", "rests_on_open": false, "verdict": "pass", "reason": "The case split is exhaustive (all 278460 residues enumerated, only residue 1 uncovered), each case meets the exact hypotheses of the cited statement it invokes, and the CRT steps are correct.", "usd": 0.6488, "seconds": 39, "error": ""}
---
**Referee report: `blueprint/outside-residual.md`**

**The statement, in my words.** Every integer n ≥ 2 with n ≢ 1 (mod 278460), where 278460 = 2²·3²·5·7·13·17, is solvable: there are positive integers x, y, z with 5xyz = n(yz + xz + xy). The statement has no Lean theorem of its own. It is a prose case split resting on six cited statements: `classes-mod-5`, `small-prime-multiples`, `layer-36`, `layer-7`, `layer-13`, `layer-17`.

**Attempts to break it.**
- *Exhaustiveness of the case split.* Every hypothesis in cases 1–6 depends only on n mod 278460, so I enumerated all 278460 residues and assigned each to the first case whose cited hypotheses hold exactly as the cited statements phrase them. Counts were: case 1: 222768; case 2: 41868; case 3: 12672; case 4: 960; case 5: 176; case 6: 15; uncovered: 1, namely the residue 1. The total is 278460 = 4·9·5·7·13·17.
- *Direct search.* A brute-force search for x ≤ y ≤ z found a solution for every n from 2 to 1299, so there is no small counterexample. This range lies below 278461, so it does not touch the excluded class.
- *Boundary cases.* n = 2, 3, 7, 13, 17 fall under case 1 or 2. Residue 0 mod 278460 falls under case 1. n = 1 is excluded by n ≥ 2, and the cited statements all carry the same n ≥ 2 hypothesis.
- *Hypotheses of the cited statements against how they are used.* I read the statement text of each and the matching Lean signatures:
  - `layer_36`: `n % 5 = 1`, `Nat.gcd n 6 = 1`, `n % 36 ≠ 1`.
  - `layer_7`: `n % 10 = 1`, `n % 7 ≠ 0`, `n % 7 ≠ 1`.
  - `layer_13` and `layer_17`: `n % 210 = 1`, residue not 0 or 1 mod 13 (resp. 17).
  - `mod_5_0/2/3/4` and `mod_p_0` for p = 2, 3, 7, 13, 17: the plain residue-class form.
  
  These match the prose statements, none is vacuous, and none has a hidden extra hypothesis. A word-level search of `lean/FiveOverN` found no `sorry`, `native_decide` or `axiom`.

**The proof, step by step.**
1. n ≢ 1 (mod 5): this is exactly the hypothesis of `classes-mod-5`. Holds.
2. n ≡ 1 (mod 5) and one of 2, 3, 7, 13, 17 divides n: `small-prime-multiples` needs only the divisibility. Holds.
3. With n coprime to 2 and 3, gcd(n, 6) = 1; together with n ≡ 1 (mod 5) and n ≢ 1 (mod 36) these are exactly the three hypotheses of `layer-36`. Holds.
4. n ≡ 1 mod 5 and mod 36 gives n ≡ 1 (mod 180) by coprimality, hence mod 10 and mod 30. With 7 ∤ n and n ≢ 1 (mod 7), `layer-7` applies. Holds.
5. n ≡ 1 mod 30 and mod 7 gives n ≡ 1 (mod 210), and mod 180 and mod 7 gives n ≡ 1 (mod 1260). With n ≢ 0, 1 (mod 13), `layer-13` applies. Holds.
6. n ≡ 1 (mod 210) and n ≢ 0, 1 (mod 17): `layer-17` applies. The extra assumption n ≡ 1 (mod 13) is not needed, which is harmless. Holds.
7. n − 1 divisible by 1260, 13 and 17, which are pairwise coprime, gives n ≡ 1 (mod 278460), contradicting the hypothesis. 1260·13·17 = 278460 checks. Holds.

The exhaustiveness paragraph is correct: cases 5, 6, 7 partition the remaining n by the pair (n mod 13 = 1?, n mod 17 = 1?). The enumeration above confirms it independently.

**Remarks that do not affect the verdict.**
- The Notes cite Palamà and Stewart for context only; the proof does not use them, so the fact that Stewart was not fully read is not a gap here.
- The Notes sentence "the classes of primes left are exactly the one class" should be read as "not covered by these six statements", not as a claim that the class is unsolvable. φ(278460) = 55296 is correct (2·6·4·6·12·16).
- The statement itself is not formalised as a single Lean theorem; it is a correct paper deduction from statements that are. Whether those six are proved is, per the brief, another referee's job.

REASON: The case split is exhaustive (all 278460 residues enumerated, only residue 1 uncovered), each case meets the exact hypotheses of the cited statement it invokes, and the CRT steps are correct.
VERDICT: pass
