{"id": "Statement 13", "title": "n = 1 unsolvable; families cannot cover class of 1", "rests_on_open": null, "verdict": "pass", "reason": "`n = 1` is unsolvable by `1/x+1/y+1/z ≤ 3 < 5` (also Lean's `not_solvable_one`), and since Statements 5–9 are valid for `n ≥ 1`, a hypothesis holding on all of a class containing 1 would contradict this; every step holds as written, and the follow-on remark is correctly hedged and backed by periodicity and Statement 14.", "usd": 1.1676, "seconds": 108, "error": ""}
---
**Referee report — Statement 13 (`result.md`, line 350)**

**The statement in my words.**
(i) `n = 1` is not solvable.
(ii) So none of Statements 5–9 can have its hypothesis satisfied by every `n ≥ 1` of a class `n ≡ 1 (mod M)`: each of them is stated for `n ≥ 1`, so it would prove `n = 1` solvable.
The remark after it concludes that "with these families" the class `1 mod L` stays open and the provable coprime share is at most `1 − 1/φ(L)`. It explicitly does not claim that `mod_M_1` is unprovable, and defers that question to Statement 14.

**Attempts to break it.**
- (i) Brute force over `1 ≤ x ≤ y ≤ z < 40` for `5xyz = yz + xz + xy` finds no solution. In general `yz + xz + xy ≤ 3xyz < 5xyz` for positive integers, so there is none at all. Lean also has `FiveOverN.not_solvable_one : ¬ Solvable 1` in `Families.lean`.
- (ii) Do Statements 5–9 really include `n = 1`? Section 2 says "In each statement `n ≥ 1`". The Lean versions (`key`, `keyII`, `keyI`, `famII3`, `famI1`, `famIIabe`, `famIIbde`, `famIk`, `famI2`) all take `hn : 0 < n`, not `2 ≤ n`. So the claim is not vacuous.
- Consistency: `py/uncovered.txt` lists residue `1` first, and no theorem named `mod_M_1` turned up in a grep of `lean/FiveOverN/`.
- Stronger reading, where "whole class" means only the `n ≥ 2` that `mod_M_1` needs. This is where I pushed hardest.
  - For Statements 5, 6, 7 and 9(a)–(d) with fixed parameters, the hypothesis depends on `n` only modulo some `N` (`m`, `5ab`, `5bd`, `5bde`, `lcm(5bc, k)`, `5cdk`). For 9(d): `n → n + 5cdk` sends `b → b + k` and changes `c + bn` by a multiple of `k`. If the hypothesis holds for all `n ≥ 2` of the class, it holds at `n = 1 + MN`, hence at `n = 1`, which contradicts (i). So the stronger reading holds for the seven families.
  - For Statement 8 the stronger reading fails as an inference, because `d₁, d₂` may depend on `n`. With fixed `a = 4` the hypothesis holds at `n = 278461` (`d₁, d₂ = 1, 11`), `556921` (`1, 103`) and `835381` (`1, 59`). At `n = 1` it fails for every `a < 2000`.
  - So "Statement 8 does not apply to a whole class" is true only because the class is taken to include `n = 1`. The statement says exactly that ("for all `n ≡ r (mod M)`, `n ≥ 1`").

**The proof, step by step.**
1. "`1/x + 1/y + 1/z ≤ 3 < 5`": correct for positive integers, since each term is at most 1. Complete.
2. "Each of Statements 5–9, when its hypothesis holds for all `n ≡ r (mod M)`, `n ≥ 1`, proves all these `n` solvable, including `n = 1` if `r = 1`": this is immediate from the form of Statements 5–9 (taken as given, valid for `n ≥ 1`), since `1 ≡ 1 (mod M)` for every `M ≥ 1`. With step 1 the hypothesis cannot hold on the whole class. Complete, with no hidden dependence on how the parameters vary with `n`.
3. Remark "So with these families … the class `1 mod L` stays open … at most `1 − 1/φ(L)`": this needs a bridge from "`n ≥ 1`" to the "`n ≥ 2`" of a Lean theorem, and the text does not spell it out.
   - For the seven families (fixed parameters) the bridge is the periodicity argument above, which takes a few lines.
   - It is also what the cited Statement 14 delivers: no polynomial solution on a class `1 mod M`, even one valid only for large `t`.
   - A theorem covering the class `1 mod L` with modulus `M | L` must be `mod_M_1`, or `mod_1_0`, whose class also contains 1. One uncovered coprime class gives the bound `1 − 1/φ(L)`.
   - The remark is hedged correctly: it does not claim `mod_M_1` is unprovable.

**Remarks (not gaps).**
- The title "cannot be reached this way" is stronger than what the bold sentence proves on its own. The proved content is the `n ≥ 1` form. For Statement 8 with `n`-dependent divisors the `n ≥ 2` form is neither claimed nor provable by this argument (see the numbers above).
- The periodicity step behind the "So" deserves one sentence in the write-up.

REASON: `n = 1` is unsolvable by `1/x+1/y+1/z ≤ 3 < 5` (also Lean's `not_solvable_one`), and since Statements 5–9 are valid for `n ≥ 1`, a hypothesis holding on all of a class containing 1 would contradict this; every step holds as written, and the follow-on remark is correctly hedged and backed by periodicity and Statement 14.
VERDICT: pass
