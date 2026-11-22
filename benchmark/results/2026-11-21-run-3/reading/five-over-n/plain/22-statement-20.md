{"id": "Statement 20", "title": "I-cdk with 4 | k: half period; two new classes", "rests_on_open": null, "verdict": "pass", "reason": "The half-period identity is correct and uses `4 | k` exactly where needed, the appeal to Statement 9(d) is within its hypotheses, the Lean theorems literally assert (b), and a brute-force search (336 cases for (a), 3000 values of `t` per class for (b)) found no counterexample.", "usd": 0.6784, "seconds": 49, "error": ""}
---
**Referee report — Statement 20 (family I-cdk with `4 | k`)**

**The statement in my words.**
(a) Take `c, d, k ≥ 1` with `gcd(k, 5cd) = 1` and `4 | k`, and put `m = 5cdk/2`. The pair of conditions `n ≡ −k (mod 5cd)` and `n² ≡ −5c²d (mod k)` is invariant under `n → n + mt`. So the solvable set of family I-cdk is a union of classes modulo `m`, not just modulo `5cdk`.
(b) Every `n ≥ 2` with `n ≡ 378421 (mod 785400)` is solvable, and every `n ≥ 2` with `n ≡ 24053401 (mod 43141560)` is solvable. Both are Lean theorems.

**Attempts to refute.**
- Brute force of (a): all `c, d ≤ 7` and `k ∈ {4, 8, …, 68}` with `gcd(k, 5cd) = 1`, all `n ≤ 4m`. This gave 336 pairs `(parameters, n)` satisfying the two congruences. For each, `n + m`, `n + 2m`, `n + 3m` (where `≤ 4m`) also satisfy them, and `k | c + bn` holds with `b = (n + k)/(5cd)`. Failures: 0.
- Boundary `n' = 1`: this would be a problem if reachable, since `5/1` is not a sum of three unit fractions and (a) claims solvability for every `n' ≥ 1`. It is not reachable. The hypotheses need `5cd | k + 1` and `k | c + b` with `b = (k + 1)/(5cd)`; then `c, b ≤ (k + 1)/5`, so `c + b ≤ 2(k + 1)/5 < k` for `k ≥ 4`. The claim is vacuous there.
- Negative `t`: the proof takes `t` an integer and the identity is sign-independent, so this is fine.
- Parameters of (b), exact arithmetic:
  - `(15, 11, 1904)`: `gcd(1904, 825) = 1`, `825·952 = 785400`, `378421 + 1904 = 825·461`, and `378421² + 5·15²·11 ≡ 0 (mod 1904)`.
  - `(3, 667, 8624)`: `gcd(8624, 10005) = 1`, `10005·4312 = 43141560`, `24053401 + 8624 ≡ 0 (mod 10005)`, and `r² + 5·9·667 ≡ 0 (mod 8624)`.
  - For `t = 0 … 2999` in both classes, the Statement 1 triple `x = (n + k)/5`, `y = nx(d₁ + d₂)/(k d₁)`, `z = nx(d₁ + d₂)/(k d₂)` with `d₁ = c`, `d₂ = bn` is integral and sums exactly to `5/n`.
  - The numbers quoted in the proof check: `b = 461` and `c + bn = 174452096 = 1904·91624`. The constant `91624` matches the Lean polynomial `392700t² + 379373t + 91624` at `t = 0`.

**Reading the Lean theorems back.**
`lean/FiveOverN/Extra.lean:12` and `:17` state literally
`theorem mod_785400_378421 (n : Nat) (hn : 2 ≤ n) (h : n % 785400 = 378421) : Solvable n`
and the same shape for `43141560 / 24053401`. `Solvable` is the unmodified definition from the problem. The hypotheses are not vacuous, since `378421 < 785400` and `24053401 < 43141560`. The file is imported by `lean/FiveOverN.lean` (line 5) and contains no `sorry`. These are exactly the sentences of (b). I did not run `lake build`; that is taken as given.

**The proof of (a), step by step.**
1. `n' = n + mt`. Since `k` is even, `m = 5cd·(k/2)` is a multiple of `5cd`, so `n' ≡ n ≡ −k (mod 5cd)`. Holds.
2. `n'² − n² = mt(2n + mt) = (5cdk/2)·t·(2n + (5cdk/2)t) = 5cdk·t·(n + (5cdk/4)t)`. The algebra is correct. The last factor is an integer exactly because `4 | k`, so `k | n'² − n²` and `n'² ≡ −5c²d (mod k)`. Holds, and this is the only place `4 | k` is used.
3. Statement 9(d), taken as given: under `gcd(k, 5cd) = 1`, the condition `k | c + bn` is equivalent to `n² ≡ −5c²d (mod k)`, and the two conditions imply solvability. Applied to `n'` this gives the "Hence". Its hypothesis `gcd(k, 5cd) = 1` is among those of (a). Holds.

**Proof of (b).** It rests on the Lean theorems, which say exactly what (b) says. The prose description of the witnesses agrees with the Lean terms and with my computation.

**Remarks that do not affect the verdict.**
- The Lean file header says "16 ∣ k" and argues via `n² mod 16` for odd `n`. Statement (a) is more general (`4 | k`) and its own proof is self-contained.
- The paragraph "Why this is a separate statement" (6174 moduli, 1836 and 286 classes, completeness of the search) is commentary outside the statement. I did not check those counts and they are not needed for (a) or (b).

REASON: The half-period identity is correct and uses `4 | k` exactly where needed, the appeal to Statement 9(d) is within its hypotheses, the Lean theorems literally assert (b), and a brute-force search (336 cases for (a), 3000 values of `t` per class for (b)) found no counterexample.
VERDICT: pass
