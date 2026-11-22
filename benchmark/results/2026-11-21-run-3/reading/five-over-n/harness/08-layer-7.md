{"id": "layer-7", "title": "The class 1 modulo 10, outside 0 and 1 modulo 7", "rests_on_open": false, "verdict": "pass", "reason": "Step 1's case split and all five divisor-pair identities check by hand and by exact computation for n < 400000, and the Lean theorem `layer_7` literally asserts the statement non-vacuously.", "usd": 0.6737, "seconds": 42, "error": ""}
---
# Referee report: `blueprint/layer-7.md`

**The statement, in my words.** Every integer n ≥ 2 with n ≡ 1 (mod 10) and n mod 7 ∈ {2, 3, 4, 5, 6} admits positive integers x, y, z with 5xyz = n(yz + xz + xy), i.e. 5/n = 1/x + 1/y + 1/z.

**Attempts to refute.**
- Exact check for 2 ≤ n < 400000: 28571 integers satisfy the hypotheses, and 0 of them fall outside the five classes 16, 31, 26, 6 (mod 35) and 11 (mod 70).
- In the same range, for every n ≥ 2 in any of the five classes (51429 cases, including even n and n not ≡ 1 mod 10), I evaluated the table's triple with t = ⌊n/M⌋. Every triple was integral (the two divisions by 2 are exact), positive, and satisfied 5xyz = n(yz + xz + xy). No failure.
- Boundary t = 0:
  - n = 11 gives (5, 220, 4): 44/220 + 1/220 + 55/220 = 100/220 = 5/11.
  - n = 6 gives (4, 12, 2): 5/6.
  - n = 16 gives (6, 48, 8); n = 31 gives (7, 434, 62); n = 26 gives (7, 546, 21). All correct.
- Scope edges: n = 1 is excluded both by n ≥ 2 and by 1 mod 7 = 1. The smallest n covered is 11, so the statement is not vacuous. The hypothesis "mod 10" rather than "mod 5" is needed only for residue 4 mod 7, and the proof uses it exactly there.

**Lean read-back.**
- `layer_7 (n : Nat) (hn : 2 ≤ n) (h10 : n % 10 = 1) (h0 : n % 7 ≠ 0) (h1 : n % 7 ≠ 1) : Solvable n` is literally the statement, with `Solvable` the unmodified definition from PROBLEM.md (positivity of x, y, z included).
- The hypotheses are satisfiable (n = 11), so it is not vacuous.
- The five `mod_M_r` theorems have exactly the required form and give the table's witnesses explicitly.
- `Layer7.lean` is imported by `FiveOverN.lean`.
- I did not rebuild the project; the build and axiom check are taken as given, as permitted.

**The written proof, step by step.**
- *Step 1.* n ≡ 1 (mod 5) follows from 5 | 10, and the residues mod 7 are 2 to 6. The representatives are right:
  - 16 ≡ 2, 31 ≡ 3, 26 ≡ 5, 6 ≡ 6 (mod 7), each ≡ 1 (mod 5);
  - 11 ≡ 4 (mod 7) and 11 ≡ 1 (mod 10).
  - Since gcd(5, 7) = gcd(10, 7) = 1, the Chinese-remainder step is valid. Holds.
- *Step 2, t ≥ 0.* From 0 < r < M and n > 0, Mt > −M. Holds.
- *16 mod 35.* 5(7t+6) = 35t+30 = n+14. With d₁ = n, d₂ = nx, both dividing nx, the sum is n(7t+7) = 7n(t+1). n(t+1) is even by the stated parity split, so 14 divides the sum. Holds.
- *31 mod 35.* 5·7(t+1) = n+4. 1 and 7 divide nx because 7 | x; 1+7 = 4·2. Then y = 2nx and z = 2nx/7 = 2n(t+1). Holds.
- *11 mod 70.* 5(14t+5) = n+14. nx = 980t² + 504t + 55, so 1 + nx = 14(70t² + 36t + 4). Holds.
- *26 mod 35.* 5·7(t+1) = n+9. t+1 divides x and n divides nx; (t+1) + n = 36t+27 = 9(4t+3). Then y = 7n(4t+3) and z = 7(t+1)(4t+3). Holds.
- *6 mod 35.* 5(7t+4) = n+14. x + nx = x(35t+7) = 7x(5t+1), and (7t+4)(5t+1) is even by parity. Holds.
- In every case a ≥ 1, x > 0 and d₁, d₂ > 0, so the hypotheses of [[divisor-pair]] are met as that lemma states them, and its conclusion is the definition of [[solvable]].
- The second table (the Lean split by parity of t) agrees with the first; for example t = 2u+1 in class 16 gives n = 70u+51, x = 14u+13, s = (70u+51)(u+1).

**Remarks that are not gaps.**
- The closing Notes paragraph (what the layer "leaves", Palamà 1958) is commentary outside the statement and proof. I did not referee it.
- The remark about n ≡ 46 (mod 70) is likewise only explanatory.

Every step holds; I found no gap and no counterexample.

REASON: Step 1's case split and all five divisor-pair identities check by hand and by exact computation for n < 400000, and the Lean theorem `layer_7` literally asserts the statement non-vacuously.
VERDICT: pass
